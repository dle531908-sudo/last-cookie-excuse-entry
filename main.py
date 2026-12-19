"""Writes the last cookie excuse to entry.txt."""

from os import environ
import pathlib

LINE = "I asked the chatbot if I could eat the last Christmas cookie; it said, 'As an AI, I can't stop you.'"


def destination():
    root = environ.get("MAKEFUN_OUTPUT_DIR")
    folder = pathlib.Path(root) if root else pathlib.Path(__file__).resolve().parent / "output"
    return folder / "entry.txt"


def main():
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == '__main__':
    main()
