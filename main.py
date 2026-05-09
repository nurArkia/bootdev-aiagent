import os
import argparse

from call_function import available_functions, call_function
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

    # Assignment step 10.4:
    # Create a list to store function response parts.
    # This will be used in a later lesson.
    function_response_parts = []

    # Assignment step 10:
    # If Gemini requested one or more function calls, execute them.
    if response.function_calls:

        # Assignment step 10:
        # Loop through each requested function call.
        for function_call_part in response.function_calls:

            # Assignment step 10:
            # Actually call the real Python function through our call_function helper.
            function_call_result = call_function(function_call_part, is_verbose)

            # Assignment step 10.1:
            # Make sure call_function returned at least one part.
            if not function_call_result.parts:
                raise Exception("Function call result has no parts")

            # Assignment step 10.2:
            # Get the function_response object from the first returned part.
            function_response = function_call_result.parts[0].function_response

            # Assignment step 10.2:
            # Make sure the function_response exists.
            if function_response is None:
                raise Exception("Function call result has no function_response")

            # Assignment step 10.3:
            # Make sure the actual response dictionary exists.
            if function_response.response is None:
                raise Exception("Function call result has no response")

            # Assignment step 10.4:
            # Save the function response part for later use.
            function_response_parts.append(function_call_result.parts[0])

            # Assignment step 10.5:
            # In verbose mode, print the function result.
            if is_verbose:
                print(f"-> {function_response.response}")
    else:
        print(f"Response: \n {response.text}")




if __name__ == "__main__":
    main()
