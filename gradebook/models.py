
from dataclasses import dataclass, field
from .errors import ScoreRangeError


@dataclass
class TraineeRecord:
    name: str
    score: float
    tags: list = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Name cannot be empty")

        if not isinstance(self.score, (int, float)) or isinstance(self.score, bool):
            raise ValueError("Score must be numeric")

        if not 0 <= self.score <= 100:
            raise ScoreRangeError(
                "Score must be between 0 and 100",
                payload=self.score
            )

        if self.score >= 90:
            self.grade = "A"
        elif self.score >= 80:
            self.grade = "B"
        elif self.score >= 70:
            self.grade = "C"
        elif self.score >= 60:
            self.grade = "D"
        else:
            self.grade = "F"

    def to_dict(self):
        return {
            "name": self.name,
            "score": self.score,
            "tags": self.tags
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            score=data["score"],
            tags=data.get("tags", [])
        )
