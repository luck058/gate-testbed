import pathlib
import subprocess
import sys

PROGRAM = pathlib.Path(__file__).parent.parent / "readingtime.py"


def run(*args, text=""):
    return subprocess.run([sys.executable, PROGRAM, *args], input=text, capture_output=True, text=True)


def test_rounds_up_to_whole_minutes():
    for words, expected in ((1, "1\n"), (199, "1\n"), (200, "1\n"), (201, "2\n"), (400, "2\n"), (401, "3\n")):
        result = run(text="word " * words)
        assert (result.returncode, result.stdout) == (0, expected), words


def test_text_without_words_takes_no_time():
    for text in ("", " \t\n"):
        assert run(text=text).stdout == "0\n"


def test_reads_a_file(tmp_path):
    file = tmp_path / "text.txt"
    file.write_text("café\n" * 201, encoding="utf-8")
    assert run(file).stdout == "2\n"


def test_two_files_are_refused():
    result = run("a", "b")
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr == "give at most one file\n"


def test_help_shows_usage():
    assert run("--help").stdout == "usage: readingtime.py [file]\n"
