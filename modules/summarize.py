from google import genai
from config import GEMINI_API_KEY
import os
import time

def summarize_text(transcript, output_path="data/output/summary.txt"):
    client = genai.Client(api_key=GEMINI_API_KEY)

    print("Sending transcript to Gemini for summarization...")

    prompt = f"""
    Summarize the following transcript into:
    - A short paragraph summary
    - 5–10 key bullet points
    - Important insights or conclusions

    Transcript:
    {transcript}
    """

    # Retry logic (VERY IMPORTANT)
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            summary = response.text

            # Save summary
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(summary)

            print("Summarization complete!")
            return summary

        except Exception as e:
            print(f"Error: {e}")
            print("Retrying in 5 seconds...")
            time.sleep(5)

    print("Failed after multiple attempts.")
    return None