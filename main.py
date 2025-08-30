import os
import sys
from dotenv import load_dotenv
from google import genai

import config
from functions.all_available_functions import available_functions
from functions.call_function import call_function


def generate_content(client, messages, verbose):
    with open(config.SYSTEM_PROMPT_FILE, "r") as f:
        system_prompt = f.read()

    response = client.models.generate_content(
        model=config.GEMINI_MODEL,
        contents=messages,
        config=genai.types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
        ),
    )
    usage_response_metadata = response.usage_metadata
    if verbose:
        print("Prompt tokens:", usage_response_metadata.prompt_token_count)
        print(
            "Response tokens:",
            usage_response_metadata.candidates_token_count,
        )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if not response.function_calls:
        return response.text

    function_responses = []
    for call in response.function_calls:
        function_response = call_function(call, verbose=verbose)
        if (
            not function_response.parts
            or not function_response.parts[0].function_response.response
        ):
            raise Exception("Empty function call result")
        if verbose:
            print(f"->: {function_response.parts[0].function_response.response}")

        function_responses.append(function_response.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    messages.append(genai.types.Content(role="user", parts=function_responses))


def main():
    load_dotenv()
    user_prompt = sys.argv[1]
    config.VERBOSE = "--verbose" in sys.argv

    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)
    if config.VERBOSE:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        genai.types.Content(
            role="user",
            parts=[
                genai.types.Part(text=user_prompt),
            ],
        ),
    ]
    iters = 0
    while True:
        iters += 1
        if iters > config.MAX_ITERS:
            print(f"Maximum iterations ({config.MAX_ITERS}) reached.")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, config.VERBOSE)
            if final_response:
                print("Final response")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")


if __name__ == "__main__":
    main()
