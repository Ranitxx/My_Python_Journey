def highest_scorer(data):
    highest_name = ""
    highest_mark = -1
    for name, mark in data.items():
        if mark > highest_mark:
            highest_mark = mark
            highest_name = name
    return highest_name, highest_mark
def average_marks(data):
    total = 0
    for mark in data.values():
        total += mark
    avg = total / len(data)
    return avg
students = {}
for i in range(5):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks
topper_name, topper_marks = highest_scorer(students)
avg = average_marks(students)
print("\n--- Class Result ---")
print(f"Highest Scorer: {topper_name} with {topper_marks} marks")
print(f"Average Marks of Class: {avg:.2f}")
