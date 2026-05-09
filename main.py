import os
import argparse

from call_function import available_functions
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


if api_key is None:
    raise RuntimeError("API key is required")

def main():
    print("Hello from aiagent!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    is_verbose = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # user_prompt = args.user_prompt
    # user_prompt = "1 good word"

    response = client.models.generate_content(
        model='gemini-2.5-flash'
        , contents=messages
        , config=types.GenerateContentConfig(
            system_instruction=system_prompt
            ,temperature=0
            , tools=[available_functions]
        ),
    )

    # print(response.text)

    if response.usage_metadata is None:
        raise RuntimeError("Error: api called failed")

    if is_verbose:
        print(f"User prompt: {messages[0].parts[0].text}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    function_calls = response.function_calls
    if function_calls is not None:
        for function_call in function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")

    print(f"Response: \n {response.text}")




if __name__ == "__main__":
    main()
