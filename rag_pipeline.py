import json
from build_index import build_index
from openrouter_client import generate_workflow
from sentence_transformers import SentenceTransformer
import numpy as np
import re

MODEL = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_tools(query, index, metadata, k=5):
    query_embedding = MODEL.encode([query])
    distances, indices = index.search(np.array(query_embedding), k)

    retrieved = []
    for idx in indices[0]:
        retrieved.append(metadata[idx])

    return retrieved


def build_context(retrieved_tools):
    context = ""

    for tool in retrieved_tools:
        context += f"""
        Tool Name: {tool.get('tool_name')}
        Description: {tool.get('description')}
        Input Type: {tool.get('input_type')}
        Output Type: {tool.get('output_type')}
        Parameters: {tool.get('parameters')}
        """

    return context


def validate_json(output):
    try:
        # Remove markdown code fences if present
        cleaned = re.sub(r"```json", "", output)
        cleaned = re.sub(r"```", "", cleaned)
        cleaned = cleaned.strip()

        parsed = json.loads(cleaned)

        if "steps" not in parsed:
            raise ValueError("Missing steps")

        return parsed

    except Exception as e:
        return {"error": f"Invalid JSON: {str(e)}"}


def run_pipeline(user_query):

    index, metadata = build_index()

    # Expand EV query slightly for better retrieval
    if "ev" in user_query.lower():
        user_query += " multi criteria site suitability slope buffer overlay"

    retrieved = retrieve_tools(user_query, index, metadata)

    context = build_context(retrieved)

    llm_output = generate_workflow(user_query, context)

    workflow = validate_json(llm_output)

    return workflow