import requests
import sys
import os

def analyze_argument(argument):
    HUGGINGFACE_API_TOKEN = os.getenv('HUGGINGFACE_API_TOKEN')

    if not HUGGINGFACE_API_TOKEN:
        print("Error: HUGGINGFACE_API_TOKEN environment variable is not set.")
        print("Please set your Hugging Face API token: export HUGGINGFACE_API_TOKEN=your_token_here")
        sys.exit(1)

    API_URL = "https://router.huggingface.co/novita/v3/openai/chat/completions"
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_TOKEN}"}
    payload = {
        "messages": [
            {
                "role": "user",
                "content": f"You are an eloquent, ruthless intellectual — the type who could dismantle an argument with a calm voice and a sharpened wit. Someone just made this argument: {argument} Respond with a confident, logical, and slightly sarcastic counterargument that clearly explains why the original point is wrong. Use 3–5 strong, well-reasoned points. Keep the tone intelligent and composed, with just enough humor to make it clear the original argument doesn't hold up. It should feel like common sense is being restored. No disclaimers, just show how weak the original logic is.",
            }
        ],
        "model": "deepseek/deepseek-v3-0324",
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        response_data = response.json()

        if "choices" not in response_data:
            if "error" in response_data:
                print(f"API Error: {response_data['error']}")
            else:
                print(f"Error: Unexpected API response structure: {response_data}")
            sys.exit(1)

        return response_data["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"Error parsing API response: Missing key {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide an argument to analyze.")
        sys.exit(1)

    argument = sys.argv[1]
    response = analyze_argument(argument)
    print(response)