# AI Model — API-Powered Voice & Text Assistant

> **Status:** Work in Progress (Active Development)

An experimental AI assistant project built using cloud LLM and speech APIs. The goal of this project is to build a modular AI model powered by external APIs, featuring conversational intelligence, real-time web search, desktop automation, **Text-to-Speech (TTS)**, and an end-to-end **Voice-to-Speech (Speech-to-Text → AI → Text-to-Speech)** pipeline.

---

## Key Features

- **API-Driven AI Core & Intent Routing**
  - **Decision-Making Model (`backend/Model.py`)**: Uses the **Cohere API** (`command-r-plus-08-2024`) to classify user prompts into structured tasks (`general`, `realtime`, `open`, `close`, `play`, `content`, `google search`, `youtube search`, `system`, `generate image`, `reminder`, `exit`).
  - **Conversational Chatbot (`backend/Chatbot.py`)**: Powered by the **Groq API** (`openai/gpt-oss-120b`) with persistent conversation memory stored in `Data/ChatLog.json` and real-time date/time awareness.
  - **Real-Time Search Engine (`backend/RealtimeSearchEngine.py`)**: Combines live Google Search (`googlesearch-python`) with the **Groq API** to answer up-to-date queries.

- **Text-to-Speech (TTS) Model (`backend/TextToSpeech.py`)**
  - Converts AI text responses into natural spoken audio using **`edge-tts`** (default voice: `en-GB-RyanNeural`).
  - Plays generated audio (`Data/speech.mp3`) smoothly via **`pygame`** with automatic handling for long responses.

- **Voice-to-Speech Pipeline (`backend/SpeechToText.py` + `backend/TextToSpeech.py`)**
  - **Speech-to-Text (Voice Input)**: Captures spoken input through a headless Chrome WebDriver running a Web Speech API interface (`Data/Voice.html`), formats punctuation automatically, and translates non-English speech to English via `mtranslate`.
  - **Voice-to-Speech Flow**: Spoken voice input is transcribed to text, processed by the API-powered AI model, and spoken back to the user through the Text-to-Speech engine.

- **Task Automation (`backend/Automation.py`)**
  - Asynchronous execution of system and web tasks: opening/closing apps (`AppOpener`), YouTube search/playback (`pywhatkit`), Google search, system volume controls (`keyboard`), and AI-assisted content generation.

- **Planned / In-Progress Modules**
  - `main.py` — Unified orchestrator connecting the voice pipeline, intent router, backend engines, and GUI.
  - `Frontend/GUI.py` — PyQt5 desktop interface (assets and graphics are included under `Frontend/Graphics/`).
  - `backend/ImageGeneration.py` — AI image generation integration.

---

## Project Structure

```text
.
├── backend/
│   ├── Model.py                  # Cohere-powered intent & task classification
│   ├── Chatbot.py                # Groq-powered conversational AI with chat log memory
│   ├── RealtimeSearchEngine.py   # Live Google Search + Groq LLM synthesis
│   ├── TextToSpeech.py           # edge-tts + pygame Text-to-Speech engine
│   ├── SpeechToText.py           # Selenium Web Speech API + mtranslate STT engine
│   ├── Automation.py             # Async app, web, content, and system automation
│   └── ImageGeneration.py        # (In progress) AI image generation module
├── Frontend/
│   ├── GUI.py                    # (In progress) PyQt5 desktop interface
│   ├── Files/                    # Runtime state files (Mic, Status, Responses, etc.)
│   └── Graphics/                 # UI icons and assistant graphics
├── main.py                       # (In progress) Main application entry point
├── Requirements.txt              # Python dependencies
├── .env.example                  # Sample environment variables template
└── .gitignore
```

---

## Tech Stack

- **Language:** Python 3
- **LLM & Intent APIs:** Groq (`openai/gpt-oss-120b`), Cohere (`command-r-plus-08-2024`), Gemini API (configured for upcoming modules)
- **Speech & Audio:** `edge-tts`, `pygame`, Selenium + Web Speech API, `mtranslate`
- **Search & Automation:** `googlesearch-python`, `pywhatkit`, `AppOpener`, `beautifulsoup4`, `requests`, `keyboard`
- **Desktop UI (Planned):** `PyQt5`

---

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ranjanxcode/AI-model.git
   cd AI-model
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   # .venv\Scripts\activate    # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r Requirements.txt
   ```

4. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your API keys and assistant preferences:
   ```bash
   cp .env.example .env
   ```

   Required variables in `.env`:
   ```env
   CohereAPIKey=your_cohere_api_key_here
   GroqAPIKey=your_groq_api_key_here
   GeminiAPIKey=your_gemini_api_key_here
   Username=YourName
   Assistantname=Jarvis
   AssistantVoice=en-GB-RyanNeural
   InputLanguage=en
   ```

---

## Running Individual Modules

While `main.py` and `Frontend/GUI.py` are being wired together, each backend module can be tested independently from the project root:

```bash
# Test the Cohere intent/decision model
python backend/Model.py

# Test the Groq conversational chatbot
python backend/Chatbot.py

# Test real-time search + AI answering
python backend/RealtimeSearchEngine.py

# Test the Text-to-Speech engine
python backend/TextToSpeech.py

# Test Voice-to-Text speech recognition
python backend/SpeechToText.py
```

---

## Roadmap

- [x] API-based intent classification (`Model.py`)
- [x] Conversational AI chatbot with memory (`Chatbot.py`)
- [x] Real-time web search integration (`RealtimeSearchEngine.py`)
- [x] Text-to-Speech (TTS) audio output (`TextToSpeech.py`)
- [x] Speech-to-Text (STT) voice input (`SpeechToText.py`)
- [x] System and web automation (`Automation.py`)
- [ ] Full Voice-to-Speech loop integration in `main.py`
- [ ] PyQt5 Desktop GUI implementation (`Frontend/GUI.py`)
- [ ] AI Image Generation module (`backend/ImageGeneration.py`)
