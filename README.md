# AI Keyboard

A web-based voice transcription and text correction application powered by OpenAI's Whisper and GPT models.

## Overview

AI Keyboard is a real-time voice-to-text application that provides:
- **Live Audio Transcription**: Continuous speech-to-text using OpenAI Whisper
- **Intelligent Text Correction**: Automatic spelling, grammar, and punctuation fixes using GPT-3.5-turbo
- **Streaming Interface**: Real-time transcription with 3-second audio chunks
- **Microphone Selection**: Choose from available audio input devices

## Features

### Implemented
- ✅ Real-time audio recording and transcription
- ✅ OpenAI Whisper API integration (whisper-1 model)
- ✅ GPT-3.5-turbo for text correction
- ✅ Web-based interface with microphone selection
- ✅ Audio chunk streaming (3-second intervals)
- ✅ Debug audio storage for troubleshooting
- ✅ Comprehensive logging system
- ✅ Manual .env file loading (production-ready)

### Architecture

```
┌─────────────────┐
│  Web Interface  │  (Vanilla JS + Web Audio API)
│  (index.html)   │
└────────┬────────┘
         │ HTTP/FormData
         ▼
┌─────────────────┐
│  FastAPI Server │  (Python + uvicorn)
│   (main.py)     │
└────────┬────────┘
         │ REST API
         ▼
┌─────────────────┐
│   OpenAI API    │  (Whisper + GPT-3.5)
└─────────────────┘
```

## Tech Stack

**Backend:**
- FastAPI - Modern Python web framework
- OpenAI Python SDK - API integration
- uvicorn - ASGI server
- Python 3.12+

**Frontend:**
- Vanilla JavaScript
- MediaRecorder API (audio/webm)
- Responsive CSS design

**Package Management:**
- `uv` - Fast Python package manager

## Setup

### Prerequisites
- Python 3.12 or higher
- OpenAI API key
- Modern web browser with microphone access

### Installation

1. **Clone the repository**
   ```bash
   cd ~/Programs
   git clone https://github.com/prabhanshu11/ai-keyboard.git
   cd ai-keyboard
   ```

2. **Create virtual environment**
   ```bash
   uv venv
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   uv pip install fastapi openai python-multipart uvicorn
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   echo 'OPENAI_API_KEY=sk-your-key-here' > .env
   ```

### Running the Server

```bash
source .venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000
```

Access the application at: http://localhost:8000

## API Endpoints

### `GET /api_status`
Health check endpoint.

**Response:**
```json
{"status": "ok"}
```

### `POST /correct`
Correct spelling, grammar, and punctuation in text.

**Request:**
```json
{
  "text": "this is a testt of the speling corector"
}
```

**Response:**
```json
{
  "corrected_text": "This is a test of the spelling corrector."
}
```

### `POST /transcribe`
Transcribe audio to text using Whisper.

**Request:** FormData with audio file
- Field: `file`
- Format: audio/webm

**Response:**
```json
{
  "transcription": "Hello, this is the transcribed text."
}
```

## Usage

1. **Open the web interface** at http://localhost:8000
2. **Select your microphone** from the dropdown (or use default)
3. **Click "Start Recording"** to begin transcription
4. **Speak naturally** - transcription appears in real-time
5. **Click "Stop"** to end the session

### Audio Processing
- Records in 3-second chunks for responsive streaming
- Automatically saves debug audio to `debug_audio/` folder
- Uses audio/webm format (Safari fallback included)

## Development Journey

### Key Technical Decisions

**Environment Variable Loading:**
Initially used `python-dotenv`, but encountered issues with `uvicorn` subprocess environment. Implemented manual `.env` file parsing for reliability:

```python
def load_manual_dotenv():
    with open('.env') as f:
        for line in f:
            key, value = line.split('=', 1)
            os.environ.setdefault(key.strip(), value.strip())
```

**Virtual Environment Management:**
Experienced `certifi` dependency corruption. Solution: "nuke and pave" approach:
```bash
rm -rf .venv
uv venv
uv pip install <dependencies>
```

See `intial_website_setup_problem.md` for detailed troubleshooting notes.

## Project Structure

```
ai-keyboard/
├── main.py                 # FastAPI backend server
├── static/
│   └── index.html         # Web interface
├── debug_audio/           # Debug audio recordings
├── .env                   # Environment variables (gitignored)
├── .env.example           # Example environment config
├── app.log               # Application logs
├── server.log            # Server logs
└── README.md             # This file
```

## Logging

Comprehensive logging enabled by default:
- **Level:** DEBUG
- **File:** app.log
- **Format:** `%(asctime)s - %(levelname)s - %(message)s`

Monitor logs:
```bash
tail -f app.log
```

## Troubleshooting

### "OPENAI_API_KEY not found in environment"
1. Verify `.env` file exists: `cat .env`
2. Check API key format: `OPENAI_API_KEY=sk-...`
3. Restart uvicorn server

### Microphone not working
1. Check browser permissions (allow microphone access)
2. Try different microphone from dropdown
3. Check browser console for MediaRecorder errors

### audio/webm not supported
Safari may not support audio/webm. The app automatically falls back to default MediaRecorder format.

### Virtual environment issues
If packages appear installed but import fails:
```bash
rm -rf .venv
uv venv
source .venv/bin/activate
uv pip install --force-reinstall <dependencies>
```

## Future Roadmap

### Planned Features
- [ ] Real-time text correction as you type
- [ ] Custom wake words or hotkeys
- [ ] Multi-language transcription support
- [ ] Voice commands for editing (delete, undo, etc.)
- [ ] User authentication and API key management
- [ ] Audio format optimization (reduce bandwidth)
- [ ] Mobile-responsive design improvements
- [ ] Deployment guide (Docker, systemd service)

### Potential Integrations
- [ ] System-wide keyboard integration (Linux/X11)
- [ ] Browser extension
- [ ] Desktop application (Electron/Tauri)
- [ ] Android keyboard app (original vision - see progress.txt)

## Related Projects

- **omarchy-voice-typing**: AssemblyAI-based voice typing for Hyprland/hyprwhspr
- **omarchy-layout-fix**: Keyboard layout fixes for Dvorak/QWERTY switching

## Contributing

This is a personal project, but suggestions and bug reports are welcome via GitHub Issues.

## License

Private project - all rights reserved.

## Author

**Prabhanshu**  
- GitHub: [@prabhanshu11](https://github.com/prabhanshu11)
- Email: mail.prabhanshu@gmail.com

---

**Note:** This project was developed with assistance from AI (ChatGPT/Claude). See `progress.txt` for detailed development history.
