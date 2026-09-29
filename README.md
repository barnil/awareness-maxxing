# Awareness Maxxing

### AI-Powered Automated Awareness Campaign Reel Generation System

Awareness Maxxing is an AI-powered system designed to automate the creation of short-form awareness campaign videos from user-provided awareness messages.

The system combines **Machine Learning, Natural Language Processing, Text-to-Speech, Speech Recognition, and Video Processing** into a unified end-to-end workflow.

The user provides an awareness message, which is processed and classified into an awareness category. Based on the predicted category, the system generates adaptive narration, automatically creates subtitles, processes video content, integrates multimedia elements, and produces a final vertical awareness reel suitable for social media platforms.

---

## Overview

Traditional awareness video production involves several manual stages, including:

- Script preparation
- Voice narration
- Subtitle creation
- Video selection
- Video editing
- Audio synchronization
- Background music integration
- Final rendering

Awareness Maxxing aims to automate these stages through a unified AI-assisted pipeline.

The system supports the following awareness categories:

- Cybercrime Awareness
- Disaster Awareness
- Health Awareness
- Educational Awareness
- Motivational Awareness
- Public Safety Awareness

The project is implemented as an interactive **Flask-based web application** that allows users to provide an awareness message and generate an automated awareness reel with minimal manual intervention.

---

## Core Workflow

```text
User Awareness Message
          │
          ▼
Text Preprocessing
          │
          ▼
TF-IDF Feature Extraction
          │
          ▼
Machine Learning Classification
          │
          ▼
Awareness Category Prediction
          │
          ▼
Adaptive Text-to-Speech Narration
          │
          ▼
Speech Transcription
          │
          ▼
Subtitle Generation
          │
          ▼
Video Acquisition
          │
          ▼
Video Processing & Enhancement
          │
          ▼
Subtitle Overlay & Audio Enhancement
          │
          ▼
Final Awareness Reel
```

The project focuses on **practical automation of awareness campaign reel generation** rather than fully generative video synthesis.
---

## Features

### AI-Based Awareness Classification

The system analyzes the user's awareness message and classifies it into one of the supported awareness categories using a machine learning text-classification pipeline.

### NLP Preprocessing

The input text is processed using multiple NLP preprocessing steps, including:

- Lowercase normalization
- URL removal
- Punctuation filtering
- Digit removal
- Stopword removal
- Lemmatization
- TF-IDF feature extraction

### Adaptive Narration

Based on the awareness category, the system generates an appropriate narration using neural text-to-speech synthesis.

Different narration characteristics can be selected according to the category, such as:

- Speaking rate
- Pitch
- Tone
- Voice profile

### Automatic Subtitle Generation

The generated narration is transcribed using **OpenAI Whisper**.

The transcription is then processed to generate synchronized subtitle files.

### Automated Video Processing

The system processes video content through an automated multimedia pipeline that includes:

- Video acquisition
- Trimming
- Looping
- Narration-duration synchronization
- Vertical formatting
- Subtitle overlay
- Audio mixing
- Background music integration
- Visual enhancement
- Final rendering

The target format for the generated awareness reels is a vertical **1080 × 1920** video.

### Web Application

The complete pipeline is exposed through a **Flask web application**, allowing users to interact with the system through a web interface.

Users can provide an awareness message and use either locally supplied video content or YouTube-based video input.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Flask | Web application and backend |
| Scikit-learn | Machine learning classification |
| NLTK | NLP preprocessing |
| Joblib | Model serialization |
| TF-IDF | Text feature extraction |
| Edge-TTS | Neural text-to-speech narration |
| OpenAI Whisper | Speech recognition and transcription |
| MoviePy | Video and audio processing |
| PySRT | Subtitle processing |
| yt-dlp | YouTube video acquisition |
| NumPy | Numerical computation |
| PyTorch | Whisper model execution |
| HTML | Frontend structure |
| CSS | Interface styling |
| JavaScript | Frontend interactivity |

---

## AI & Multimedia Pipeline

The system combines several independent technologies into a single workflow:

