import os
import subprocess

import requests
from dotenv import load_dotenv

load_dotenv()

chat_history = []

COHERE_API_KEY = os.getenv("COHERE_API_KEY", "").strip()


def response(user_input, api_key):
    global chat_history
    chat_history.append(f"User: {user_input}")

    prompt = (
        "You are an AI that generates command-line instructions based on user queries. "
        "Your responses should be clear and brief, using small words, but cover the answer completely.\n\n"
        + "\n".join(chat_history)
        + "\nAI:"
    )

    payload = {
        "model": "command",
        "prompt": prompt,
        "max_tokens": 500
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    r = requests.post("https://api.cohere.ai/v2/generate", json=payload, headers=headers, timeout=30)

    if r.status_code == 200:
        data = r.json()
        ai_text = data.get("generations", [{}])[0].get("text", "").strip()
        chat_history.append(f"AI: {ai_text}")
        return ai_text
    else:
        return f"Error {r.status_code}: {r.text}"

def main():
    print(" SEA Shell")

    if not COHERE_API_KEY:
        print("Set COHERE_API_KEY in your environment before using the assistant.")

    while True:
        try:
            cmd = input("<< ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n>> Goodbye.")
            break

        if not cmd:
            continue

        if cmd.lower() in ["exit", "quit"]:
            print(">> Goodbye.")
            break

        if cmd.startswith("~"):
            result = subprocess.run(cmd.replace("~", "", 1), shell=True, capture_output=True, text=True)
            print("<<")
            print(result.stdout)
            if result.stderr:
                print(result.stderr)
            continue

        res = response(cmd, COHERE_API_KEY)
        print(">> " + res)


if __name__ == "__main__":
    main()