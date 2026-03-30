# test_pipeline.py
from modules.main_pipeline import generate_ppt_from_audio

ppt_path, transcript_path, summary_path = generate_ppt_from_audio("data/input_audio/sample.wav")
print("✅ PPT:", ppt_path)
print("✅ Transcript:", transcript_path)
print("✅ Summary:", summary_path)