import os
import argparse
from functions.call_function import schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file, call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import SYSTEM_PROMPT


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None: 
    raise RuntimeError("GEMINI_API_KEY not found, required for this project...")


def main():    
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="This an AI Agent that uses Gemini Flash 2.5")
    parser.add_argument("user_prompt", type=str, help="User prompt to ask the AI")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    available_functions = types.Tool(
        function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
    )

    config = types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT)
    
    success = False

    for i in range(20):
         
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=config
        )
        

        if response.candidates is not None:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata == None:
            raise RuntimeError("API Request for Gemini was failed...")
        

        if not response.function_calls:
            print("Response:", response.text)
            success = True
            break

        if response.function_calls:
            function_results = []

            for function_call in response.function_calls:
                function_call_result = call_function(function_call)

                if len(function_call_result.parts) == 0:
                    raise Exception('function call has no parts in it')
    
                if type(function_call_result.parts[0].function_response) != types.FunctionResponse:
                    raise Exception('function_response is not of the required type')

                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    if not success:
        exit(1)



if __name__ == "__main__":
    main()
