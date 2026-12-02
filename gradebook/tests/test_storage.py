
from gradebook.models import TraineeRecord
from gradebook.storage import save, load


def test_save_load_round_trip(tmp_path):
    records = [
        TraineeRecord(
            name="Lakshmi",
            score=85,
            tags=["Python", "Java"],
        ),
        TraineeRecord(
            name="Ravi",
            score=95,
            tags=["Django"],
        ),
    ]

    file_path = tmp_path / "gradebook.json"

    save(records, file_path)
    loaded_records = load(file_path)

    assert len(loaded_records) == len(records)

    for original, loaded in zip(records, loaded_records):
        assert loaded.name == original.name
        assert loaded.score == original.score
        assert loaded.tags == original.tags
        assert loaded.grade == original.grade
