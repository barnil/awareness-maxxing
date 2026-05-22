import os
import warnings
import asyncio
import joblib
import yt_dlp
import edge_tts
import whisper
import pysrt
import streamlit as st

from moviepy import (
    VideoFileClip,
    AudioFileClip,
    TextClip,
    CompositeVideoClip,
    CompositeAudioClip,
    ColorClip,
    concatenate_videoclips,
    concatenate_audioclips,
    afx
)

warnings.filterwarnings("ignore")

# =====================================================
# PATHS
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ASSETS_DIR = os.path.join(BASE_DIR, "assets")
VIDEOS_DIR = os.path.join(ASSETS_DIR, "videos")
MUSIC_DIR = os.path.join(ASSETS_DIR, "music")
MODELS_DIR = os.path.join(BASE_DIR, "models")

OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
AUDIO_DIR = os.path.join(OUTPUTS_DIR, "audio")
SUB_DIR = os.path.join(OUTPUTS_DIR, "subtitles")
FINAL_DIR = os.path.join(OUTPUTS_DIR, "final")

for folder in [
    VIDEOS_DIR,
    MUSIC_DIR,
    AUDIO_DIR,
    SUB_DIR,
    FINAL_DIR
]:
    os.makedirs(folder, exist_ok=True)

# =====================================================
# MODELS
# =====================================================

vectorizer = joblib.load(
    os.path.join(MODELS_DIR, "tfidf_vectorizer.pkl")
)

svm_model = joblib.load(
    os.path.join(MODELS_DIR, "linear_svm.pkl")
)

whisper_model = whisper.load_model("base")

# =====================================================
# CONFIG
# =====================================================

voice_map = {
    "cybercrime": "en-US-GuyNeural",
    "disaster": "en-US-EricNeural",
    "health": "en-US-JennyNeural",
    "education": "en-US-AriaNeural",
    "motivation": "en-US-DavisNeural",
    "public_safety": "en-US-ChristopherNeural"
}

music_map = {
    "cybercrime": os.path.join(MUSIC_DIR, "suspense.mp3"),
    "disaster": os.path.join(MUSIC_DIR, "urgent.mp3"),
    "health": os.path.join(MUSIC_DIR, "calm.mp3"),
    "education": os.path.join(MUSIC_DIR, "focus.mp3"),
    "motivation": os.path.join(MUSIC_DIR, "inspiring.mp3"),
    "public_safety": os.path.join(MUSIC_DIR, "alert.mp3")
}

# =====================================================
# HELPERS
# =====================================================

def predict_category(text):
    vec = vectorizer.transform([text])
    return svm_model.predict(vec)[0]


async def generate_tts(text, voice, output_path):
    communicate = edge_tts.Communicate(
        text,
        voice=voice
    )
    await communicate.save(output_path)


