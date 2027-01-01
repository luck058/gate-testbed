import pathlib
import subprocess
import sys

PROGRAM = pathlib.Path(__file__).parent.parent / "linelength.py"


def run(*args, text=""):
    return subprocess.run([sys.executable, PROGRAM, *args], input=text, capture_output=True, text=True)


def test_prints_one_length_per_line_including_blank_ones():
    result = run(text="one\n\ntwo words\n\tx \n")
    assert (result.returncode, result.stdout) == (0, "3\n0\n9\n3\n")


def test_a_last_line_without_a_newline_counts():
    assert run(text="one\nfour").stdout == "3\n4\n"


def test_empty_input_prints_nothing():
    result = run()
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")


def test_counts_characters_not_bytes_and_not_windows_line_endings(tmp_path):
    file = tmp_path / "text.txt"
    file.write_bytes("café\r\ntwo\r\na\rb\n".encode("utf-8"))
    result = run(file)
    assert (result.returncode, result.stdout) == (0, "4\n3\n3\n")


def test_two_files_are_refused():
    result = run("a", "b")
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr == "give at most one file\n"


def test_help_shows_usage():
    assert run("--help").stdout == "usage: linelength.py [file]\n"
