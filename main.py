import os
import argparse
from prompts import *
from functions.call_function import *
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    parser = argparse.ArgumentParser(description="Chatbot assistant")
    parser.add_argument("user_prompt", type=str, help="User prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI api_key not found")
    
    client = genai.Client(api_key=api_key)

    for _ in range(20):            
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], 
                system_instruction=system_prompt 
            ),
        )

        if not response.usage_metadata:
            raise RuntimeError("No api response")
        
        if response.candidates:
            for c in response.candidates:
                messages.append(c.content)
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception("No parts")
                if not function_call_result.parts[0].function_response:
                    raise Exception("No function response")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("No function result")
                function_results.append(function_call_result.parts[0])
                print(f"-> {function_call_result.parts[0].function_response.response}")
                messages.append(types.Content(role="user", parts=function_results))
        else:
            print("Response:")
            print(response.text)
            return
    print("Maximum number of cycles reached. Exiting program")
    exit(1)
        

if __name__ == "__main__":
    main()
