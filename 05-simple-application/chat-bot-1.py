# Imports
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = os.getenv("GROQ_BASE_URL")
MODEL_NAME = os.getenv("GROQ_MODEL")

# Initialize the OpenAI client pointing to Groq
llm = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

# Chat function
def chat():

    # Welcome message
    print("Welcome to the Chatbot! Type 'exit', 'quit', or 'end' to end the conversation.")
    print("Ask anything, and I'll do my best to answer!")
    print("------------------------------------------------------------")

    # Conversation history (list)
    conversation_history = [{ "role": "system", "content": "You are a helpful AI assistant" }]

    # Inifinite loop
    while True:
    
        # User input
        user_input = input("You: ")

        # Check for the exit condition (exit, quit, end)
        if user_input.lower() in ["exit", "quit", "end"]:
            print("Chatbot: Goodbye!")
            break

        # Add user input to conversation history
        conversation_history.append({ "role": "user", "content": user_input })

        # Build a prompt using conversation history
        try:

            # Get the Groq response
            response = llm.chat.completions.create(
                model=MODEL_NAME,
                messages=conversation_history,
                max_tokens=1000,
                temperature=0.7
            )

            # extract the output text
            ai_message = response.choices[0].message.content

            # print the output text
            print(f"Chatbot: {ai_message}")

            # add the ai message into the conversation history as an object with a role
            conversation_history.append({ "role": "assistant", "content": ai_message })

        except Exception as e:

            # Add an exception message
            print(f"Chatbot: Sorry, I encountered an error: {str(e)}")

# run the chatbot
if __name__ == "__main__":
    chat()