import google.generativeai as gen
from dotenv import load_dotenv
import os

load_dotenv() 

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

gen.configure(api_key=GEMINI_API_KEY)
model=gen.GenerativeModel("gemini-1.5-flash")

def generate_product_description(title:str,tone:str="")->list[str]:
    tone_text = f" Make all descriptions sound {tone}." if tone else ""

    prompt = f"""
    You are an AI marketplace assistant and expert copywriter.
    Write 4-5 different product descriptions for: "{title}".{tone_text}
    Make each description unique:
    1. Focus on convenience
    2. Focus on features
    3. Focus on problem/solution
    4. Short & snappy
    Keep each under 30 words.
    Format each description as: Option X: <description>
    """

    response=model.generate_content(prompt)

    descriptions = []
    if response.candidates:
        text = response.candidates[0].content.parts[0].text
        descriptions = [d.strip() for d in text.split("\n") if d.strip()]


    return descriptions

# print(generate_description("bts posters"))