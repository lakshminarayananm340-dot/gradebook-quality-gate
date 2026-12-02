from .models import TraineeRecord
def list_records(records, passing_only=False):
    result = records
    if passing_only:
        result = [record for record in records if record.score >= 40]
    return sorted(result, key=lambda record: record.score, reverse=True)
def summarise(records):
    scores = [record.score for record in records]
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for record in records:
        grades[record.grade] += 1
    return {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 1) if scores else 0,
        "min": min(scores) if scores else None,
        "max": max(scores) if scores else None,
        "grades": grades
    }