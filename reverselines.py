"""Print the lines of a text in reverse order."""
import sys


def reverse_lines(text):
    # Split on "\n" only, so the "\r" of a Windows line ending stays with its line.
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    # End every line, so a last line without a newline does not join the next one.
    return "".join(line + "\n" for line in reversed(lines))


def main(argv):
    args = argv[1:]
    if args == ["--help"]:
        print("usage: reverselines.py [file]")
        return 0
    if len(args) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    if args:
        # newline="" leaves line endings as they are.
        with open(args[0], encoding="utf-8", newline="") as file:
            text = file.read()
    else:
        text = sys.stdin.read()
    sys.stdout.write(reverse_lines(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
