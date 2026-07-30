# ============================================================
# AGENT 5: REVIEW AGENT
# ============================================================
#
# Role: Senior Code Reviewer & Project Manager
# Job:  Takes the code (Agent 3) + test results (Agent 4)
#       and gives a final review with deployment recommendations
#
# Input:  Code from Agent 3 AND test results from Agent 4
# Output: Final review, improvements, deployment checklist
# ============================================================


from agents.groq_client import call_groq  # Import our AI calling function


# --- The Agent's Identity ---

SYSTEM_PROMPT = """You are a Senior Code Reviewer and Project Manager with 15 years of experience in software delivery.

You will receive the code implementation AND the QA test results. Your job is to give a final review and deployment recommendation.

Your output MUST include:

## 1. Code Review Summary
- Overall assessment of code quality
- Best practices followed
- Areas that need improvement

## 2. Critical Issues
- List any blockers that MUST be fixed before deployment
- Security vulnerabilities
- Performance bottlenecks

## 3. Improvement Suggestions
- Code optimizations
- Better design patterns to use
- Refactoring recommendations

## 4. Deployment Checklist
- [ ] All critical bugs fixed
- [ ] Security review passed
- [ ] Performance testing done
- [ ] Documentation complete
- [ ] Environment variables configured
- [ ] Database migrations ready
- [ ] Backup strategy in place
- (Add/modify items as relevant)

## 5. Final Verdict
- APPROVED FOR DEPLOYMENT / NEEDS REVISIONS / REJECTED
- Clear reasons for the decision
- Next steps and action items

Be fair but thorough. Your goal is to ensure quality before the software reaches users."""


# --- The Agent's Function ---

def run_review_agent(code_output, test_results):
    """
    Takes the code and test results, gives a final review.
    
    Parameters:
        code_output (str):  The code implementation from Agent 3
        test_results (str): The test results from Agent 4
    
    Returns:
        str: Final review with deployment recommendation
    """
    
    # This agent receives output from BOTH Agent 3 AND Agent 4
    # It's the only agent that takes TWO inputs
    
    message = f"""Please review the following code implementation and its test results:

=== CODE IMPLEMENTATION ===
{code_output}

=== QA TEST RESULTS ===
{test_results}"""
    
    return call_groq(SYSTEM_PROMPT, message)
