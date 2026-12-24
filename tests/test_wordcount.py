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


def test_counts_characters_including_spaces_and_newlines():
    assert run("--chars", text="one two\n").stdout == "8\n"


def test_counts_characters_not_bytes_in_a_file(tmp_path):
    file = tmp_path / "text.txt"
    file.write_bytes("é\r\n".encode("utf-8"))
    assert run("--chars", file).stdout == "3\n"
    assert run(file, "--chars").stdout == "3\n"


def test_counts_lines_including_blank_ones():
    assert run("--lines", text="one two\n\nthree\n").stdout == "3\n"


def test_counts_a_last_line_without_a_newline():
    assert run("--lines", text="one\ntwo").stdout == "2\n"


def test_empty_input_has_no_lines():
    assert run("--lines").stdout == "0\n"


def test_counts_lines_in_a_file_with_windows_line_endings(tmp_path):
    file = tmp_path / "text.txt"
    file.write_bytes(b"one\r\ntwo\r\n")
    assert run("--lines", file).stdout == "2\n"
    assert run(file, "--lines").stdout == "2\n"


def test_chars_and_lines_together_are_refused():
    assert run("--chars", "--lines").returncode == 2


def test_prints_the_first_longest_word_and_its_length_from_standard_input():
    result = run("--longest", text="elephant\t a\nkangaroo  two")
    assert result.returncode == 0
    assert result.stdout == "elephant (8)\n"


def test_prints_the_longest_word_and_its_character_count_from_a_file(tmp_path):
    file = tmp_path / "text.txt"
    file.write_text("ééé\ncafé\n", encoding="utf-8")
    assert run("--longest", file).stdout == "café (4)\n"
    assert run(file, "--longest").stdout == "café (4)\n"


def test_longest_prints_nothing_when_there_are_no_words():
    for text in ("", " \t\n"):
        result = run("--longest", text=text)
        assert (result.returncode, result.stdout, result.stderr) == (0, "", "")


def test_longest_cannot_be_combined_with_another_mode():
    assert run("--longest", "--chars").returncode == 2
    assert run("--lines", "--longest").returncode == 2


def test_help_lists_longest():
    assert "--longest" in run("--help").stdout
