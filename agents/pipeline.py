# ============================================================
# PIPELINE — The Orchestrator (Brain of the System)
# ============================================================
#
# This is the MOST IMPORTANT file. It connects all 5 agents
# in sequence, like a relay race:
#
#   User Input → Agent 1 → Agent 2 → Agent 3 → Agent 4 → Agent 5 → Results
#
# Each agent's output becomes the next agent's input.
# ============================================================


# --- Import all 5 agents ---

from agents.requirements_agent import run_requirements_agent
from agents.design_agent import run_design_agent
from agents.code_agent import run_code_agent
from agents.test_agent import run_test_agent
from agents.review_agent import run_review_agent


def run_pipeline(user_input):
    """
    Runs all 5 agents in sequence. Each agent builds on the previous one's work.
    
    Parameters:
        user_input (str): The user's software idea in plain English
                         Example: "Build me a chat application with rooms"
    
    Returns:
        dict: A dictionary containing all 5 agents' results
              {
                  "requirements": "...",
                  "design": "...",
                  "code": "...",
                  "testing": "...",
                  "review": "..."
              }
    """
    
    # A dictionary to store all results
    # Think of it like a folder with 5 sections
    results = {}
    
    
    # --- AGENT 1: Requirements Analyst ---
    # Input: User's idea (plain English)
    # Output: Requirements document
    print("[AGENT 1] Requirements Analyst is working...")
    results["requirements"] = run_requirements_agent(user_input)
    print("[DONE] Agent 1 complete!\n")
    
    
    # --- AGENT 2: System Designer ---
    # Input: Requirements from Agent 1
    # Output: System design document
    print("[AGENT 2] System Architect is working...")
    results["design"] = run_design_agent(results["requirements"])
    print("[DONE] Agent 2 complete!\n")
    
    
    # --- AGENT 3: Developer ---
    # Input: Design from Agent 2
    # Output: Actual code
    print("[AGENT 3] Developer is working...")
    results["code"] = run_code_agent(results["design"])
    print("[DONE] Agent 3 complete!\n")
    
    
    # --- AGENT 4: Tester ---
    # Input: Code from Agent 3
    # Output: Test cases and bug reports
    print("[AGENT 4] QA Engineer is working...")
    results["testing"] = run_test_agent(results["code"])
    print("[DONE] Agent 4 complete!\n")
    
    
    # --- AGENT 5: Reviewer ---
    # Input: Code from Agent 3 AND Test results from Agent 4
    # Output: Final review and deployment recommendation
    print("[AGENT 5] Code Reviewer is working...")
    results["review"] = run_review_agent(results["code"], results["testing"])
    print("[DONE] Agent 5 complete!\n")
    
    
    print("[COMPLETE] Pipeline finished! All 5 agents have completed.")
    
    # Return all results as a dictionary
    return results
