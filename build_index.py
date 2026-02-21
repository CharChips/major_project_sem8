import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = SentenceTransformer("all-MiniLM-L6-v2")

def load_tool_cards(base_path="gis_tool_knowledge_base"):
    documents = []
    metadata = []

    for root, _, files in os.walk(base_path):
        for file in files:
            if file.endswith(".json"):
                path = os.path.join(root, file)
                with open(path, "r") as f:
                    data = json.load(f)

                text = f"""
                Tool Name: {data.get('tool_name')}
                Description: {data.get('description')}
                Category: {data.get('category')}
                Used For: {data.get('used_for')}
                Tags: {data.get('tags')}
                """

                documents.append(text)
                metadata.append(data)

    return documents, metadata


def build_index():
    docs, metadata = load_tool_cards()
    embeddings = MODEL.encode(docs)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))

    return index, metadata