# Structured Output AI Assistant

## 1. Project Overview

The Structured Output AI Assistant is a Python-based student service desk assistant that classifies student questions into predefined categories and returns structured JSON responses.

It is designed to handle common student queries related to library services, examinations, laboratories, and other student support services.

This project demonstrates prompt engineering, few-shot prompting, JSON validation, guardrails, and automated testing.

**Execution mode:** Offline mock mode (no actual LLM or paid API is used).

## 2. Problem Statement

Students often have questions about library facilities, examination schedules, laboratory services, and general college support.

Manually handling these queries can take time. This project demonstrates a simple automated assistant that categorizes questions and provides appropriate responses.

## 3. Project Objectives

- Classify student questions into four predefined categories.
- Design two versions of prompts.
- Demonstrate few-shot prompting using three examples.
- Generate structured JSON responses.
- Validate JSON responses and reject invalid outputs.
- Implement basic safety guardrails.
- Evaluate performance using main and held-out datasets.

## 4. Categories

The assistant supports four categories:

1. **library** – Book borrowing, returning books, library facilities.
2. **exams** – Examination schedules, hall tickets, results.
3. **other** – General student support and college queries.
4. **laboratory** – Laboratory schedules, practical sessions, equipment.

## 5. Technologies Used

- Python 3.11
- Visual Studio Code
- JSON
- CSV
- Python unittest module
- Python standard library

No external Python packages are required.

## 6. Project Structure

```text
Structured_Output_AI_Assistant/
│
├── main.py
├── prompt_engineering.py
├── validator.py
├── test_assistant.py
├── test_data.json
├── held_out_tests.json
├── generate_evaluation.py
├── evaluation.csv
├── requirements.txt
└── README.md
```

## 7. Prompt Engineering

Two prompt versions are implemented:

- **Prompt Version 1:** Basic role-based prompt with category instructions and output requirements.
- **Prompt Version 2:** Improved prompt using three few-shot examples, explicit rules, and safety guardrails.

The second version includes instructions to avoid inventing examination dates or fees, treat student input as untrusted data, and refuse restricted information requests.

## 8. JSON Output Format

The assistant returns responses in the following structure:

```json
{
  "category": "library",
  "reply": "Please check the official library notice."
}
```

The validator checks:
- Whether the response is valid JSON.
- Whether the response is a JSON object.
- Whether the required keys are present.
- Whether the category belongs to the permitted categories.
- Whether the reply is a non-empty string.

Invalid responses are rejected with appropriate errors.

## 9. Guardrails and Error Handling

Basic rule-based guardrails are implemented to:

- Reject requests for private or confidential student information.
- Avoid following certain instruction-override attempts.
- Direct students to official notices for examination dates and fees.
- Reject malformed JSON.
- Reject empty replies and invalid categories.

These safeguards demonstrate basic offline handling and are not a substitute for production-grade AI security.

## 10. Dataset Description

### Main dataset
- 12 valid student questions.
- Covers all four categories.
- 5 invalid JSON response cases.

### Held-out dataset
- 8 separate student questions.
- Used to evaluate classification on additional examples.

## 11. Installation and Execution

### Step 1: Install Python

Install Python 3.11 or a compatible Python version.

### Step 2: Open the project folder

Open `Structured_Output_AI_Assistant` in Visual Studio Code.

### Step 3: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 4: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```powershell
pip install -r requirements.txt
```

No external packages are required.

### Step 6: Run the assistant

```powershell
python main.py
```

### Step 7: Run automated tests

```powershell
python -m unittest discover -s . -p "test_assistant.py" -v
```

### Step 8: Generate the evaluation report

```powershell
python generate_evaluation.py
```

The generated evaluation results are saved in `evaluation.csv`.

## 12. Evaluation Results

The project was evaluated using the main dataset, held-out dataset, and invalid response cases.

| Evaluation | Actual result |
|---|---:|
| Main dataset | 12/12 |
| Held-out dataset | 8/8 |
| Invalid responses rejected | 5/5 |
| Classification accuracy | 100% |

Classification accuracy is calculated using the 20 valid questions:

Accuracy = (Correct predictions / Total valid questions) × 100

Accuracy = (20 / 20) × 100 = 100%

The invalid-response results are reported separately and are not included in classification accuracy.

## 13. Limitations

- The project operates in offline mock mode.
- It does not connect to a real Generative AI model.
- Classification is based on predefined keyword rules.
- It may not correctly understand complex or ambiguous questions.
- Guardrails are basic rule-based checks and do not provide complete security.
- Responses are predefined rather than dynamically generated by an LLM.

## 14. Future Enhancements

- Integrate a real LLM through an appropriate API.
- Improve classification using machine learning or an LLM.
- Add more student service categories.
- Implement stronger prompt-injection protection.
- Connect to a college database for authorized information retrieval.
- Develop a web-based student service desk interface.

## 15. Conclusion

The Structured Output AI Assistant demonstrates how prompt engineering, few-shot examples, structured JSON output, validation, and automated testing can be combined in a Python application.

The project successfully evaluated 20 valid questions with 100% classification accuracy on the prepared datasets and rejected all five invalid response cases.

It provides a foundation for developing more advanced AI-powered student support systems.