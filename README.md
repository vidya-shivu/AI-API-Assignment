# AI API Integration Assignment

## Implemented API
- Google Gemini

## Features
- Takes user input
- Sends to Gemini API
- Displays response
- Error handling included

## Setup

1. Install dependencies:# AI API Integration Assignment

## Implemented APIs
- Google Gemini
- Hugging Face
- Cohere
- Groq

## Features
- Accepts user input from terminal
- Sends prompt to multiple AI APIs
- Displays generated responses
- Includes error handling
- Uses environment variables for API security

## Setup Instructions

1. Install dependencies:
pip install -r requirements.txt

2. Create a .env file and add API keys:

GEMINI_API_KEY=your_key  
HUGGINGFACE_API_KEY=your_key  
COHERE_API_KEY=your_key  
GROQ_API_KEY=your_key  

3. Run any file:
python gemini_example.py  
python huggingface_example.py  
python cohere_example.py  
python groq_example.py  

## Limitations

- Free trial API keys have limited capabilities and rate limits.
- Some responses may be slower or less accurate due to usage restrictions.
- Hugging Face free models (like GPT-2) are not optimized for conversational tasks.
- Ollama requires local setup and is not implemented in this project.
- OpenAI API is skipped as per assignment choice.

## Notes

- API keys are securely stored using environment variables (.env file).
- The project demonstrates integration of multiple AI APIs in Python.
pip install -r requirements.txt

2. Create .env file:
GEMINI_API_KEY=your_api_key

3. Run:
python gemini_example.py