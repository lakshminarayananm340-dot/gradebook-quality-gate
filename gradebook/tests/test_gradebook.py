
import pytest

from gradebook.parsing import parse_line
from gradebook.errors import RecordFormatError, ScoreRangeError


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("BOB,55", ("BOB", 55)),
        (" BOB , 55 ", ("BOB", 55)),
        ("Alice,80", ("Alice", 80)),
        ("John,0", ("John", 0)),
        ("Mary,100", ("Mary", 100)),
    ],
)
def test_parse_line_valid(raw, expected):
    record = parse_line(raw)

    assert record.name == expected[0]
    assert record.score == expected[1]


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "BOB",
        "BOB,abc",
        ",55",
    ],
)
def test_parse_line_invalid(raw):
    with pytest.raises(RecordFormatError):
        parse_line(raw)


def test_score_range_error():
    with pytest.raises(ScoreRangeError) as exc:
        parse_line("BOB,150")

    assert exc.value.payload == 150
