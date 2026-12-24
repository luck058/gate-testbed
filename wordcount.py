"""Count words, characters or lines, or find the longest word."""
import sys


def count(text):
    return len(text.split())


def count_lines(text):
    # A last line with no newline after it still counts.
    return text.count("\n") + (text != "" and not text.endswith("\n"))


def main(argv):
    args = argv[1:]
    modes = ("--chars", "--lines", "--longest")
    if args == ["--help"]:
        print(f"usage: wordcount.py [{' | '.join(modes)}] [file]")
        return 0
    selected_modes = [mode for mode in modes if mode in args]
    if len(selected_modes) > 1:
        print(f"give only one of {' and '.join(selected_modes)}", file=sys.stderr)
        return 2
    mode = selected_modes[0] if selected_modes else None
    files = [arg for arg in args if arg not in modes]
    if len(files) > 1:
        print("give at most one file", file=sys.stderr)
        return 2
    # newline="" keeps CRLF as two characters, the same as standard input does here.
    text = open(files[0], encoding="utf-8", newline="").read() if files else sys.stdin.read()
    if mode == "--chars":
        print(len(text))
    elif mode == "--lines":
        print(count_lines(text))
    elif mode == "--longest":
        word = max(text.split(), key=len, default="")
        if word:
            print(f"{word} ({len(word)})")
    else:
        print(count(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
