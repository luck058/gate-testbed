import pathlib
import subprocess
import sys

PROGRAM = pathlib.Path(__file__).parent.parent / "wordcount.py"


def run(*args, text=""):
    return subprocess.run([sys.executable, PROGRAM, *args], input=text, capture_output=True, text=True)


def test_counts_words():
    assert run(text="one two  three\n").stdout == "3\n"


def test_empty_input_is_zero():
    assert run().stdout == "0\n"


def test_two_files_are_refused():
    assert run("a", "b").returncode == 2
