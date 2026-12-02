import runpy
from pathlib import Path
import pytest

from gradebook.grading import grade, passing


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (39, "F"),
        (40, "D"),
        (69, "D"),
        (70, "C"),
        (79, "C"),
        (80, "B"),
        (89, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_grade_boundaries(score, expected):
    assert grade(score) == expected


def test_passing_records():
    records = [
        ("Lakshmi", 85),
        ("Ravi", 35),
        ("Kannan", 40),
        ("Arun", 25),
    ]

    result = passing(records)

    assert result == [
        ("Lakshmi", 85),
        ("Kannan", 40),
    ]
    
def test_grading_main_block(capsys):
    grading_file = Path(__file__).resolve().parents[1] / "grading.py"

    runpy.run_path(str(grading_file), run_name="__main__")

    captured = capsys.readouterr()

    assert "Grade: B" in captured.out
    assert "Passing:" in captured.out

