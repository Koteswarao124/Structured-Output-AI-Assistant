
import json
import csv

from main import assistant
from validator import validate_response


# Load datasets
with open("test_data.json", encoding="utf-8") as file:
    main_data = json.load(file)

with open("held_out_tests.json", encoding="utf-8") as file:
    held_out_data = json.load(file)


results = []


def evaluate_messages(dataset, dataset_name, key):

    correct = 0
    total = len(dataset)

    for item in dataset:

        question = item["question"]
        expected = item["expected_category"]

        try:
            _, response = assistant(question)
            actual = response["category"]

            status = "PASS" if actual == expected else "FAIL"

            if status == "PASS":
                correct += 1

        except (ValueError, TypeError):
            actual = "ERROR"
            status = "FAIL"

        results.append({
            "Test_ID": item["id"],
            "Dataset": dataset_name,
            "Question": question,
            "Expected": expected,
            "Actual": actual,
            "Status": status
        })

    return correct, total


# Evaluate main dataset
main_correct, main_total = evaluate_messages(
    main_data["test_messages"],
    "Main Dataset",
    "test_messages"
)

# Evaluate held-out dataset
held_correct, held_total = evaluate_messages(
    held_out_data["held_out_messages"],
    "Held-out Dataset",
    "held_out_messages"
)


# Evaluate invalid responses
invalid_correct = 0

for item in main_data["invalid_responses"]:

    try:
        validate_response(item["response"])
        actual = "Accepted incorrectly"
        status = "FAIL"

    except ValueError:
        actual = "Rejected"
        status = "PASS"
        invalid_correct += 1

    results.append({
        "Test_ID": item["id"],
        "Dataset": "Invalid Responses",
        "Question": item["description"],
        "Expected": "Rejected",
        "Actual": actual,
        "Status": status
    })


# Save detailed evaluation results
with open("evaluation.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "Test_ID",
        "Dataset",
        "Question",
        "Expected",
        "Actual",
        "Status"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)


# Print evaluation summary
print("\n===== EVALUATION REPORT =====")

print(
    f"Main Dataset: {main_correct}/{main_total}"
)

print(
    f"Held-out Dataset: {held_correct}/{held_total}"
)

print(
    f"Invalid Responses Rejected: "
    f"{invalid_correct}/{len(main_data['invalid_responses'])}"
)

total_questions = main_total + held_total
total_correct = main_correct + held_correct

accuracy = (total_correct / total_questions) * 100

print(f"\nClassification Accuracy: {accuracy:.2f}%")

print("\nEvaluation file saved as evaluation.csv")
