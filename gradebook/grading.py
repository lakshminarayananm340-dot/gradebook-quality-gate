from gradebook.parsing import PASS_MARK
PASS_MARK = 40
def grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= PASS_MARK:
        return "D"
    else:
        return "F"
def passing(records: list[tuple[str, int]]) -> list:
    return [
        record for record in records
        if record[1] >= PASS_MARK
    ]
if __name__ == "__main__":
    print("Grade:", grade(85))
    records = [("Kannan", 85), ("Ravi", 45)]
    print("Passing:", passing(records))