import json
from pathlib import Path
from .models import TraineeRecord
def save(records, path):
    data = [record.to_dict() for record in records]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
def load(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [TraineeRecord.from_dict(item) for item in data]