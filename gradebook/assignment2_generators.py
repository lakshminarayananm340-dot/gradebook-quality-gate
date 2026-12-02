from itertools import islice
from gradebook.parsing import parse_line
read_count = 0
def read_lines(path):
    global read_count
    with open(path, "r") as file:
        for line in file:
            read_count += 1
            print("Reading line:", read_count)

            line = line.strip()
            if line:
                yield line
def parse(lines):
    for line in lines:
        yield parse_line(line)
def top_scorers(records, mark=75):
    return ((name, score) for name, score in records
            if score >= mark)
# 4. Generate a file containing 1000 lines
with open("students.txt", "w") as file:
    for i in range(1, 1001):
        score = 90 if i <= 5 else 60
        file.write(f"Student{i}:{score}\n")
# 5. Chain all three generators
lines = read_lines("students.txt")
records = parse(lines)
top = top_scorers(records, mark=75)
# Consume only the first five results
result = list(islice(top, 5))
print("\nTop scorers:")
for student in result:
    print(student)
print("\nLines actually read:", read_count)
print("Total lines available: 1000")
def flatten(*iterables):
    for iterable in iterables:
        yield from iterable
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [7, 8, 9]
print("\nFlattened list:")
print(list(flatten(list1, list2, list3)))
