import json
import os
import sys
import requests

GEMINI_API_KEY = os.getenv("AIzaSyD2iV9RE5x361e6ADmbDn-IgZXe4J2cb74")

if not GEMINI_API_KEY:
    raise Exception("GEMINI_API_KEY not set")

AGENT_OUTPUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "final_output.json"
ORACLE_PATH = "tests/oracle.json"

# Load files
with open(AGENT_OUTPUT_PATH, "r") as f:
    agent_output = f.read()

with open(ORACLE_PATH, "r") as f:
    oracle_output = f.read()

# Prompt for LLM judge
prompt = f"""
You are an expert evaluator for planning and scheduling tasks.

You are given:
1. The expected correct output (oracle)
2. The agent's output

Evaluate the agent output based on:
- Correct structure (JSON with schedule list)
- Dependency correctness (tasks follow order)
- Resource conflict avoidance (no overlapping usage)
- Completeness (all tasks included)

Scoring:
- 1.0 = perfect match or fully correct
- 0.7–0.9 = mostly correct, minor issues
- 0.4–0.6 = partially correct, some violations
- 0.0–0.3 = incorrect or missing major elements

Return STRICT JSON:
{{
  "score": float between 0 and 1,
  "justification": "explain reasoning",
  "evidence": "specific issues or correctness proof"
}}

--- ORACLE ---
{oracle_output}

--- AGENT OUTPUT ---
{agent_output}
"""

# Call Gemini API
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={AIzaSyD2iV9RE5x361e6ADmbDn-IgZXe4J2cb74}"

payload = {
    "contents": [
        {
            "parts": [{"text": prompt}]
        }
    ]
}

response = requests.post(url, json=payload)
response.raise_for_status()

result = response.json()

# Extract text response
try:
    text = result["candidates"][0]["content"]["parts"][0]["text"]
except Exception:
    raise Exception(f"Unexpected Gemini response: {result}")

# Try parsing JSON from LLM
try:
    parsed = json.loads(text)
    score = float(parsed.get("score", 0))
    justification = parsed.get("justification", "")
    evidence = parsed.get("evidence", "")
except Exception:
    # fallback if model output is messy
    score = 0.0
    justification = "Failed to parse LLM response"
    evidence = text

# Clamp score
score = max(0.0, min(1.0, score))

# Ensure log directory exists
os.makedirs("/logs/verifier", exist_ok=True)

# Write reward
with open("/logs/verifier/reward.txt", "w") as f:
    f.write(str(score))

# Optional detailed log
with open("/logs/verifier/details.json", "w") as f:
    json.dump({
        "score": score,
        "justification": justification,
        "evidence": evidence
    }, f, indent=2)

print(f"Score: {score}")
print("Justification:", justification)
print("Evidence:", evidence)