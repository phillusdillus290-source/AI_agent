import sys

import os

from dotenv import load_dotenv

import argparse

from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("api_key is missing")

from google import genai

from google.genai import types

from call_function import available_functions, call_function

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

def main():
    function_call_result_list = []
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
    )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    metadata = response.usage_metadata
    if metadata == None:
        raise RuntimeError("Empty metadata")
    if args.verbose == True:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            if not function_call_result.parts:
                raise Exception("Empty content parts list")
            if not function_call_result.parts[0].function_response:
                raise Exception("Empty content response")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Empty response")
            function_call_result_list.append(function_call_result.parts[0])
            if args.verbose == True:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_call_result_list))
    else:
        print(response.text)
        return True

if __name__ == "__main__":
    for _ in range(20):
        if main():
            break
        if _ == 19:
            print("Failed to come up with response within iteration limit")
            sys.exit(1)
        