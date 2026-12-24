"""Count the words, characters or lines in a file or on standard input."""
import sys


def count(text):
    return len(text.split())


def count_lines(text):
    # A last line with no newline after it still counts.
    return text.count("\n") + (text != "" and not text.endswith("\n"))


def main(argv):
    args = argv[1:]
    if args == ["--help"]:
        print("usage: wordcount.py [--chars | --lines] [file]")
        return 0
    chars = "--chars" in args
    lines = "--lines" in args
    if chars and lines:
        print("give only one of --chars and --lines", file=sys.stderr)
        return 2
    files = [arg for arg in args if arg not in ("--chars", "--lines")]
    if len(files) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    # newline="" keeps CRLF as two characters, the same as standard input does here.
    text = open(files[0], encoding="utf-8", newline="").read() if files else sys.stdin.read()
    if chars:
        print(len(text))
    elif lines:
        print(count_lines(text))
    else:
        print(count(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
