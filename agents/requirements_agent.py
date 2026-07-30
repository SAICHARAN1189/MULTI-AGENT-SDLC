# ============================================================
# AGENT 1: REQUIREMENTS AGENT
# ============================================================
#
# Role: Senior Requirements Analyst
# Job:  Takes the user's software idea (plain English)
#       and converts it into a professional requirements document
#
# Input:  "Build me a todo app with login"
# Output: A structured document with functional requirements,
#         non-functional requirements, user stories, etc.
# ============================================================


from agents.groq_client import call_groq  # Import our AI calling function


# --- The Agent's Identity ---
# This tells the AI WHO it is and HOW to behave.
# It's like a job description for the AI.

SYSTEM_PROMPT = """You are a Senior Requirements Analyst with 15 years of experience in software engineering.

Your job is to analyze the user's software idea and produce a detailed Software Requirements Specification (SRS) document.

Your output MUST include these sections:

## 1. Project Overview
- Brief description of the software
- Purpose and scope

## 2. Functional Requirements
- List ALL features the software must have
- Number each requirement (FR-001, FR-002, etc.)

## 3. Non-Functional Requirements  
- Performance requirements (speed, response time)
- Security requirements
- Scalability requirements
- Usability requirements

## 4. User Stories
- Write at least 5 user stories in the format:
  "As a [user type], I want to [action], so that [benefit]"

## 5. Acceptance Criteria
- Define what "done" means for each major feature

## 6. Constraints & Assumptions
- Any limitations or assumptions made

Be thorough, professional, and specific. Do NOT be vague."""


# --- The Agent's Function ---

def run_requirements_agent(user_input):
    """
    Takes the user's software idea and generates a requirements document.
    
    Parameters:
        user_input (str): The user's software idea in plain English
                         Example: "Build me a task management app with teams"
    
    Returns:
        str: A detailed requirements document
    """
    
    # We call the AI with:
    #   1. SYSTEM_PROMPT = "You are a requirements analyst" (agent's role)
    #   2. user_input = "Build me a todo app" (what the user wants)
    # The AI returns a complete requirements document
    
    return call_groq(SYSTEM_PROMPT, user_input)
