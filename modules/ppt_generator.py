from google import genai
from config import GEMINI_API_KEY
from pptx import Presentation
import json
import os


# 🔹 Clean bullet points (Fix 3)
def clean_text(text, max_words=6):
    words = text.split()
    return " ".join(words[:max_words])


# 🔹 Step 1: Generate slide structure using Gemini
def generate_slide_content(summary):
    client = genai.Client(api_key=GEMINI_API_KEY)

    print("Generating slide structure using Gemini...")

    prompt = f"""
    Convert the following summary into a clean PowerPoint presentation.

    STRICT RULES:
    - Maximum 5 slides only
    - Each slide = MAX 3 bullet points
    - Each bullet point = MAX 6 words
    - Keep text very short and crisp
    - No paragraphs
    - No explanations

    Return ONLY JSON:
    [
      {{
        "title": "Slide Title",
        "content": ["Short point", "Short point"]
      }}
    ]

    Summary:
    {summary}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    # 🔹 Clean JSON (important)
    if "```" in raw_text:
        raw_text = raw_text.split("```")[1]
        raw_text = raw_text.replace("json", "").strip()

    try:
        slides = json.loads(raw_text)
    except Exception as e:
        print("JSON parsing failed. Raw response:")
        print(raw_text)
        raise e

    return slides


# 🔹 Step 2: Create PPT file
def create_ppt(slides, output_path="data/output/final_presentation.pptx"):
    print("Creating PowerPoint...")

    prs = Presentation()

    for slide_data in slides:
        slide_layout = prs.slide_layouts[1]  # Title + Content
        slide = prs.slides.add_slide(slide_layout)

        title = slide.shapes.title
        content = slide.placeholders[1]

        # Set title
        title.text = slide_data.get("title", "Slide")

        # 🔹 Fix 2: Limit to 3 bullet points
        raw_points = slide_data.get("content", [])[:3]

        # 🔹 Fix 3: Trim each point
        clean_points = [clean_text(point) for point in raw_points]

        content.text = "\n".join(clean_points)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)

    print(f"PPT created: {output_path}")