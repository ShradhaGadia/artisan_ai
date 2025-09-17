import google.generativeai as gen
from dotenv import load_dotenv
import os

load_dotenv() 

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

gen.configure(api_key=GEMINI_API_KEY)
model=gen.GenerativeModel("gemini-2.5-flash-lite")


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

def generate_upscale_description(title: str, price: str = "", audience: str = ""):
    context=[]
    if price:
        context.append(f"Price: {price}")
    if audience:
        context.append(f"Target Audience: {audience}")
    context_text = "\n".join(context) if context else "No extra info provided."
    prompt=f"""
    You are an AI marketplace assistant.
    Product: {title}
    {context_text}

    Generate 2-3 short recommendations:
    1. A catchy marketing hook
    2. A smart upsell or bundle idea
    3. A price justification (if price is provided)
    Keep it concise and under 30 words each.
    Format each description as: Option X: <description>
    """
    response=model.generate_content(prompt)
    descriptions=[]
    if response.candidates:
        text = response.candidates[0].content.parts[0].text
        descriptions = [d.strip() for d in text.split("\n") if d.strip()]

    return descriptions

def generate_color_palette(title: str, tone: str = "") -> list[str]:
    tone_text = f" in a {tone} style" if tone else ""
    prompt = f"""
    Generate 5 hex color codes suitable for this product: "{title}"{tone_text}.
    Return only the hex codes like: #FFFFFF, #123456
    """
    response = model.generate_content(prompt)
    colors = []
    if response.candidates:
        text = response.candidates[0].content.parts[0].text
        colors = [c.strip() for c in text.split(",") if c.strip()]
    return colors