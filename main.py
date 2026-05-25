import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("Invalid or nonexistent API key")

client = genai.Client(api_key=api_key)

config=types.GenerateContentConfig(
    tools=[available_functions],
    system_instruction=system_prompt,
)

parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument('user_prompt', type=str, help='User prompt')
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]
model_name = 'gemini-2.5-flash'



finished = False
for _ in range(15):
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=config,
    )

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if args.verbose:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.function_calls:
        function_results = []
        for function_call in response.function_calls:
            if args.verbose:
                function_call_result = call_function(function_call, verbose=True)
            else:
                function_call_result = call_function(function_call)

            if not function_call_result.parts:
                raise Exception("Missing parts.")

            if function_call_result.parts[0].function_response is None:
                raise Exception("Missing function reponse object.")

            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Missing function response.")

            function_results.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(response.text)
        finished = True
        break

    messages.append(types.Content(role="user", parts=function_results))

if not finished:
    print("Total LLM API calls lapsed.")
    sys.exit(1)