```text
                 ┌─────────────────────┐
                 │   Awareness Text    │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  NLP Preprocessing  │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │    TF-IDF Features  │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │   ML Classifier     │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Awareness Category  │
                 └──────────┬──────────┘
                            │
                 ┌──────────┴──────────┐
                 ▼                     ▼
        ┌─────────────────┐   ┌─────────────────┐
        │  Adaptive TTS   │   │  Video Input    │
        │    Narration    │   │ Local / YouTube │
        └────────┬────────┘   └────────┬────────┘
                 │                     │
                 ▼                     ▼
        ┌─────────────────┐   ┌─────────────────┐
        │    Whisper      │   │ Video Processing│
        │  Transcription  │   │    & Editing    │
        └────────┬────────┘   └────────┬────────┘
                 │                     │
                 ▼                     │
        ┌─────────────────┐             │
        │    Subtitles    │─────────────┘
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────────────────┐
        │ Audio + Video + Subtitles   │
        │ + Background Music + Effects│
        └──────────────┬──────────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Final Reel      │
              │ 1080 × 1920    │
              └─────────────────┘
```
---

## Dataset

Since no single publicly available dataset covered all the awareness domains required by the project, a unified awareness dataset was constructed by combining multiple domain-specific textual datasets.

The dataset covers six awareness categories:

- Cybercrime
- Disaster
- Health
- Education
- Motivation
- Public Safety

### Dataset Preparation

The dataset preparation pipeline consisted of:

1. Collecting category-specific datasets from relevant thematic sources.
2. Removing duplicate records.
3. Handling missing or null values.
4. Normalizing category labels.
5. Removing irrelevant metadata.
6. Extracting the required text fields.
7. Standardizing the dataset format.
8. Merging the category-specific datasets into a unified dataset.
9. Applying NLP preprocessing.
10. Exporting the final machine-learning-ready dataset.

The preprocessing pipeline includes:

```text
Raw Text
   │
   ▼
Lowercase Conversion
   │
   ▼
URL Removal
   │
   ▼
Punctuation & Digit Removal
   │
   ▼
Stopword Removal
   │
   ▼
Lemmatization
   │
   ▼
Cleaned Text
   │
   ▼
TF-IDF Vectorization
```

---

## Text Classification

The awareness message is converted into a numerical representation using **TF-IDF (Term Frequency–Inverse Document Frequency)**.

TF-IDF transforms the cleaned text into a sparse numerical feature representation that can be processed by supervised machine learning classifiers.

The trained classifier then predicts one of the six awareness categories:

```text
Input Awareness Message
          │
          ▼
    NLP Preprocessing
          │
          ▼
    TF-IDF Vectorization
          │
          ▼
    Trained ML Model
          │
          ▼
  Predicted Category
```

---

## Models Evaluated

Multiple supervised machine learning algorithms were evaluated to identify a suitable model for deployment:

- Logistic Regression
- Naive Bayes
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Linear Support Vector Machine (SVM)
- Stochastic Gradient Descent (SGD) Classifier

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## Train-Test Split

The prepared dataset was divided into:

| Dataset | Proportion |
|---|---:|
| Training Set | 80% |
| Testing Set | 20% |

The test set was kept separate from model training for evaluating performance on unseen samples.

---

## Model Performance

The evaluated classifiers produced the following results:

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| SGD Classifier | 90.40% | 90.47% | 90.40% | 90.39% |
| Naive Bayes | 90.29% | 90.52% | 90.29% | 90.27% |
| Linear SVM | 89.99% | 90.05% | 89.99% | 89.99% |
| Logistic Regression | 89.52% | 89.60% | 89.52% | 89.52% |
| Random Forest | 69.99% | 76.73% | 69.99% | 71.28% |
| KNN | 44.90% | 68.81% | 44.90% | 41.77% |
| Decision Tree | 43.75% | 75.63% | 43.75% | 44.75% |

---

## Final Classification Model

The **Stochastic Gradient Descent (SGD) Classifier** was selected as the deployment model.

Its measured performance was:

```text
Accuracy  : 90.40%
Precision : 90.47%
Recall    : 90.40%
F1 Score  : 90.39%
```

The trained model was serialized using **Joblib** and integrated into the Flask application for inference.

The model was selected for its combination of classification performance, efficient handling of sparse TF-IDF features, low computational overhead, fast inference, and deployment compatibility.
---

## System Architecture

Awareness Maxxing follows a modular end-to-end pipeline that transforms an awareness message into a completed short-form awareness reel.

