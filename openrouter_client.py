import requests
import json

# 🔑 PASTE YOUR REAL KEY HERE
OPENROUTER_API_KEY = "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"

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
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "google/gemma-3-12b-it:free", 
                # "model": "openai/gpt-oss-120b:free", 
                
                
                #ghar jayinga ye mat use karna, gemma he use karo
                # "model": "mistralai/mistral-7b-instruct",
                "messages": [
                    {
                        "role": "user",
                        "content": combined_prompt
                    }
                ],
                "temperature": 0
            },
            timeout=60
        )

        data = response.json()

        print("\nFULL OPENROUTER RESPONSE:\n", data)

        if "choices" not in data:
            return json.dumps({"error": data})

        content = data["choices"][0]["message"]["content"]

        return content

    except Exception as e:
        return json.dumps({"error": str(e)})