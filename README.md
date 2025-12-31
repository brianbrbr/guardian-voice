# 🛡️ Guardian Voice

> **An AI-Powered Anti-Scam Protection System for the Elderly**

Guardian Voice is an intelligent application that uses **Google Gemini 1.5 Flash** vision AI and **ElevenLabs** text-to-speech technology to protect elderly users from fraudulent messages. Simply upload a screenshot of a suspicious message, and Guardian Voice will analyze it in real-time. If a scam is detected, it immediately generates an urgent, compassionate voice warning to alert the user.

---

## 🎯 Project Overview

**Guardian Voice** addresses a critical social problem: elderly individuals are disproportionately targeted by scammers through SMS, messaging apps, and emails. Our solution combines:

- **AI Vision Analysis**: Google Gemini 1.5 Flash analyzes message screenshots for fraud patterns
- **Voice Warnings**: ElevenLabs generates urgent, family-like voice alerts when scams are detected
- **Accessible Interface**: Large fonts and clear visual feedback designed for elderly users

---

## 🚀 Tech Stack

- **Frontend**: Streamlit (Fast, accessible UI)
- **AI Vision**: Google Gemini 1.5 Flash (via `google-generativeai`)
- **Voice Synthesis**: ElevenLabs API
- **Containerization**: Docker
- **Cloud Deployment**: Google Cloud Run (Ready)

---

## 📋 Prerequisites

- Python 3.9+
- Google Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))
- ElevenLabs API Key ([Get it here](https://elevenlabs.io/))

---

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd guardian-voice
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
GOOGLE_API_KEY=your_google_api_key_here
ELEVEN_API_KEY=your_elevenlabs_api_key_here
```

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🐳 Docker Deployment

### Build the Docker Image

```bash
docker build -t guardian-voice .
```

### Run Locally with Docker

```bash
docker run -p 8501:8501 --env-file .env guardian-voice
```

### Deploy to Google Cloud Run

```bash
# Build and push to Google Container Registry
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/guardian-voice

# Deploy to Cloud Run
gcloud run deploy guardian-voice \
  --image gcr.io/YOUR_PROJECT_ID/guardian-voice \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_API_KEY=your_key,ELEVEN_API_KEY=your_key
```

---

## 💡 How It Works

1. **Upload**: User uploads a screenshot of a suspicious message (SMS, Line, WhatsApp, etc.)
2. **Analyze**: Google Gemini 1.5 Flash analyzes the image content for fraud indicators
3. **Detect**: AI determines if the message is a scam or safe
4. **Warn**: If a scam is detected, ElevenLabs generates an urgent voice warning
5. **Protect**: User hears the warning immediately, preventing potential financial loss

---

## 🎨 Features

- ✅ **Real-time Scam Detection**: Powered by Google Gemini 1.5 Flash
- 🔊 **Voice Warnings**: Natural, urgent voice alerts via ElevenLabs
- 🎯 **Elderly-Friendly UI**: Large fonts, clear visuals, accessible design
- 🛡️ **Secure**: API keys stored in environment variables
- ☁️ **Cloud-Ready**: Containerized for Google Cloud Run deployment
- 🎨 **Professional Design**: Custom CSS with "Digital Trust" theme

---

## 🌟 Inspiration

This project was inspired by the growing need to protect vulnerable populations from digital fraud. Elderly individuals often lack the technical knowledge to identify sophisticated scams, making them prime targets. **Guardian Voice** leverages **Responsible AI** principles to create a social good application that:

- Uses AI for protection, not exploitation
- Provides accessible technology for all age groups
- Prevents financial and emotional harm
- Empowers families to protect their loved ones

---

## 📝 License

This project is created for the "AI Partner Catalyst" Hackathon.

---

## 👥 Team

Built with ❤️ for social good.

---

**🛡️ Protect. Warn. Save. Guardian Voice.**

"# guardian-voice" 
