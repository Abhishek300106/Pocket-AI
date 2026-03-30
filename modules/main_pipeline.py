# modules/main_pipeline.py

from modules.transcribe import transcribe_audio
from modules.summarize import summarize_text
from modules.ppt_generator import generate_slide_content, create_ppt
import os
from datetime import datetime

def generate_filename(base_name, suffix, extension):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base_name}_{suffix}_{timestamp}.{extension}"

def generate_ppt_from_audio(audio_path, output_folder="data/output"):
    """
    Input: audio file path
    Output: path to generated PPT file
    """
    os.makedirs(output_folder, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(audio_path))[0]

    transcript_path = os.path.join(output_folder, generate_filename(base_name, "transcript", "txt"))
    summary_path = os.path.join(output_folder, generate_filename(base_name, "summary", "txt"))
    ppt_path = os.path.join(output_folder, generate_filename(base_name, "ppt", "pptx"))

    # 🔹 Step 1: Transcribe audio
    transcript = transcribe_audio(audio_path, output_path=transcript_path)

    # 🔹 Step 2: Summarize transcript
    summary = summarize_text(transcript, output_path=summary_path)

    # 🔹 Step 3: Generate slides from summary
    slides = generate_slide_content(summary)

    # 🔹 Step 4: Create PPT
    create_ppt(slides, output_path=ppt_path)

    return ppt_path, transcript_path, summary_path
