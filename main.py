import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None: 
    raise RuntimeError("GEMINI_API_KEY not found, required for this project...")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="This an AI Agent that uses Gemini Flash 2.5")
parser.add_argument("user_prompt", type=str, help="User prompt to ask the AI")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=messages
)

if response.usage_metadata == None:
    raise RuntimeError("API Request for Gemini was failed...")

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print("Response:", response.text)
