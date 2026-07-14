MODEL = "gpt-4o"
MAX_TOKENS = 1024
TEMPERATURE = 0.5

import os
import sys
import time
from dotenv import load_dotenv
import openai

# Ingest Secrets Securely
load_dotenv()
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    print("Error: GITHUB_TOKEN is missing from environment variables.")
    sys.exit(1)

# Client Initialization
client = openai.OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=GITHUB_TOKEN,
)

def main():
    # File Handling
    try:
        with open('document.txt', 'r', encoding='utf-8') as f:
            document_text = f.read()
    except FileNotFoundError:
        print("Error: 'document.txt' not found.")
        sys.exit(1)

    # API Invocations & Error Handling
    attempts = 2
    for attempt in range(attempts):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                temperature=TEMPERATURE,
                messages=[
                    {"role": "system", "content": "You are a precise summariser. Answer in 3 bullet points."},
                    {"role": "user", "content": document_text}
                ]
            )
            # Output the response payload text
            print(response.choices[0].message.content)
            break
        except openai.AuthenticationError:
            # Print exactly "Check your API key" and exit cleanly
            print("Check your API key")
            sys.exit(1)
        except openai.RateLimitError as e:
            if attempt == 0:
                print(f"Rate limit warning: {e}. Waiting 10 seconds before retrying...")
                time.sleep(10)
                continue
            else:
                print("Rate limit error: Giving up after retry.")
                sys.exit(1)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
