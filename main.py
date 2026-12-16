import os

ENTRY_TEXT = "Sunbeam Borrowers' Day: stand in a patch of sunlight, lend your shadow a dance, and leave one kind note where it fell."


def validate(text):
    if not isinstance(text, str) or not 1 <= len(text) <= 140:
        raise ValueError("Entry must contain 1 to 140 characters.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if any(char in text for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Entry must be a single line.")
    if not text.startswith("Sunbeam Borrowers' Day:"):
        raise ValueError("Entry must start with the holiday name.")
    if not all(phrase in text for phrase in ("sunlight", "shadow", "kind note")):
        raise ValueError("Entry must mention sunlight, shadow, and kind note.")


def main():
    assert 1 <= len(ENTRY_TEXT) <= 140 and "\n" not in ENTRY_TEXT
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
