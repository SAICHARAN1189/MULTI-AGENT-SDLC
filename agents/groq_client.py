# ============================================================
# GROQ CLIENT — The Bridge Between Our App and the AI Model
# ============================================================
#
# This file does ONE thing:
#   Takes a "role" (like "you are a requirements analyst") 
#   and a "message" (like "build me a todo app")
#   → Sends it to the GPT-OSS 120B AI model via Groq
#   → Returns the AI's response as text
#
# Every agent in our system uses this file to talk to the AI.
# ============================================================


# --- STEP 1: Import the tools we need ---

import os                   # os = lets us read environment variables (like our API key)
from groq import Groq       # Groq = the SDK (Software Development Kit) to talk to Groq's AI
from dotenv import load_dotenv  # load_dotenv = reads the .env file and loads our API key


# --- STEP 2: Load the API key from .env file ---

# This reads the .env file and makes GROQ_API_KEY available
# It's like opening a locked drawer and taking out the key
load_dotenv()


# --- STEP 3: Create the Groq client ---

# This creates a "connection" to Groq's servers
# os.environ.get("GROQ_API_KEY") = gets the API key we stored in .env
# Think of it like logging into your Groq account
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)


# --- STEP 4: The main function that calls the AI ---

def call_groq(system_prompt, user_message):
    """
    Sends a message to the AI and returns its response.
    
    Parameters:
        system_prompt (str): The agent's role/instructions
                            Example: "You are a senior requirements analyst..."
        user_message (str):  What the user wants the agent to process
                            Example: "Build me a task management app"
    
    Returns:
        str: The AI's response as text
    """
    
    try:
        # --- Send the message to GPT-OSS 120B ---
        # 
        # "messages" is a list with two items:
        #   1. "system" = tells the AI WHO it is (its role/personality)
        #   2. "user"   = tells the AI WHAT to do (the actual task)
        #
        # Think of it like:
        #   system = "You are a doctor"
        #   user   = "My head hurts, what should I do?"
        
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",       # Which AI model to use
            messages=[
                {
                    "role": "system",            # Role 1: System (agent's identity)
                    "content": system_prompt      # The agent's instructions
                },
                {
                    "role": "user",              # Role 2: User (the task)
                    "content": user_message       # What to process
                }
            ],
            temperature=0.7,                     # Creativity level (0=strict, 1=creative)
            max_completion_tokens=2048,           # Max length of response
        )
        
        # --- Extract and return the AI's response ---
        # The response is a complex object, but the actual text is here:
        # response.choices[0].message.content
        #
        # Think of it like opening a package:
        #   response = the delivery box
        #   .choices[0] = the first item inside
        #   .message.content = the actual letter/text
        
        return response.choices[0].message.content
    
    except Exception as error:
        # If something goes wrong (no internet, invalid key, etc.)
        # We return an error message instead of crashing
        print(f"Error calling Groq API: {error}")
        return f"Error: Could not get AI response. Details: {str(error)}"
