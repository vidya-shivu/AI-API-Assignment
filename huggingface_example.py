from dotenv import load_dotenv
import os
import requests

# Load environment variables
load_dotenv()

API_KEY = os.getenv("HUGGINGFACE_API_KEY")

# Free model
API_URL = "https://api-inference.huggingface.co/models/gpt2"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}


def query(prompt):
    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json={"inputs": prompt}
        )

        result = response.json()

        # Handle response properly
        if isinstance(result, list):
            return result[0]["generated_text"]
        else:
            return str(result)

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    print("Hugging Face Chatbot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        output = query(user_input)
        print("HuggingFace:", output)