```text
┌──────────────────────────────┐
│   User Awareness Message     │
│   + Video Input              │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│     Text Preprocessing       │
│ Lowercase / URLs / Hashtags  │
│ Digits / Stopwords / Lemma   │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│      TF-IDF Vectorizer       │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│      SGD Classifier           │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│    Awareness Category         │
└──────────────┬───────────────┘
               │
        ┌──────┴──────┐
        ▼             ▼
┌──────────────┐ ┌────────────────┐
│ Adaptive TTS │ │ Video Input    │
│  Narration   │ │ Local / YouTube│
└──────┬───────┘ └───────┬────────┘
       │                 │
       ▼                 ▼
┌──────────────┐ ┌────────────────┐
│   Whisper    │ │ Video Processing│
│ Transcription│ │ Trim / Loop /  │
│              │ │ Crop / Resize  │
└──────┬───────┘ └───────┬────────┘
       │                 │
       ▼                 │
┌──────────────┐         │
│   Subtitle   │─────────┘
│  Generation  │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────┐
│ Subtitle Overlay             │
│ Category-Based Music         │
│ Audio Mixing & Enhancement   │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│     Final Video Rendering    │
│       1080 × 1920 MP4        │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│      Web-Based Delivery      │
│       Flask Application      │
└──────────────────────────────┘
```

---

## End-to-End Pipeline

### 1. User Input

The workflow begins through the Flask web interface.

The user provides:

- Awareness message
- Local video file, or
- YouTube video URL

The awareness message becomes the input for the classification pipeline, while the selected video becomes the visual source for the final reel.

---

### 2. Text Preprocessing

The raw awareness message is cleaned and normalized before classification.

The preprocessing stage includes:

- Lowercase conversion
- URL removal
- Mention removal
- Hashtag cleaning
- Digit removal
- Punctuation removal
- Stopword removal
- Lemmatization

For example:

```text
Input:
Never click suspicious banking links!!!

        ↓

Processed:
never click suspicious banking link
```

---

### 3. TF-IDF Feature Extraction

The cleaned text is transformed into a numerical feature vector using TF-IDF.

The resulting sparse representation is passed to the trained classification model.

---

### 4. Awareness Classification

The trained **SGD Classifier** predicts the awareness category.

The predicted category is subsequently used to control parts of the multimedia generation process.

```text
Awareness Message
        ↓
TF-IDF
        ↓
SGD Classifier
        ↓
┌───────────────────┐
│ Cybercrime        │
│ Disaster          │
│ Health            │
│ Education         │
│ Motivation        │
│ Public Safety     │
└───────────────────┘
```

---

### 5. Adaptive Narration

After category prediction, the system generates AI-based narration using neural text-to-speech.

The narration profile can be adapted according to the predicted category.

Examples include:

```text
Cybercrime  → Urgent / warning-oriented
Disaster    → Urgent / dramatic
Health      → Calm / explanatory
Motivation  → Energetic / expressive
```

The narration is generated as an audio component of the final reel.

---

### 6. Speech Recognition

The generated narration is passed through **OpenAI Whisper** for automatic speech recognition.

The resulting transcription and timing information are used to generate subtitles.

```text
Generated Narration
        │
        ▼
      Whisper
        │
        ▼
 Transcription
        │
        ▼
 Subtitle File
```

---

### 7. Video Acquisition

The system supports two video input methods:

- Local video upload
- YouTube video URL

For YouTube-based input, video retrieval is handled using `yt-dlp`.

---

### 8. Video Processing

The selected video is automatically processed to match the narration and target social-media format.

Processing includes:

- Trimming
- Looping
- Cropping
- Resizing
- Narration-duration synchronization
- Vertical formatting

The target output format is:

```text
Resolution: 1080 × 1920
Format: MP4
Orientation: Vertical
```

---

### 9. Subtitle Overlay

The generated subtitles are overlaid onto the processed video.

The subtitle styling includes:

- White text
- Black stroke outline
- Centered bottom positioning

This improves readability and accessibility of the generated reel.

---

### 10. Audio Enhancement

Category-specific background music is integrated with the generated narration.

Example category mappings include:

```text
Cybercrime → Suspense / Alert
Disaster   → Urgent / Dramatic
Health     → Calm / Ambient
Motivation → Inspiring / Energetic
```

Audio balancing prioritizes the narration while reducing the background music volume and maintaining synchronization.

---

### 11. Final Rendering

The final stage combines the processed video, narration, subtitles, music, and visual enhancements.

Final post-processing includes:

- Cinematic overlay
- Title card integration
- Subtitle synchronization
- Audio mixing
- Video export

The final output is an **MP4 awareness reel** suitable for short-form social media and digital awareness campaigns.

