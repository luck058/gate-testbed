import pathlib
import subprocess
import sys

PROGRAM = pathlib.Path(__file__).parent.parent / "reverselines.py"


def run(*args, text=""):
    return subprocess.run([sys.executable, PROGRAM, *args], input=text, capture_output=True, text=True)


def test_reverses_lines_and_keeps_blank_ones():
    result = run(text="one\n\ntwo words\nthree\n")
    assert (result.returncode, result.stdout) == (0, "three\ntwo words\n\none\n")


def test_a_last_line_without_a_newline_stays_separate():
    assert run(text="one\ntwo").stdout == "two\none\n"


def test_empty_input_prints_nothing():
    result = run()
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")


def test_keeps_windows_line_endings_from_a_file(tmp_path):
    file = tmp_path / "text.txt"
    file.write_bytes("café\r\ntwo\r\n".encode("utf-8"))
    result = subprocess.run([sys.executable, PROGRAM, file], capture_output=True, env={"PYTHONIOENCODING": "utf-8"})
    assert result.stdout == "two\r\ncafé\r\n".encode("utf-8")


def test_two_files_are_refused():
    result = run("a", "b")
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr == "give at most one file\n"


def test_help_shows_usage():
    assert run("--help").stdout == "usage: reverselines.py [file]\n"
