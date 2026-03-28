from dotenv import load_dotenv
import os
import cohere

# Load env variables
load_dotenv()

# Initialize client
co = cohere.Client(os.getenv("COHERE_API_KEY"))

def chat(prompt):
    try:
        response = co.generate(
            model='command',
            prompt=prompt,
            max_tokens=100
        )
        return response.generations[0].text.strip()
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    print("Cohere Chatbot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        result = chat(user_input)
        print("Cohere:", result)