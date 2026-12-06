import asyncio
import edge_tts

from pathlib import Path
from uuid import uuid4


AUDIO_DIR = Path(__file__).resolve().parent.parent / "audio"

AUDIO_DIR.mkdir(exist_ok=True)


VOICES = {

    "English": {
        "Female": "en-IN-NeerjaNeural",
        "Male": "en-IN-PrabhatNeural"
    },

    "Hindi": {
        "Female": "hi-IN-SwaraNeural",
        "Male": "hi-IN-MadhurNeural"
    },

    "Telugu": {
        "Female": "te-IN-ShrutiNeural",
        "Male": "te-IN-MohanNeural"
    }
}


async def generate_voice(
    text,
    language="English",
    gender="Female"
):

    voice = VOICES[language][gender]

    output_path = AUDIO_DIR / f"{uuid4().hex}.mp3"

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice
    )

    await communicate.save(str(output_path))

    return str(output_path)


def text_to_speech(
    text,
    language="English",
    gender="Female"
):

    return asyncio.run(
        generate_voice(
            text,
            language,
            gender
        )
    )


if __name__ == "__main__":

    audio = text_to_speech(
        "Welcome to VoiceDesk AI. How may I assist you?",
        "English",
        "Female"
    )

    print("Voice Generated Successfully!")
    print(audio)
    