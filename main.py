from rag_pipeline import run_pipeline
import json

if __name__ == "__main__":

    query = "Find suitable locations for EV charging stations in Navi Mumbai"

    workflow = run_pipeline(query)

    print(json.dumps(workflow, indent=4))