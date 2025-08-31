import os
import re
import sys
from argparse import ArgumentParser, Namespace
from typing import List


EMAIL_PATTERN = re.compile(
    r'(?i)(?<![A-Za-z0-9._%+-])([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})(?![A-Za-z0-9._%+-])'
)


def read_text_file(path: str) -> str:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Input file not found: {path}")
    # Robust read: ignore undecodable bytes if any
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def extract_emails_from_text(text: str) -> List[str]:
    emails = EMAIL_PATTERN.findall(text)
    # Normalize and uniquify
    emails = sorted(set(e.strip() for e in emails if e.strip()))
    return emails


def write_lines(path: str, lines: List[str]) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    if parent and not os.path.exists(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def main(args: Namespace) -> int:
    try:
        # Resolve absolute paths for clarity in messages
        in_path = os.path.abspath(args.input)
        out_path = os.path.abspath(args.output)

        text = read_text_file(in_path)
        emails = extract_emails_from_text(text)

        write_lines(out_path, emails)

        if emails:
            print(f"✅ Extracted {len(emails)} email(s). Saved to:\n{out_path}")
        else:
            print(f"ℹ️ No emails found in input. Created an empty file at:\n{out_path}")

        return 0
    except FileNotFoundError as e:
        print(f"❌ {e}")
        return 1
    except PermissionError as e:
        print(f"❌ Permission error. Try a different folder or run VS Code as admin.\nDetails: {e}")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    parser = ArgumentParser(description="Extract all email addresses from a .txt file and save them to another file.")
    parser.add_argument("-i", "--input", default="input.txt", help="Path to input .txt file (default: input.txt)")
    parser.add_argument("-o", "--output", default="emails.txt", help="Path to output file (default: emails.txt)")
    sys.exit(main(parser.parse_args()))
