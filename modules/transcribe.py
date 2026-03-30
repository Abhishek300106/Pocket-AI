from google import genai
from google.genai import types
from config import GEMINI_API_KEY
import os

def transcribe_audio(audio_path, output_path="data/output/transcript.txt"):
    client = genai.Client(api_key=GEMINI_API_KEY)

    print("Reading audio file...")
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()

    print("Sending to Gemini for transcription...")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            "Transcribe this audio clearly and accurately:",
            types.Part.from_bytes(
    data=audio_bytes,
    mime_type="audio/mp4"   # ✅ correct for your file
)
        ]
    )

    transcript = response.text

    # Save transcript
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(transcript)

    print("Transcription complete!")

    return transcript