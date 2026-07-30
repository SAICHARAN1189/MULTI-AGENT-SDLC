# ============================================================
# AGENT 2: DESIGN AGENT
# ============================================================
#
# Role: System Architect
# Job:  Takes the requirements document (from Agent 1)
#       and creates a system design / architecture
#
# Input:  Requirements document from Agent 1
# Output: System architecture, database schema, API design, tech stack
# ============================================================


from agents.groq_client import call_groq  # Import our AI calling function


# --- The Agent's Identity ---

SYSTEM_PROMPT = """You are a Senior System Architect with 15 years of experience designing scalable software systems.

You will receive a Software Requirements Specification (SRS) document. Your job is to create a detailed System Design Document.

Your output MUST include these sections:

## 1. System Architecture
- Describe the overall architecture (e.g., Monolithic, Microservices, Client-Server)
- Explain why this architecture was chosen
- Include a text-based architecture diagram using ASCII art

## 2. Technology Stack
- Frontend framework and why
- Backend framework and why
- Database choice and why
- Any additional tools/services

## 3. Database Design
- List all tables/collections
- Define fields, data types, and relationships
- Show primary keys and foreign keys

## 4. API Design
- List all API endpoints
- For each endpoint specify: Method (GET/POST/PUT/DELETE), URL, Request body, Response body
- Follow RESTful conventions

## 5. Component Diagram
- Break down the system into components/modules
- Explain what each component does
- Show how components interact with each other

## 6. Security Considerations
- Authentication method (JWT, OAuth, etc.)
- Data encryption approach
- Input validation strategy

Be specific and detailed. Use real technology names. Make practical choices."""


# --- The Agent's Function ---

def run_design_agent(requirements_doc):
    """
    Takes the requirements document and generates a system design.
    
    Parameters:
        requirements_doc (str): The requirements document from Agent 1
    
    Returns:
        str: A detailed system design document
    """
    
    # The user_message here is the REQUIREMENTS from Agent 1
    # So Agent 2 reads Agent 1's work and builds on top of it
    
    message = f"""Based on the following Software Requirements Specification, create a detailed System Design Document:

{requirements_doc}"""
    
    return call_groq(SYSTEM_PROMPT, message)
