import os
import random
import asyncio
import pygame
import edge_tts
from dotenv import dotenv_values

# Resolve base directories dynamically
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# If script is inside backend/, project root is one level up
PROJECT_ROOT = os.path.dirname(CURRENT_DIR) if os.path.basename(CURRENT_DIR) == "backend" else CURRENT_DIR

# Load environment variables from project root
env_path = os.path.join(PROJECT_ROOT, ".env")
env_vars = dotenv_values(env_path)

# Fallback directly to the Jarvis British voice
AssistantVoice = env_vars.get("AssistantVoice", "en-GB-RyanNeural")

# Ensure Data folder is saved cleanly in the project root
DATA_DIR = os.path.join(PROJECT_ROOT, "Data")
os.makedirs(DATA_DIR, exist_ok=True)
AUDIO_FILE = os.path.join(DATA_DIR, "speech.mp3")

async def TextToAudioFile(text: str) -> None:
    communicate = edge_tts.Communicate(
        text=text,
        voice=AssistantVoice,
        pitch="-3Hz",
        rate="+0%"
    )
    await communicate.save(AUDIO_FILE)

def TTS(text: str, func=lambda r=None: True) -> bool:
    try:
        # Generate speech file
        asyncio.run(TextToAudioFile(text))

        # Initialize pygame mixer
        pygame.mixer.init()
        pygame.mixer.music.load(AUDIO_FILE)
        pygame.mixer.music.play()

        # Playback loop
        clock = pygame.time.Clock()
        while pygame.mixer.music.get_busy():
            if not func():
                pygame.mixer.music.stop()
                break
            clock.tick(10)

        return True

    except Exception as e:
        print(f"Error in TTS: {e}")
        return False

    finally:
        try:
            # Unload audio to release OS file locks
            if pygame.mixer.get_init():
                pygame.mixer.music.stop()
                pygame.mixer.music.unload()
                pygame.mixer.quit()
        except Exception as e:
            print(f"Error releasing audio resources: {e}")

        # Notify callback that playback finished
        try:
            func(False)
        except TypeError:
            func()

def TextToSpeech(text: str, func=lambda r=None: True):
    sentences = [s.strip() for s in str(text).split(".") if s.strip()]

    responses = [
        "The rest of the result has been printed to the chat screen, kindly check it out sir.",
        "The rest of the text is now on the chat screen, sir, please check it.",
        "You can see the rest of the text on the chat screen, sir.",
        "The remaining part of the text is now on the chat screen, sir.",
        "Sir, you'll find more text on the chat screen for you to see."
    ]

    # Handle long text truncation
    if len(sentences) > 4 and len(text) >= 250:
        short_prompt = ". ".join(sentences[:2]) + ". " + random.choice(responses)
        TTS(short_prompt, func)
    else:
        TTS(text, func)

if __name__ == "__main__":
    print(f"Loaded Assistant Voice: {AssistantVoice}")
    while True:
        user_input = input("Enter the text: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting TTS engine...")
            break
        if user_input:
            TextToSpeech(user_input)