---

## Output

The completed pipeline produces a polished vertical awareness reel containing:

- Processed video
- AI-generated narration
- Automatically generated subtitles
- Category-based background music
- Audio enhancement
- Visual post-processing
- Title/cinematic elements

The generated content can be used for platforms such as:

- Instagram Reels
- YouTube Shorts
- Facebook Reels
- Digital awareness campaigns
---

## Project Structure

```text
awareness-maxxing/
│
├── app/
│   └── Flask application and pipeline components
│
├── assets/
│   └── Static assets and multimedia resources
│
├── data/
│   └── Dataset files and processed data
│
├── docs/
│   └── Project documentation and report
│
├── models/
│   └── Serialized machine learning models
│
├── notebooks/
│   └── Data analysis, preprocessing, and model experiments
│
├── outputs/
│   └── Generated videos, audio, subtitles, and other outputs
│
├── anaconda_projects/
│   └── Anaconda project configuration
│
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/barnil/awareness-maxxing.git
cd awareness-maxxing
```

### 2. Create a virtual environment

Using Python's built-in virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

The project uses a **Flask-based web application** for interacting with the awareness reel generation pipeline.

After installing the dependencies, launch the Flask application from the appropriate application entry point in:

```text
app/
```

The application provides a web interface through which users can:

1. Enter an awareness message.
2. Provide a local video or YouTube URL.
3. Submit the content for processing.
4. Allow the system to classify the awareness category.
5. Generate adaptive narration.
6. Generate subtitles.
7. Process and format the video.
8. Add category-specific background music.
9. Render the final awareness reel.
10. Access the generated output.

---

## Model Deployment

The trained classification model is stored in serialized form and loaded by the Flask application during inference.

The deployment flow is:

```text
User Input
    ↓
Text Preprocessing
    ↓
TF-IDF Vectorization
    ↓
Serialized SGD Model
    ↓
Awareness Category
    ↓
Multimedia Generation Pipeline
```

The use of a serialized model allows the trained classifier to be reused without retraining every time the web application starts.

---

## Output Format

The final generated awareness video is rendered as:

```text
Format      : MP4
Orientation : Vertical
Resolution  : 1080 × 1920
```

The output is designed for short-form digital platforms and awareness campaigns.

---

## Requirements

The project requires Python and the dependencies listed in:

```text
requirements.txt
```

Major components include:

- Python
- Flask
- NumPy
- Pandas
- Scikit-learn
- NLTK
- Joblib
- Edge-TTS
- OpenAI Whisper
- PyTorch
- MoviePy
- PySRT
- yt-dlp

For the complete dependency list, refer to `requirements.txt`.

---

## Usage Example

A typical interaction with the system looks like:

```text
Input:
"Never click suspicious banking links or share your OTP with unknown callers."

        ↓

Predicted Category:
Cybercrime

        ↓

Generated:
- AI narration
- Synchronized subtitles
- Processed vertical video
- Category-specific background music

        ↓

Output:
Final MP4 Awareness Reel
```

---

## Project Workflow Summary

```text
             ┌──────────────────────┐
             │    Awareness Text    │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │  NLP + TF-IDF        │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │   SGD Classifier     │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Awareness Category   │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Adaptive AI Narration│
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Whisper Transcription│
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Subtitle Generation  │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Video Processing     │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Audio + Music + Subs │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ Final Awareness Reel │
             └──────────────────────┘
```
---

## Results

The machine learning component was evaluated using multiple classification algorithms.

The final **SGD Classifier** achieved:

| Metric | Score |
|---|---:|
| Accuracy | 90.40% |
| Precision | 90.47% |
| Recall | 90.40% |
| F1 Score | 90.39% |

### Category-Wise Performance

| Category | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| Cybercrime | 0.87 | 0.89 | 0.88 |
| Disaster | 0.89 | 0.85 | 0.87 |
| Education | 0.98 | 1.00 | 0.99 |
| Health | 0.92 | 0.88 | 0.90 |
| Motivation | 0.87 | 0.92 | 0.90 |
| Public Safety | 1.00 | 1.00 | 1.00 |

The confusion-matrix analysis showed strong classification performance for **Public Safety** and **Education**, while some semantic overlap was observed among categories such as Disaster, Cybercrime, and Motivation.

---

## System-Level Results

Beyond text classification, the complete application pipeline was successfully demonstrated with:

