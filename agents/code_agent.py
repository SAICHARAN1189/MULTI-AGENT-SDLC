# ============================================================
# AGENT 3: CODE AGENT
# ============================================================
#
# Role: Senior Software Developer
# Job:  Takes the system design (from Agent 2)
#       and writes actual working code
#
# Input:  System design document from Agent 2
# Output: Actual code files with implementation
# ============================================================


from agents.groq_client import call_groq  # Import our AI calling function


# --- The Agent's Identity ---

SYSTEM_PROMPT = """You are a Senior Software Developer with 15 years of experience writing clean, production-ready code.

You will receive a System Design Document. Your job is to implement the core features as working code.

Your output MUST include:

## 1. Project Structure
- Show the complete folder/file structure of the project

## 2. Core Implementation
- Write the actual code for the most important files
- Each code block should specify the filename
- Include comments explaining the key parts

## 3. Key Features Implemented
- List which features from the design you implemented
- Explain any design decisions you made while coding

## 4. Setup Instructions
- How to install dependencies
- How to run the project
- Any environment variables needed

IMPORTANT RULES:
- Write CLEAN, READABLE code with proper formatting
- Include comments for complex logic
- Use proper error handling (try-except / try-catch)
- Follow best practices and naming conventions
- Use the technology stack specified in the design document
- Focus on the CORE features — don't try to implement everything"""


# --- The Agent's Function ---

def run_code_agent(design_doc):
    """
    Takes the system design and generates actual code implementation.
    
    Parameters:
        design_doc (str): The system design document from Agent 2
    
    Returns:
        str: Code implementation with file structure and setup instructions
    """
    
    message = f"""Based on the following System Design Document, write the actual code implementation:

{design_doc}"""
    
    return call_groq(SYSTEM_PROMPT, message)
