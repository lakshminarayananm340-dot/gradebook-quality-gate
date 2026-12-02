from dataclasses import dataclass, field
class ScoreRangeError(Exception):
    pass
# 1. TraineeRecord
@dataclass
class TraineeRecord:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self):
        if not 0 <= self.score <= 100:
            raise ScoreRangeError("Score must be between 0 and 100")

        self.grade = (
            "A" if self.score >= 90 else
            "B" if self.score >= 75 else
            "C" if self.score >= 60 else
            "D" if self.score >= 50 else "F"
        )
t1 = TraineeRecord("Arun", 95, ["Python"])
t2 = TraineeRecord("Arun", 95, ["Python"])
print(t1)                 
print(t1 == t2)           
# 2. Ranked variant and sorting
@dataclass(order=True)
class Ranked:
    score: int
    name: str
roster = [
    Ranked(80, "Arun"),
    Ranked(95, "Bala"),
    Ranked(60, "Charan")
]
print(sorted(roster))
# 3. Frozen Slot
@dataclass(frozen=True)
class Slot:
    day: str
    hour: int
slot = Slot("Monday", 10)
schedule = {slot: "Python Training"}
print(schedule)
# slot.hour = 12
# Raises FrozenInstanceError because Slot is frozen.
