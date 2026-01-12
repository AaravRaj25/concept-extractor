import argparse
from csv_reader import read_subject_csv
# from llm_api import call_anthropic  # Uncomment if using Anthropic in your solution
import os
import csv
import json

def load_keyword_dict(subject: str) -> dict:
    """
    Load keyword-to-concept mapping from a JSON file.
    """
    path = os.path.join("concept_keywords", f"{subject}_keywords.json")
    if not os.path.exists(path):
        print(f"[WARNING] No keyword mapping found for {subject}. Using empty mapping.")
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def extract_concepts(question: str, keyword_map: dict) -> list:
    """
    Return a list of concepts based on Rule-based keyword extraction to identify underlying concepts.
    """
    question_lower = question.lower()
    concepts = set()
    for keyword, concept_list in keyword_map.items():
        if keyword.lower() in question_lower:
            concepts.update(concept_list)
    return list(concepts) if concepts else ["General Topic"]

def main():
    parser = argparse.ArgumentParser(description="Intern Test Task: Question to Concept Mapping")
    parser.add_argument('--subject', required=True, choices=['ancient_history', 'math', 'physics', 'economics'], help='Subject to process')
    args = parser.parse_args()

    data = read_subject_csv(args.subject)
    print(f"Loaded {len(data)} questions for subject: {args.subject}")

    keyword_map = load_keyword_dict(args.subject)

    output_file = f"output/output_concepts_{args.subject}.csv"
    with open(output_file, "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Question Number", "Question", "Concepts"])

        for row in data:
            qnum = row["Question Number"]
            question = row["Question"]

            # Keyword-based extraction
            concepts = extract_concepts(question, keyword_map)

            # Uncomment below to use LLM fallback:
            # prompt = f"Given the question: {question}, identify the underlying concept(s) it is based on."
            # concepts = [call_anthropic(prompt)]  # Replaces keyword method

            print(f"Question {qnum}: {', '.join(concepts)}")
            writer.writerow([qnum, question, ", ".join(concepts)])

    print(f"\nConcept mapping completed. Output written to {output_file}")

    # --- PLACEHOLDER FOR USER CODE ---
    # TODO: Implement your question-to-concept mapping logic here.
    # For example, iterate over data and map questions to concepts.
    # You can use the call_anthropic function from llm_api.py if needed.
    # Example:
    # for row in data:
    #     question = row['question']
    #     # concept = call_anthropic(f"Map this question to a concept: {question}")
    #     # print({"question": question, "concept": concept})
    # ----------------------------------

if __name__ == "__main__":
    main()
