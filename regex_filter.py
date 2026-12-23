"""Detect a sample email address or a credential assignment with regex."""

import argparse  # Read one line of text from the terminal arguments.
from email.mime import text
import re  # Python's regular expression module.

# These raw strings let the regex engine interpret backslashes such as \b.
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
CREDENTIAL = re.compile(r"\b(?:password|api[_ -]?key)\s*[:=]\s*\S+", re.IGNORECASE)
PHONE = re.compile(r"(?<!\d)\d{10}(?!\d)")


def blocked_pattern(text):
    """Return the first rule name found in text, or None if both checks pass.

    A match means the classroom rule found a recognizable format. The
    return value names the rule without including the matched text.
    """
    # search checks anywhere in the string and returns a match or None.
    if EMAIL.search(text):
        return "email address"
    if CREDENTIAL.search(text):
        return "credential assignment"
    if PHONE.search(text):
        return "10-digit phone number"
    return None


def main():
    """Check one input and display the rule decision."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="A line containing classroom data.")
    # parse_args stores the values typed after the script name.
    args = parser.parse_args()
    reason = blocked_pattern(args.text)
    if reason is None:
        print("PASS: no classroom pattern detected.")
    else:
        print(f"BLOCK: {reason}")


if __name__ == "__main__":
    # Keep the terminal exercise separate from imports in other scripts.
    main()
