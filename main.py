import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("no api key found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def main():

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {user_prompt}")
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free", messages=messages, tools=available_functions
        )

        if response.usage is None:
            raise RuntimeError(
                "No usage data in response - API request may have failed"
            )

        message = response.choices[0].message
        messages.append(message)

        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise RuntimeError(
                        f"{tool_call.function.name} returned empty result"
                    )
                messages.append(result_message)
                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            print(f"Final response:\n{message.content}")
            break
    else:
        print("agent did not respond after 20 iterations")
        sys.exit(1)


if __name__ == "__main__":
    main()
