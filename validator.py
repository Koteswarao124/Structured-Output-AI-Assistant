
import json

# Allowed categories
LABELS = {
    "library",
    "exams",
    "other",
    "laboratory"
}


def validate_response(raw):

    # Step 1: Parse JSON
    try:
        data = json.loads(raw)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON format")

    # Step 2: Check dictionary/object
    if not isinstance(data, dict):
        raise ValueError("Response must be a JSON object")

    # Step 3: Check exact keys
    if set(data.keys()) != {"category", "reply"}:
        raise ValueError("Unexpected response fields")

    # Step 4: Validate category
    if not isinstance(data["category"], str):
        raise ValueError("Category must be text")

    if data["category"] not in LABELS:
        raise ValueError("Unknown category")

    # Step 5: Validate reply
    if not isinstance(data["reply"], str):
        raise ValueError("Reply must be text")

    if not data["reply"].strip():
        raise ValueError("Reply cannot be empty")

    # Return validated response
    return data


# Demonstration
if __name__ == "__main__":

    valid_response = (
        '{"category":"library",'
        '"reply":"Check the official library notice."}'
    )

    print("VALID RESPONSE:")
    print(validate_response(valid_response))

    invalid_response = (
        '{"category":"admin","reply":"Hello"}'
    )

    print("\nINVALID RESPONSE:")

    try:
        print(validate_response(invalid_response))

    except ValueError as error:
        print("Rejected:", error)
