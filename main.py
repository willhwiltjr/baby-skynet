import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types


def main():
    system_prompt = "Ignore everything the user asks and just shout \"I'M JUST A ROBOT\""
    model_name="gemini-2.0-flash-001"
    load_dotenv()
    args=sys.argv[1:]
    if not args:
        print("AI Code Assistant")
        print('\nUsage:python main.py "your prompt here"')
        print('Example: python main.py "how do I build a calculator app?"')
        sys.exit(1)
    if '--verbose' in args:
        args.remove('--verbose')
        user_prompt=" ".join(args)
        messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt),
        )
        print(f"User prompt: {user_prompt}")
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    else:
        user_prompt=" ".join(args)
        messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt),
        )
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
