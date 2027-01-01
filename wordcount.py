"""Count words, characters or lines, or find the longest or most common words."""
import collections
import re
import sys


def count(text):
    return len(text.split())


def count_lines(text):
    # A last line with no newline after it still counts.
    return text.count("\n") + (text != "" and not text.endswith("\n"))


def main(argv):
    args = argv[1:]
    modes = ("--chars", "--lines", "--longest", "--top")
    if args == ["--help"]:
        print(f"usage: wordcount.py [{' | '.join(modes)} [number]] [file]")
        print("       wordcount.py --version")
        return 0
    if args == ["--version"]:
        print("1.0")
        return 0
    top = 5
    if "--top" in args:
        after = args.index("--top") + 1
        # A whole number straight after --top is how many words to show, not a file.
        if after < len(args) and re.fullmatch(r"-?[0-9]+", args[after]):
            top = int(args.pop(after))
            if top < 1:
                print("--top needs a number of 1 or more", file=sys.stderr)
                return 2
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
            print(f"{word} [{len(word)}]")
    elif mode == "--top":
        # Words with equal counts keep the order in which they first appear.
        for word, times in collections.Counter(text.split()).most_common(top):
            print(f"{word} [{times}]")
    else:
        print(count(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
