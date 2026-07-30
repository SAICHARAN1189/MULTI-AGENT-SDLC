# ============================================================
# APP.PY — The Flask Web Server (Entry Point)
# ============================================================
#
# This is the MAIN file that starts everything.
# Run this file to start the web server:
#   python app.py
#
# It does 3 things:
#   1. Serves the website (frontend) to the browser
#   2. Listens for requests from the browser
#   3. Runs the agent pipeline and sends results back
# ============================================================


# --- STEP 1: Import the tools we need ---

from flask import Flask, request, jsonify, render_template
# Flask         = The web framework (creates our server)
# request       = Lets us read data sent FROM the browser
# jsonify       = Converts Python dictionaries to JSON (the format browsers understand)
# render_template = Sends HTML files to the browser

from agents.pipeline import run_pipeline
# run_pipeline  = Our agent orchestrator (runs all 5 agents)


# --- STEP 2: Create the Flask app ---

# This creates our web server
# __name__ tells Flask where to find our files (templates, static, etc.)
app = Flask(__name__)


# --- STEP 3: Define the ROUTES (endpoints) ---

# WHAT IS A ROUTE?
# A route is like a "page" on your website.
# When someone visits a URL, Flask checks which route matches
# and runs the corresponding function.


# Route 1: The Home Page
# When someone visits http://localhost:5000/ → show the website
@app.route("/")
def home():
    """Serves the main HTML page to the browser"""
    return render_template("index.html")


# Route 2: Run the Full Pipeline
# When the browser sends a POST request to /api/run-pipeline
# → run all 5 agents and return the results
@app.route("/api/run-pipeline", methods=["POST"])
def api_run_pipeline():
    """
    Receives the user's software idea from the browser,
    runs all 5 agents, and returns the results.
    
    Expected input (JSON):
        { "idea": "Build me a todo app with login" }
    
    Returns (JSON):
        { 
            "success": true,
            "results": {
                "requirements": "...",
                "design": "...",
                "code": "...",
                "testing": "...",
                "review": "..."
            }
        }
    """
    
    # --- Get the data sent from the browser ---
    # request.get_json() reads the JSON data from the browser's request
    data = request.get_json()
    
    # --- Check if the user actually sent an idea ---
    if not data or not data.get("idea"):
        # If no idea was sent, return an error
        # 400 = "Bad Request" (you sent something wrong)
        return jsonify({
            "success": False,
            "error": "Please provide a software idea"
        }), 400
    
    # --- Extract the user's idea ---
    user_idea = data["idea"]
    print(f"\n{'='*50}")
    print(f"[NEW REQUEST] {user_idea}")
    print(f"{'='*50}\n")
    
    # --- Run the pipeline (all 5 agents) ---
    try:
        results = run_pipeline(user_idea)
        
        # Return successful results
        return jsonify({
            "success": True,
            "results": results
        })
    
    except Exception as error:
        # If something goes wrong, return an error message
        # 500 = "Internal Server Error" (something broke on our side)
        print(f"[ERROR] {error}")
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


# Route 3: Run a Single Agent (for step-by-step mode)
@app.route("/api/run-agent/<agent_name>", methods=["POST"])
def api_run_single_agent(agent_name):
    """
    Runs a single agent instead of the full pipeline.
    Useful for the step-by-step UI mode.
    
    URL parameter:
        agent_name: "requirements", "design", "code", "test", or "review"
    
    Expected input (JSON):
        { "input": "the text to process" }
    """
    
    from agents.requirements_agent import run_requirements_agent
    from agents.design_agent import run_design_agent
    from agents.code_agent import run_code_agent
    from agents.test_agent import run_test_agent
    from agents.review_agent import run_review_agent
    
    data = request.get_json()
    user_input = data.get("input", "")
    
    # A dictionary mapping agent names to their functions
    # This avoids writing 5 separate if-else blocks
    agents = {
        "requirements": lambda: run_requirements_agent(user_input),
        "design": lambda: run_design_agent(user_input),
        "code": lambda: run_code_agent(user_input),
        "test": lambda: run_test_agent(user_input),
        "review": lambda: run_review_agent(user_input, data.get("test_results", "")),
    }
    
    # Check if the requested agent exists
    if agent_name not in agents:
        return jsonify({
            "success": False,
            "error": f"Unknown agent: {agent_name}"
        }), 400
    
    try:
        result = agents[agent_name]()
        return jsonify({
            "success": True,
            "result": result
        })
    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


# --- STEP 4: Start the server ---

# This runs ONLY when you execute: python app.py
# It does NOT run when this file is imported by another file

if __name__ == "__main__":
    print("\n[STARTED] Multi-Agent SDLC Server is running!")
    print("[URL] Open your browser and go to: http://localhost:5000")
    print("[STOP] Press Ctrl+C to stop the server\n")
    
    # debug=True means:
    #   1. Server automatically restarts when you change code
    #   2. Shows detailed error messages in the browser
    # port=5000 means the server runs on http://localhost:5000
    app.run(debug=True, port=5000)
