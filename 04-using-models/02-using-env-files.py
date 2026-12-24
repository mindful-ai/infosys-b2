'''
---------------------------------------

!pip install python-dotenv

---------------------------------------
'''

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load variables from .env into the environment
load_dotenv()

# Retrieve the API key
API_KEY = os.getenv("GROQ_API_KEY")

# Retrieve the BASE URL
BASE_URL = os.getenv("GROQ_BASE_URL")

# Retrieve the MODEL name
MODEL_NAME = os.getenv("GROQ_MODEL")


# Initialize the OpenAI client pointing to Groq
llm = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)
# ------------------------------------------------------------------------
# Taking user input for the prompt
topic = input("Enter your physics topic: ")
message = f"Explain in 10 bullet points: {topic}"
# ------------------------------------------------------------------------

# Make the request
response = llm.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {"role": "system", "content": "You are a Physics professor. Answer only physics related questions."},
        {"role": "user", "content": message}
    ],
    max_tokens=500,
    temperature=0.7
)

print(response.choices[0].message.content)