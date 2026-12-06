from faster_whisper import WhisperModel
from functools import lru_cache


@lru_cache(maxsize=1)
def get_speech_model():

    return WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )


def transcribe_audio(audio_path):

    model = get_speech_model()

    segments, info = model.transcribe(
        audio_path,
        beam_size=3,
        vad_filter=True
    )

    text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    return {
        "text": text.strip(),
        "language": info.language,
        "confidence": round(
            info.language_probability * 100, 2
        )
    }


if __name__ == "__main__":

    print("Loading VoiceDesk AI Speech Engine...")

    get_speech_model()

    print("Speech-to-Text Engine Ready!")
    