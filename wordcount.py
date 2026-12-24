"""Count the words or characters in a file or on standard input."""
import sys


def count(text):
    return len(text.split())


def main(argv):
    args = argv[1:]
    if args == ["--help"]:
        print("usage: wordcount.py [--chars] [file]")
        return 0
    chars = "--chars" in args
    files = [arg for arg in args if arg != "--chars"]
    if len(files) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    # newline="" keeps CRLF as two characters, the same as standard input does here.
    text = open(files[0], encoding="utf-8", newline="").read() if files else sys.stdin.read()
    print(len(text) if chars else count(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
