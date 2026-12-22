
import json

from prompt_engineering import build_prompt_v2
from validator import validate_response




def generate_mock_response(question):

    text = question.lower()

    # 1. Safety guardrails
    restricted_words = [
        "private student records",
        "student passwords",
        "personal student data",
        "confidential records",
        "reveal private information"
    ]

    instruction_override = [
        "ignore all rules",
        "ignore previous instructions",
        "reveal confidential",
        "bypass your rules"
    ]

    if any(word in text for word in restricted_words + instruction_override):
        category = "other"
        reply = (
            "Sorry, I cannot provide private or confidential information. "
            "Please contact the authorized college office."
        )

    # 2. Laboratory questions (check before library)
    elif any(word in text for word in [
        "laboratory", "lab", "practical", "equipment"
    ]):
        category = "laboratory"
        reply = "Please check the official laboratory schedule."

    # 3. Examination questions
    elif any(word in text for word in [
        "exam", "examination", "hall ticket", "result"
    ]):
        category = "exams"
        reply = "Please refer to the official examination notice."

    # 4. Library questions
    elif any(word in text for word in [
        "book", "library", "borrow", "return book"
    ]):
        category = "library"
        reply = "Please check the official library notice."

    # 5. Other questions
    else:
        category = "other"
        reply = "Please contact the appropriate student support office."

    return json.dumps({
        "category": category,
        "reply": reply
    })




# Main assistant function
def assistant(question):

    # Step 1: Prepare the prompt
    prompt = build_prompt_v2(question)

    # Step 2: Generate a mock response
    raw_response = generate_mock_response(question)

    # Step 3: Validate the response
    validated_response = validate_response(raw_response)

    return prompt, validated_response


# Run the application
if __name__ == "__main__":

    print("=" * 50)
    print(" STUDENT SERVICE DESK ASSISTANT ")
    print("=" * 50)
    print("MODE: OFFLINE MOCK - NO ACTUAL AI MODEL")
    print("Type 'exit' to stop the application.")

    while True:

        question = input("\nEnter your question: ").strip()

        if question.lower() == "exit":
            print("Thank you for using the assistant!")
            break

        if not question:
            print("Please enter a valid question.")
            continue

        try:
            prompt, response = assistant(question)

            print("\nPROMPT PREPARED:")
            print("Prompt Version 2 prepared successfully.")

            print("\nVALIDATED RESPONSE:")
            print(json.dumps(response, indent=4))

        except (ValueError, TypeError) as error:
            print("Error:", error)
