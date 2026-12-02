
import pytest

from gradebook.parsing import parse_line
from gradebook.errors import RecordFormatError


def test_parse_valid_record():
    record = parse_line("Lakshmi,85,Python,Java")

    assert record.name == "Lakshmi"
    assert record.score == 85
    assert record.tags == ["Python", "Java"]


@pytest.mark.parametrize(
    "raw",
    [
        "Lakshmi",
        "Lakshmi,abc",
        ",85",
        "Lakshmi,150",
    ],
)
def test_parse_malformed_records(raw):
    with pytest.raises(RecordFormatError):
        parse_line(raw)
