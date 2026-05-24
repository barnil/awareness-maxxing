import os
import re
import asyncio
import nest_asyncio
import joblib
import whisper
import pysrt
import yt_dlp
import edge_tts
import uuid

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from moviepy import (
    VideoFileClip,
    AudioFileClip,
    TextClip,
    CompositeVideoClip,
    CompositeAudioClip,
    ColorClip,
    concatenate_videoclips,
    concatenate_audioclips
)

nest_asyncio.apply()

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

MODELS_DIR = os.path.join(BASE_DIR, "models")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
MUSIC_DIR = os.path.join(ASSETS_DIR, "music")

UPLOAD_DIR = os.path.join(BASE_DIR, "app", "static", "uploads")
GENERATED_DIR = os.path.join(BASE_DIR, "app", "static", "generated")

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(GENERATED_DIR, exist_ok=True)

vectorizer = joblib.load(
    os.path.join(MODELS_DIR, "tfidf_vectorizer.pkl")
)

classifier = joblib.load(
    os.path.join(MODELS_DIR, "final_deployment_model.pkl")
)

whisper_model = whisper.load_model("base")


music_map = {
    "cybercrime": os.path.join(MUSIC_DIR, "suspense.mp3"),
    "disaster": os.path.join(MUSIC_DIR, "urgent.mp3"),
    "health": os.path.join(MUSIC_DIR, "calm.mp3"),
    "education": os.path.join(MUSIC_DIR, "focus.mp3"),
    "motivation": os.path.join(MUSIC_DIR, "inspiring.mp3"),
    "public_safety": os.path.join(MUSIC_DIR, "alert.mp3")
}

titles = {
    "cybercrime": "Stay Alert. Stay Safe.",
    "disaster": "Preparedness Saves Lives.",
    "health": "Your Health Matters.",
    "education": "Knowledge Changes Futures.",
    "motivation": "Small Steps. Big Change.",
    "public_safety": "Safety Starts With You."
}


def preprocess_text(text):
    text = str(text).lower()

    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    words = text.split()

    cleaned_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(cleaned_words)


def predict_category(script):
    cleaned = preprocess_text(script)
    vec = vectorizer.transform([cleaned])
    prediction = classifier.predict(vec)[0]
    return prediction


def choose_voice_profile(category):
    profiles = {
        "cybercrime": {
            "voice": "en-IN-PrabhatNeural",
            "rate": "+8%",
            "pitch": "+3Hz",
            "volume": "+8%"
        },

        "disaster": {
            "voice": "en-IN-PrabhatNeural",
            "rate": "+15%",
            "pitch": "+1Hz",
            "volume": "+15%"
        },

        "health": {
            "voice": "en-IN-NeerjaNeural",
            "rate": "-12%",
            "pitch": "-2Hz",
            "volume": "+0%"
        },

        "education": {
            "voice": "en-IN-NeerjaNeural",
            "rate": "-5%",
            "pitch": "+0Hz",
            "volume": "+0%"
        },

        "motivation": {
            "voice": "en-US-GuyNeural",
            "rate": "+5%",
            "pitch": "+6Hz",
            "volume": "+5%"
        },

        "public_safety": {
            "voice": "en-IN-PrabhatNeural",
            "rate": "+8%",
            "pitch": "+1Hz",
            "volume": "+10%"
        }
    }

    return profiles[category]


def stylize_text(text, category):
    if category == "cybercrime":
        text = "Warning. " + text.replace(".", "... ")

    elif category == "disaster":
        text = "Emergency alert. " + text.replace(".", ". ")

    elif category == "health":
        text = text.replace(".", "... ")

    elif category == "education":
        text = text.replace(".", ". ")

    elif category == "motivation":
        text = text.replace(".", "! ")

    elif category == "public_safety":
        text = "Public safety notice. " + text.replace(".", ". ")

    return text


async def generate_tts(text, profile, output_file):
    communicate = edge_tts.Communicate(
        text=text,
        voice=profile["voice"],
        rate=profile["rate"],
        pitch=profile["pitch"],
        volume=profile["volume"]
    )

    await communicate.save(output_file)


def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)

    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def srt_to_seconds(t):
    return (
        t.hours * 3600
        + t.minutes * 60
        + t.seconds
        + t.milliseconds / 1000
    )


def download_video(url, output_path):
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": output_path,
        "merge_output_format": "mp4",
        "quiet": False
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def generate_final_reel(script, video_path):
    category = predict_category(script)

    profile = choose_voice_profile(category)

    styled_script = stylize_text(script, category)

    audio_path = os.path.join(GENERATED_DIR, "generated_narration.mp3")

    asyncio.run(
        generate_tts(
            styled_script,
            profile,
            audio_path
        )
    )

    result = whisper_model.transcribe(
        audio_path,
        fp16=False
    )

    subtitle_path = os.path.join(GENERATED_DIR, "generated.srt")

    with open(subtitle_path, "w", encoding="utf-8") as f:
        for i, segment in enumerate(result["segments"], 1):
            start = format_timestamp(segment["start"])
            end = format_timestamp(segment["end"])
            text = segment["text"].strip()

            f.write(f"{i}\n")
            f.write(f"{start} --> {end}\n")
            f.write(f"{text}\n\n")

    video = VideoFileClip(video_path)
    audio = AudioFileClip(audio_path)
    subs = pysrt.open(subtitle_path)

    if video.duration >= audio.duration:
        video = video.subclipped(0, audio.duration)

    else:
        clips = []

        while sum(c.duration for c in clips) < audio.duration:
            clips.append(video)

        video = concatenate_videoclips(clips)
        video = video.subclipped(0, audio.duration)

    video = video.resized(height=1920)

    video = video.cropped(
        x_center=video.w / 2,
        width=1080
    )

    video = video.with_audio(audio)

    subtitle_clips = []

    for sub in subs:
        start = srt_to_seconds(sub.start)
        end = srt_to_seconds(sub.end)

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

        txt = txt.with_position(("center", 1300))
        txt = txt.with_start(start)
        txt = txt.with_end(end)

        subtitle_clips.append(txt)

    video = CompositeVideoClip([video] + subtitle_clips)

    music = AudioFileClip(music_map[category])

    if music.duration >= video.duration:
        music = music.subclipped(0, video.duration)

    else:
        clips = []

        while sum(c.duration for c in clips) < video.duration:
            clips.append(music)

        music = concatenate_audioclips(clips)
        music = music.subclipped(0, video.duration)

    narration = video.audio.with_volume_scaled(1.0)
    bg_music = music.with_volume_scaled(0.18)

    final_audio = CompositeAudioClip([
        bg_music,
        narration
    ])

    video = video.with_audio(final_audio)

    overlay = ColorClip(
        size=video.size,
        color=(0, 0, 0),
        duration=video.duration
    ).with_opacity(0.20)

    title = titles[category]

    title_clip = TextClip(
        text=title,
        font_size=70,
        color="white",
        stroke_color="black",
        stroke_width=3,
        method="caption",
        size=(900, 200),
        text_align="center"
    )

    title_clip = title_clip.with_position(("center", 250))
    title_clip = title_clip.with_start(0)
    title_clip = title_clip.with_end(3)

    final_video = CompositeVideoClip([
        video,
        overlay,
        title_clip
    ])

    output_filename = f"{uuid.uuid4()}.mp4"

    output_path = os.path.join(
        GENERATED_DIR,
        output_filename
    )

    final_video.write_videofile(
        output_path,
        fps=30,
        codec="libx264",
        audio_codec="aac"
    )

    return category, f"static/generated/{output_filename}"