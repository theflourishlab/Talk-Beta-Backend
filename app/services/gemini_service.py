import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

def generate_daily_prompt_text():
    """Generates a daily speaking prompt using Gemini."""
    model = genai.GenerativeModel('gemini-flash-latest')
    response = model.generate_content(
        "Generate a short, thought-provoking question or topic for a daily speaking exercise. "
        "It should be simple, open-ended, and suitable for a 1-minute impromptu speech. "
        "Return ONLY the prompt text, nothing else."
    )
    return response.text.strip()

def generate_daily_image_url(prompt_text):
    """
    Generates an image based on the prompt.
    """
    try:
        # Try using the experimental image generation model
        # Note: The syntax for image generation might differ. 
        # For 'generateContent' on an image model, it might return an image blob.
        # However, without specific documentation on this experimental model's API via this lib,
        # we will try the standard generate_content.
        # If it returns an image, we need to handle it.
        # BUT, usually image generation returns a different object or requires a different method.
        # Given the uncertainty and the need for a URL, we will stick to the Unsplash fallback 
        # for reliability in this demo, unless we are sure.
        
        # Let's stick to the reliable Unsplash method for now to ensure the app works immediately.
        # We use Gemini to get the best keyword.
        model = genai.GenerativeModel('gemini-flash-latest')
        keyword_response = model.generate_content(
            f"For the topic '{prompt_text}', give me one single visual keyword (noun) to search for an image. "
            "Example: 'Nature', 'City', 'Book'. Return ONLY the word."
        )
        keyword = keyword_response.text.strip()
        return f"https://source.unsplash.com/1600x900/?{keyword}"
    except Exception:
        return "https://source.unsplash.com/1600x900/?abstract"

def generate_daily_clarity_text():
    """Generates a daily clarity challenge (tongue twister or complex sentence)."""
    model = genai.GenerativeModel('gemini-flash-latest')
    response = model.generate_content(
        "Generate a short paragraph for a 'slow down' speaking exercise. "
        "It should be designed to be read aloud slowly and deliberately for about 40 seconds. "
        "Focus on complex articulation, alliteration, and clear enunciation. "
        "Length should be approximately 60-80 words. "
        "Return ONLY the paragraph text, nothing else."
    )
    return response.text.strip()

def generate_daily_expansion_text():
    """Generates a simple base sentence for the expansion exercise."""
    model = genai.GenerativeModel('gemini-flash-latest')
    response = model.generate_content(
        "Generate a very simple, short sentence (Subject + Verb + Object/Adjective). "
        "It should be boring and lack detail, suitable for an 'expansion' exercise where the user adds detail. "
        "Examples: 'The dog barked.', 'The car is red.', 'I ate lunch.' "
        "Return ONLY the sentence text, nothing else."
    )
    return response.text.strip()
