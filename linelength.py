"""Print the length of each line of a text, one number per line."""
import sys


def line_lengths(text):
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    # The "\r" of a Windows line ending is part of the ending, not of the line.
    return [len(line.removesuffix("\r")) for line in lines]


def main(argv):
    args = argv[1:]
    if args == ["--help"]:
        print("usage: linelength.py [file]")
        return 0
    if len(args) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    if args:
        # newline="" keeps a lone "\r" from counting as a line break, the same as standard input does here.
        with open(args[0], encoding="utf-8", newline="") as file:
            text = file.read()
    else:
        text = sys.stdin.read()
    for length in line_lengths(text):
        print(length)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
