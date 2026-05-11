import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("missing api key")

def main():
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        resp = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0, tools=[available_functions])
            )
        if resp.candidates and len(resp.candidates) > 0:
            for candidate in resp.candidates:
                messages.append(candidate.content)
        if resp.usage_metadata is None:
            raise RuntimeError("missing usage metadata")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
        print("Response:")
        if resp.function_calls and len(resp.function_calls) > 0:
            for call in resp.function_calls:
                function_call_result = call_function(function_call=call, verbose=args.verbose)
            if not function_call_result.parts:
                raise Exception('missing expected property "parts"')
            if function_call_result.parts[0].function_response is None:
                raise Exception('no response')
            if function_call_result.parts[0].function_response.response is None:
                raise Exception('function failed to return a response')
        
            function_results = [function_call_result.parts[0]]
            messages.append(types.Content(role="user", parts=function_results))
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            if _ == 20:
                print('max function call limit reached, exiting')
                sys.exit(1)
        else:
            print(resp.text)
            return
        

if __name__ == "__main__":
    main()
