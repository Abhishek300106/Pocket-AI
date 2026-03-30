from modules.transcribe import transcribe_audio
from modules.summarize import summarize_text
from modules.ppt_generator import generate_slide_content, create_ppt

import os
from datetime import datetime


def generate_filename(base_name, suffix, extension):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base_name}_{suffix}_{timestamp}.{extension}"


if __name__ == "__main__":
    audio_file = "data/input_audio/sample.wav"  # now supports wav/mp4/mp3

    base_name = os.path.splitext(os.path.basename(audio_file))[0]

    transcript_path = f"data/output/{generate_filename(base_name, 'transcript', 'txt')}"
    summary_path = f"data/output/{generate_filename(base_name, 'summary', 'txt')}"
    ppt_path = f"data/output/{generate_filename(base_name, 'ppt', 'pptx')}"

    transcript = transcribe_audio(audio_file, output_path=transcript_path)

    summary = summarize_text(transcript, output_path=summary_path)

    slides = generate_slide_content(summary)

    create_ppt(slides, output_path=ppt_path)

    print("\n✅ Files generated:")
    print(transcript_path)
    print(summary_path)
    print(ppt_path)