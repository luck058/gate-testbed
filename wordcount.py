"""Count the words in a file or on standard input."""
import sys


def count(text):
    return len(text.split())


def main(argv):
    if argv[1:] == ["--help"]:
        print("usage: wordcount.py [file]")
        return 0
    if len(argv) > 2:
        print("give at most one file", file=sys.stderr)
        return 2
    text = open(argv[1], encoding="utf-8").read() if len(argv) == 2 else sys.stdin.read()
    print(count(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
