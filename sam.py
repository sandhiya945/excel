import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found!")
    raise SystemExit

client = genai.Client(api_key=api_key)

print("\n GEMINI AI CHATBOT ")

model_name = input("Enter Gemini Model Name: ")

question = input("Enter Your Question: ")

if not model_name or not question:
    
    print("Please enter both model name and question.")
    raise SystemExit
response = client.models.generate_content(
        model=model_name,
        contents=question
    )

print("\nGEMINI AI RESPONSE ")
print(response.text)