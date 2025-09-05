# audio.py
from gtts import gTTS

def create_audio_file(script_text, filename="morning_briefing.mp3"):
    """Converts the given text script into an MP3 audio file."""
    print(f"Creating audio file: {filename}...")
    try:
        tts = gTTS(text=script_text, lang='en', tld='co.in', slow=False)
        tts.save(filename)
        print(f"Successfully saved audio to {filename}")
    except Exception as e:
        print(f"Error creating audio file: {e}")