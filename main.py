import os
import logging
import shutil
import time
from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import openai

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log',
    filemode='w'
)

logging.info("Application starting up.")

def load_manual_dotenv():
    logging.info("Attempting to load .env file.")
    try:
        with open('.env') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip().strip('"\'')
                    os.environ.setdefault(key, value)
                    logging.info(f"Loaded environment variable: {key}")
    except FileNotFoundError:
        logging.warning(".env file not found. Continuing without it.")

load_manual_dotenv()

logging.info("Initializing OpenAI client.")
api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    logging.error("OPENAI_API_KEY not found in environment!")
client = openai.OpenAI(api_key=api_key)
logging.info("OpenAI client initialized.")

app = FastAPI()

# Create debug directory
os.makedirs("debug_audio", exist_ok=True)

class CorrectRequest(BaseModel):
    text: str

@app.get("/api_status")
def read_root():
    return {"status": "ok"}

@app.post("/correct")
def correct_text(request: CorrectRequest):
    try:
        logging.info(f"Received correction request for text: {request.text[:30]}...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that corrects spelling, grammar, and punctuation in text."},
                {"role": "user", "content": f"Correct the following text: {request.text}"}
            ]
        )
        corrected_text = response.choices[0].message.content
        logging.info("Successfully generated correction.")
        return {"corrected_text": corrected_text}
    except Exception as e:
        logging.error(f"An error occurred during correction: {e}", exc_info=True)
        return {"error": str(e)}

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    try:
        logging.info(f"Received audio file for transcription: {file.filename}")
        
        # Save the file for debugging
        timestamp = int(time.time() * 1000)
        debug_filename = f"debug_audio/{timestamp}_{file.filename}"
        with open(debug_filename, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        logging.info(f"Saved debug audio to {debug_filename}")
        
        # Reset file pointer to beginning after reading/saving
        file.file.seek(0)

        # The OpenAI API expects a file-like object
        # We pass the saved file to ensure it's a valid file on disk (optional, but safer)
        # Actually, let's pass the open file object of the saved file to be sure
        with open(debug_filename, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
            
        logging.info("Successfully generated transcription.")
        return {"transcription": transcription.text}
    except Exception as e:
        logging.error(f"An error occurred during transcription: {e}", exc_info=True)
        return {"error": str(e)}

# Mount static files - MUST be last to avoid overriding API routes
app.mount("/", StaticFiles(directory="static", html=True), name="static")

logging.info("Application startup complete.")