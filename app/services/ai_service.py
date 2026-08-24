import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def generate_agricultural_advice(crop_name, problem_name, details):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an expert agricultural AI assistant helping a farmer.

Crop: {crop_name}
Identified Problem: {problem_name}
Additional Symptoms: {details or "None provided"}

Provide concise advice in exactly these three sections:

1. Possible Cause
2. Recommended Action
3. Prevention Tip

Use practical, easy-to-understand language.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text