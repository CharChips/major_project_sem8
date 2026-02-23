import requests
import json
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def generate_workflow(user_query, context):

    combined_prompt = f"""
You are a GIS workflow generator.

Rules:
- Use ONLY tools provided in context.
- Do NOT invent tool names.
- Output STRICT JSON.
- No explanation outside JSON.

Schema:
{{
  "workflow_name": "",
  "workflow_type": "",
  "steps": [
    {{
      "step_id": 1,
      "tool": "",
      "inputs": {{}},
      "parameters": {{}},
      "outputs": {{}}
    }}
  ]
}}

User Query:
{user_query}

Available Tools:
{context}

Generate workflow JSON.
"""

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "user", "content": combined_prompt}
                ],
                "temperature": 0
            },
            timeout=60
        )

        data = response.json()

        print("\nFULL GROQ RESPONSE:\n", data)

        # Error handling
        if "error" in data:
            return json.dumps({"error": data["error"]})

        if "choices" not in data:
            return json.dumps({"error": "Invalid response format"})

        content = data["choices"][0]["message"]["content"]

        return content

    except Exception as e:
        return json.dumps({"error": str(e)})