# Competitive Exam Question Concept Extractor

## Overview

This tool analyzes competitive exam questions from various subjects and extracts the underlying concepts they test.  
It uses a **rule-based approach** with a pre-built keyword-to-concept mapping to identify key concepts from the questions. This allows for effective analysis of question patterns, curriculum mapping, and study analytics.

---

## Features

-   Reads questions from CSV files for any supported subject (e.g., ancient_history, economics, math, physics)
-   Extracts concepts from questions using a keyword dictionary
-   Outputs associated concepts for each question both in the console and as a CSV file (`output_concepts.csv`)
-   Easily extensible to integrate advanced NLP techniques in the future

---

## Installation

1. Clone this repository
2. Create and activate a Python virtual environment (recommended)
3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the main script with the desired subject:

```bash
python main.py --subject=ancient_history
```

Replace `ancient_history` with `economics`, `math`, or `physics` as needed.
Output:

-   Concepts will print in the console per question
-   `output_concepts.csv` file will be generated with columns:
    `Question Number`, `Question`, `Concepts`.

## Example LLM Prompt for Concept Extraction

This is the prompt format used for manual testing and simulating LLM concept extraction outputs

```bash
Given the question: {question}, identify the underlying concept(s) it is based on.
```

### Sample

Input Question:

```bash
Which one of the following is not a Harappan site?
```

Simulated Output (concepts):

```
Harappan Civilization
```

## Example Output Snippet

| Question Number | Question                                                           | Concepts                              |
| --------------- | ------------------------------------------------------------------ | ------------------------------------- |
| 1               | Which of the following was a feature of the Harappan civilization? | Harappan Civilization, Urban Planning |
| 2               | What is the significance of inflation in the economy?              | Inflation, Monetary Policy            |
| 3               | Explain the role of Ashoka in the Mauryan Empire.                  | Ashokan Edicts, Mauryan Empire        |

## How it works?

1. **Rule-Based Extraction:**
   Uses a curated keyword-to-concept dictionary to find matches in lowercase question text.
2. **Keyword Mapping:**
   Each keyword found in the question is mapped to its corresponding concept(s) using the pre-defined dictionary.
3. **Output Generation:**
   The results are compiled and saved to a CSV file for further analysis.

## Extending and Improving

### 1. Improve Keyword-to-Concept Mapping

-   Implement the NER + TF-IDF pipeline by:

    -   Using word embeddings (e.g., spaCy vectors, GloVe) for semantic grouping.
    -   Training or fine-tuning a domain-specific NER model

### 2. Integrate with LLM Agent

-   Extend `llm_api.py` to use an agent framework (e.g., LangChain, CrewAI) for:

    -   Multi-step reasoning (e.g., concept → explanation → sample questions)
    -   Conversational exploration of topics

### 3. Evaluate Accuracy

-   Create a test set with manually labeled question-to-concept mapping
-   Add evaluation scripts to calculate precision/recall for keyword extraction.
-   Include manual annotations for supervised evaluation and tuning.