def run_async(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(coro)
    loop.close()


def download_video(url, output_path):
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": output_path,
        "merge_output_format": "mp4",
        "quiet": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def format_timestamp(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int((t - int(t)) * 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def srt_to_seconds(t):
    return (
        t.hours * 3600
        + t.minutes * 60
        + t.seconds
        + t.milliseconds / 1000
    )

# =====================================================
# STREAMLIT UI
# =====================================================

st.set_page_config(
    page_title="AI Awareness Reel Generator",
    layout="wide"
)

st.title("🎬 AI Awareness Reel Generator")

if "generated" not in st.session_state:
    st.session_state.generated = False

story = st.text_area(
    "Enter awareness story",
    height=220
)

video_source = st.radio(
    "Choose video source",
    ["Upload Video", "YouTube URL"]
)

uploaded_file = None
youtube_url = ""

if video_source == "Upload Video":
    uploaded_file = st.file_uploader(
        "Upload background video",
        type=["mp4", "mov", "avi"]
    )

if video_source == "YouTube URL":
    youtube_url = st.text_input(
        "Paste YouTube URL"
    )

generate = st.button("Generate Reel")

# =====================================================
# PIPELINE
# =====================================================

if generate and not st.session_state.generated:

    st.session_state.generated = True

    if not story.strip():
        st.error("Please enter a story.")
        st.stop()

    with st.spinner("Generating awareness reel..."):

        # CATEGORY
        predicted_category = predict_category(story)

        st.success(
            f"Predicted category: {predicted_category}"
        )

        if predicted_category not in voice_map:
            st.error(
                f"Unsupported category: {predicted_category}"
            )
            st.stop()

        voice = voice_map[predicted_category]
        music_path = music_map[predicted_category]

        # PATHS
        audio_path = os.path.join(
            AUDIO_DIR,
            "final_narration.mp3"
        )

        subtitle_path = os.path.join(
            SUB_DIR,
            "final_subtitles.srt"
        )

        video_path = os.path.join(
            VIDEOS_DIR,
            "input_video.mp4"
        )

        output_path = os.path.join(
            FINAL_DIR,
            "final_polished_reel.mp4"
        )

        # TTS
        run_async(
            generate_tts(
                story,
                voice,
                audio_path
            )
        )

        # SUBTITLES
        result = whisper_model.transcribe(audio_path)

        with open(subtitle_path, "w") as f:
            for i, segment in enumerate(
                result["segments"],
                start=1
            ):
                f.write(f"{i}\n")
                f.write(
                    f"{format_timestamp(segment['start'])} --> "
                    f"{format_timestamp(segment['end'])}\n"
                )
                f.write(segment["text"] + "\n\n")

        # VIDEO SOURCE
        if video_source == "Upload Video":

            if uploaded_file is None:
                st.error("Please upload a video.")
                st.stop()

            with open(video_path, "wb") as f:
                f.write(uploaded_file.read())

        else:

            if not youtube_url.strip():
                st.error("Please enter a YouTube URL.")
                st.stop()

            download_video(
                youtube_url,
                video_path
            )

        # LOAD MEDIA
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path)
        music = AudioFileClip(music_path)
        subs = pysrt.open(subtitle_path)

        # MATCH VIDEO LENGTH
        if video.duration >= audio.duration:
            video = video.subclipped(
                0,
                audio.duration
            )
        else:
            clips = []

            while sum(c.duration for c in clips) < audio.duration:
                clips.append(video)

            video = concatenate_videoclips(clips)
            video = video.subclipped(
                0,
                audio.duration
            )

        # REEL FORMAT
        video = video.resized(height=1920)

        video = video.cropped(
            x_center=video.w / 2,
            width=1080
        )

        # SUBTITLES
        subtitle_clips = []

        for sub in subs:

            txt = TextClip(
                text=sub.text,
                font_size=30,
                color="white",
                stroke_color="black",
                stroke_width=2,
                method="caption",
                size=(650, 200),
                text_align="center"
            )

            txt = txt.with_position(
                ("center", 1300)
            )

            txt = txt.with_start(
                srt_to_seconds(sub.start)
            )

            txt = txt.with_end(
                srt_to_seconds(sub.end)
            )

            subtitle_clips.append(txt)

        # MUSIC
        if music.duration >= audio.duration:
            music = music.subclipped(
                0,
                audio.duration
            )
        else:
            music_clips = []

            while sum(c.duration for c in music_clips) < audio.duration:
                music_clips.append(music)

            music = concatenate_audioclips(
                music_clips
            )

            music = music.subclipped(
                0,
                audio.duration
            )

        # AUDIO MIX
        narration = audio.with_volume_scaled(1.0)
        bg_music = music.with_volume_scaled(0.15)

        final_audio = CompositeAudioClip([
            narration,
            bg_music
        ])

        final_audio = final_audio.with_effects([
            afx.AudioFadeIn(1.5),
            afx.AudioFadeOut(2)
        ])

        # VISUAL POLISH
        overlay = ColorClip(
            size=video.size,
            color=(0, 0, 0),
            duration=video.duration
        ).with_opacity(0.18)

        title_clip = TextClip(
            text=predicted_category.replace(
                "_",
                " "
            ).title(),
            font_size=65,
            color="white",
            stroke_color="black",
            stroke_width=3,
            method="caption",
            size=(900, 200),
            text_align="center"
        )

        title_clip = title_clip.with_position(
            ("center", 250)
        )

        title_clip = title_clip.with_start(0)
        title_clip = title_clip.with_end(3)

        # FINAL VIDEO
        video = video.with_audio(final_audio)

        final_video = CompositeVideoClip(
            [video, overlay, title_clip] + subtitle_clips
        )

        final_video.write_videofile(
            output_path,
            fps=30,
            codec="libx264",
            audio_codec="aac"
        )

    st.video(output_path)

    with open(output_path, "rb") as f:
        st.download_button(
            "Download Final Reel",
            f,
            file_name="final_polished_reel.mp4"
        )

# RESET
if st.session_state.generated:
    if st.button("Generate Another Reel"):
        st.session_state.generated = False
        st.rerun()