from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def issue_r(image):
    promt= """tell me about the error of this picture in 100 words.
    make sure to add necesssary markdown to differentiate different section """
    respons = client.models.generate_content(
     model="gemini-3-flash-preview",
     contents=[image,promt]
    )
    return respons.text

def Solution(image,option):
    promt= f"give me the {option} of this picture and explain it in 50 words. Make sure to add markdown to differentiate the options"
    respons = client.models.generate_content(
     model="gemini-3-flash-preview",
     contents=[image,promt]
    )
    return respons.text


