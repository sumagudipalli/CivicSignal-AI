
import os

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_opinion_summary(opinions):

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing from your .env file."
        )

    if not opinions:
        return "No opinions available to summarize."

    client = genai.Client(api_key=API_KEY)

    opinion_text = "\n".join(
        f"- {opinion}" for opinion in opinions
    )

    prompt = f"""
    Analyze the following public opinions.

    Generate a concise, neutral summary explaining:
    1. The main public concern.
    2. Common suggestions from citizens.
    3. The improvement citizens are requesting.

    Do not invent facts or make unsupported claims.
    Do not identify or profile individual citizens.

    Public opinions:
    {opinion_text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
