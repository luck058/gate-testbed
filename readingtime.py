"""Print how many minutes a text takes to read, at 200 words a minute, rounded up."""
import sys

WORDS_PER_MINUTE = 200


def minutes(text):
    # Negating around // rounds up, so 201 words take 2 minutes.
    return -(-len(text.split()) // WORDS_PER_MINUTE)


def main(argv):
    args = argv[1:]
    if args == ["--help"]:
        print("usage: readingtime.py [file]")
        return 0
    if len(args) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    if args:
        with open(args[0], encoding="utf-8") as file:
            text = file.read()
    else:
        text = sys.stdin.read()
    print(minutes(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
