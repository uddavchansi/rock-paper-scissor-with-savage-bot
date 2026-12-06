
import os
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

# Load API key from .env
load_dotenv(Path(__file__).with_name(".env"))

api_key = os.getenv("ELEVENLABS_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

# Connect to ElevenLabs
bot = ElevenLabs(api_key=api_key)

# Generate the voice line
audio = bot.text_to_speech.convert(
    text="Three rounds? Excellent. I get to embarrass you three times!",
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    model_id="eleven_v3",
    output_format="mp3_44100_128"
)

# Play the voice line
from playsound3 import playsound

with open("savage_bot/bo3_2.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)

playsound("voice.mp3")
