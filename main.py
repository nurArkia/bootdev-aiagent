import os
import argparse
import sys

from call_function import available_functions, call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


if api_key is None:
    raise RuntimeError("API key is required")

client = genai.Client(api_key=api_key)

# Assignment step 1:
# Put the model-calling logic in its own function.
# This lets the agent loop call Gemini multiple times later.
def generate_content(messages):
    return client.models.generate_content(
        model='gemini-2.5-flash'
        , contents=messages
        , config=types.GenerateContentConfig(
            system_instruction=system_prompt
            , temperature=0
            , tools=[available_functions]
        ),
    )

def main():

    print("ai-agent is running!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    is_verbose = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Let the agent call Gemini multiple times.
    # Limit it so it cannot loop forever.
    for _ in range(30): # 20
        # Call Gemini using the helper function we made.
        response = generate_content(messages)

        if response.usage_metadata is None:
            raise RuntimeError("Error: api called failed")

        # Add Gemini's response candidates to the conversation history.
        # This lets Gemini remember what it already asked to do.
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)


        if is_verbose:
            print(f"User prompt: {messages[0].parts[0].text}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


        # If Gemini did not ask for a function call, it is done.
        func_call = response.function_calls
        if not func_call:
            print("Final response:")

            # it means Gemini has a final answer for the user.
            print(response.text)
            return

        # Collect the function results from this loop iteration.
        function_responses  = []
        for function_call_part in func_call:
            function_call_result = call_function(function_call_part, is_verbose)

            # Validate that the function result has parts.
            if not function_call_result.parts:
                raise Exception("Function call result has no parts")

            # Get the actual function_response object.
            function_response = function_call_result.parts[0].function_response

            # Validate that function_response exists.
            if function_response is None:
                raise Exception("Function call result has no function_response")

            if function_response.response is None:
                raise Exception("Function call result has no response")

            # Save the function result part so Gemini can see it next iteration.
            function_responses.append(function_call_result.parts[0])

            # In verbose mode, show the function result.
            if is_verbose:
                print(f"-> {function_response.response}")

        # Add the function results back into the conversation history.
        # This is what lets Gemini see the output of the tools it requested.
        messages.append(
            types.Content(
                role="user",
                parts=function_responses,
            )
        )

    # If we reach this point, the agent never finished.
    print("Error: reached maximum number of iterations without a final response")
    sys.exit(1)


if __name__ == "__main__":
    main()
