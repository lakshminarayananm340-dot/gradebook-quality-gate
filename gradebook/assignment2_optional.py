from gradebook.dataclass import TraineeRecord
def find(roster: list[TraineeRecord], name: str) -> TraineeRecord | None:
    for trainee in roster:
        if trainee.name == name:
            return trainee
    return None
def best_by_tag(roster: list[TraineeRecord], tag: str) -> TraineeRecord | None:
    matching = [t for t in roster if tag in t.tags]
    return max(matching, key=lambda t: t.score) if matching else None
# Initial mypy errors before None checks:
# error: Item "None" has no attribute "name"
# error: Item "None" has no attribute "score"
def process_roster(roster: list[TraineeRecord]) -> None:
    trainee = find(roster, "Arun")
    if trainee is not None:
        print(trainee.name)
    best = best_by_tag(roster, "Python")
    if best is not None:
        print(best.score)
def load_score(raw: str) -> int | str:
    try:
        return int(raw)
    except ValueError:
        return raw
def display_score(raw: str) -> None:
    score = load_score(raw)
    if isinstance(score, int):
        print("Score:", score)
    else:
        print("Invalid score:", score)
if __name__ == "__main__":
    roster = [
        TraineeRecord("Arun", 85, ["Python"]),
        TraineeRecord("Kumar", 92, ["Java"]),
        TraineeRecord("Ravi", 78, ["Python"])
    ]
    process_roster(roster)
    display_score("95")
    display_score("abc")