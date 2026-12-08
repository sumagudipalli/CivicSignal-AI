# CivicSignal AI – Intelligent Multilingual Public Opinion Analysis System

## 📌 Project Overview

CivicSignal AI is an AI-powered public opinion analysis platform designed to help government authorities understand citizens' concerns, suggestions, and expectations.

The platform allows citizens to submit their opinions in English and Telugu through text or voice input. It uses multilingual Natural Language Processing (NLP), semantic similarity, and AI-powered summarization to identify common public concerns and organize feedback into meaningful groups.

The system provides dashboards, statistical insights, opinion trends, and review management to support data-driven public decision-making.

## 🎯 Objectives

- Provide citizens with a platform to share their opinions and suggestions.
- Support multilingual public feedback in English and Telugu.
- Identify common concerns through AI-based opinion grouping.
- Detect potentially duplicate opinions.
- Identify frequently reported public concerns.
- Provide statistical and trend-based insights.
- Help government officials review and manage public feedback.

## ✨ Key Features

### 1. Multilingual Opinion Submission
- Submit opinions in English and Telugu.
- Select the relevant public issue category.
- Optionally provide an area or neighbourhood.
- Consent-based opinion submission.

### 2. Speech-to-Text
- Submit opinions using voice input.
- Supports English and Telugu speech recognition.
- Automatically converts spoken words into text.
- Allows users to review and edit recognized text before submission.

### 3. AI-Based Opinion Grouping
- Uses multilingual sentence embeddings.
- Groups semantically similar public opinions.
- Uses DBSCAN clustering to discover common concerns.
- Retains opinions that do not belong to discovered groups as unclassified opinions.

### 4. Duplicate Opinion Detection
- Identifies potentially similar submissions.
- Uses semantic similarity scores.
- Helps identify repeated public concerns.

### 5. AI-Powered Opinion Summarization
- Uses Google Gemini to generate summaries of discovered opinion groups.
- Identifies the main public concern.
- Highlights common citizen suggestions.
- Generates concise and neutral summaries.

### 6. Public Concern Ranking
- Ranks discovered opinion groups based on the number of opinions.
- Helps identify frequently mentioned concerns.

### 7. Interactive Analytics Dashboard
Provides visual insights through:
- Category-wise opinion analysis.
- Location-wise opinion analysis.
- Language-wise opinion distribution.
- Sentiment overview.
- Public opinion trend analysis.

### 8. Sentiment Analysis
- Estimates positive, negative, and neutral sentiment using bilingual keyword-based rules.
- Provides an overview of public feedback sentiment.

### 9. Government Review Dashboard
- View submitted public opinions.
- Track review status.
- Update opinions as Pending, Under Review, or Resolved.
- Manage individual submissions.

### 10. Opinion Management
- View submitted opinions.
- Delete individual opinions.
- Delete all opinions with confirmation.
- Export analysis results.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| SQLite | Opinion database |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Sentence Transformers | Multilingual sentence embeddings |
| Scikit-learn | DBSCAN clustering and similarity analysis |
| Google Gemini API | AI-powered opinion summarization |
| SpeechRecognition | Speech-to-text conversion |
| PyAudio | Microphone input |
| Plotly | Interactive data visualizations |
| Folium | Geographic visualization support |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
CivicSignal-AI/
│
├── app.py
├── database.py
├── opinion_analyzer.py
├── ai_summarizer.py
├── speech_to_text.py
├── report_generator.py
│
├── data/
│   ├── civicsignal.db
│   └── sample_opinions.csv
│
├── .streamlit/
│   └── config.toml
│
├── .env
├── .gitignore
└── requirements.txt
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd CivicSignal-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

PyAudio is required for microphone-based speech recognition. Install it if it is not included in your requirements:

```bash
pip install PyAudio
```

### Step 4: Configure the Gemini API Key

Create a `.env` file in the project directory.

Add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

Never upload your actual API key to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 🔄 System Workflow

1. Citizens submit their opinions through text or voice input.
2. The application stores submissions in an SQLite database.
3. Multilingual sentence embeddings convert opinions into numerical representations.
4. DBSCAN identifies groups of semantically similar opinions.
5. Potential duplicates are identified using similarity scores.
6. Google Gemini generates summaries of discovered opinion groups.
7. The dashboard displays public concerns, statistics, and trends.
8. Officials can review submissions and update their status.

## 🔐 Privacy and Responsible Use

- Opinion submission requires user consent.
- Citizens should avoid entering personal or sensitive information.
- Speech recognition uses an online service.
- Opinion summaries may send opinion text to Google Gemini for processing.
- AI-generated results should be reviewed by humans.
- Duplicate detection and sentiment analysis are estimates, not definitive judgments.
- The system is intended to support public decision-making, not replace government officials.

## 🚀 Future Enhancements

- Advanced multilingual NLP models.
- Improved topic classification.
- More regional language support.
- Advanced geographic public concern analysis.
- Real-time public participation analytics.
- Improved government review and reporting workflows.

## 🎓 Project Purpose

CivicSignal AI demonstrates how Artificial Intelligence and Natural Language Processing can help organize public feedback and support better understanding of community needs.

The project aims to connect citizen voices with data-driven public administration through multilingual opinion analysis.

**Note:** CivicSignal AI is an independent prototype and is not an officially deployed government platform.

---

**Developed as an AI-based public-interest project for citizen engagement and public opinion analysis.**
## Videos
https://github.com/user-attachments/assets/160a144b-d62a-4abe-b014-2df670eb559e
## Screenshot
<img width="1920" height="1020" alt="Screenshot 2026-12-08 163046" src="https://github.com/user-attachments/assets/c05d7117-fcf4-48b2-85f1-4e39636dc34d" />



