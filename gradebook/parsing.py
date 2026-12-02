
import logging
from pathlib import Path

from .models import TraineeRecord
from .errors import RecordFormatError, ScoreRangeError

logger = logging.getLogger(__name__)

PASS_MARK = 40


def parse_line(raw: str) -> TraineeRecord:
    try:
        raw = raw.strip()

        # Support comma-separated and colon-separated records
        if ":" in raw and "," not in raw:
            parts = raw.split(":")
        else:
            parts = raw.split(",")

        if len(parts) < 2:
            raise ValueError("Expected name and score")

        name = parts[0].strip()

        if not name:
            raise ValueError("Name cannot be empty")

        score = float(parts[1].strip())

        if not 0 <= score <= 100:
            raise ScoreRangeError(score)

        tags = [
            tag.strip()
            for tag in parts[2:]
            if tag.strip()
        ]

        return TraineeRecord(
            name=name,
            score=score,
            tags=tags
        )

    except ScoreRangeError:
        raise

    except (ValueError, TypeError) as exc:
        raise RecordFormatError(
            f"Invalid record format: {raw}"
        ) from exc

    except Exception as exc:
        raise RecordFormatError(
            f"Invalid trainee record: {raw}"
        ) from exc


def load_file(path: str) -> list[TraineeRecord]:
    records = []
    file_path = Path(path)

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, raw in enumerate(file, start=1):

            if not raw.strip():
                continue

            try:
                record = parse_line(raw)
                records.append(record)

            except RecordFormatError as exc:
                logger.warning(
                    "Skipping invalid line %d: %s",
                    line_number,
                    exc
                )

    return records