- Awareness text input
- Automatic category prediction
- Adaptive AI narration
- Automatic subtitle generation
- Video trimming and synchronization
- Vertical reel formatting
- Subtitle overlay
- Category-specific background music
- Audio balancing and enhancement
- Cinematic post-processing
- Final video rendering
- Flask-based web deployment

The system produces MP4 awareness reels designed for short-form digital platforms and awareness campaigns.

---

## Key Technical Outcomes

The project demonstrates that a practical awareness-content generation workflow can be built by integrating multiple lightweight AI and multimedia technologies.

The completed pipeline connects:

```text
NLP
 │
 ├── TF-IDF
 │
 ▼
Machine Learning
 │
 ├── SGD Classifier
 │
 ▼
Category-Aware Generation
 │
 ├── Text-to-Speech
 ├── Speech Recognition
 ├── Subtitle Generation
 │
 ▼
Multimedia Processing
 │
 ├── Video Processing
 ├── Audio Mixing
 ├── Background Music
 └── Visual Enhancement
 │
 ▼
Web Deployment
 │
 └── Flask
```

A key finding from the classification experiments was that linear models performed strongly with sparse TF-IDF representations, while tree-based and distance-based models performed substantially worse in the reported experiments.

---

## Limitations

The current implementation has several limitations:

- The system supports a fixed set of six awareness categories.
- The classification system depends on the quality and diversity of the constructed dataset.
- The system relies on user-provided video input or retrieved video content.
- Multimedia generation uses predefined automation rules.
- Deeper semantic understanding could be improved.
- Video rendering and Whisper transcription are comparatively computationally intensive.
- The current system does not generate video content entirely from scratch.
- Cloud deployment introduces additional infrastructure requirements.

These limitations provide opportunities for future expansion of the platform.

---

## Future Work

Potential directions for extending Awareness Maxxing include:

### Expanded Awareness Categories

Support additional domains such as:

- Environmental awareness
- Financial literacy
- Road safety
- Mental health awareness
- Social issues
- Digital literacy
- Government schemes and public services

### Improved Semantic Intelligence

Future versions could explore more advanced language models for:

- Context understanding
- Intent detection
- Semantic classification
- Automated script refinement
- Context-aware narration
- More flexible category detection

### Advanced Multimedia Generation

Future development could investigate:

- AI-generated visuals
- Automated scene selection
- Intelligent shot sequencing
- Generative video models
- Automatic visual-text alignment
- More sophisticated cinematic effects

### Personalization

The system could eventually support customizable:

- Narration styles
- Voice profiles
- Music selection
- Subtitle styles
- Visual themes
- Video duration
- Target platforms

### Scalable Deployment

Future deployment could include:

- Cloud-based inference
- GPU acceleration
- Distributed video rendering
- API-based access
- Batch reel generation
- Production-scale storage

---

## Project Significance

Awareness Maxxing demonstrates how AI can be used to reduce the technical effort required to create short-form awareness content.

Instead of requiring separate tools and manual workflows for classification, narration, subtitles, video editing, and audio processing, the project integrates these components into a single automated pipeline.

The system is intended as a foundation for AI-assisted awareness communication and can potentially support:

- Students
- Educators
- NGOs
- Educational institutions
- Awareness campaign organizers
- Small-scale organizations

---

## Research & Documentation

The complete project methodology, literature review, system architecture, dataset preparation, experiments, results, and discussion are documented in the project report.

```text
docs/
```

The machine learning experiments and data-processing workflow are available in:

```text
notebooks/
```

---

## References

The project draws upon research and technologies related to:

- Text classification and TF-IDF
- Classical machine learning
- Automatic speech recognition
- Neural text-to-speech
- Multimedia automation
- Video processing
- AI-assisted content generation

Key technologies and research components include:

- OpenAI Whisper for speech recognition
- Neural text-to-speech systems
- Scikit-learn machine learning algorithms
- MoviePy multimedia processing
- Flask web deployment

For the complete academic reference list, see the project report in `docs/`.

---

## Authors

**Barnil Mahanta**  
B.Tech CSE (AI/ML)  
Assam Science and Technology University

**Arpan Goswami**  
B.Tech CSE (AI/ML)  
Assam Science and Technology University

---

## Acknowledgements

This project was developed as an academic project focused on the integration of artificial intelligence, natural language processing, speech technologies, multimedia processing, and web deployment.

---

## License

This project is intended for academic and research purposes.
