# List comprehension: squares
squares = [x**2 for x in range(1, 11)]
print("Squares:", squares)

# Set comprehension: divisible by 7
div7 = {x for x in range(1, 51) if x % 7 == 0}
print("Divisible by 7:", div7)

# Dictionary comprehension: filter passed students
score = {"Alice": 85, "Bob": 59, "Charlie": 92}
passed = {k: v for k, v in score.items() if v >= 60}
print("Passed students:", passed)

# Nested dictionary comprehension: weekly attendance
students = ["Michael", "David", "Liza"]
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri"]

attendance = {
    student: {
        day: (day in ["Mon", "Wed"]) for day in weekdays
    }
    for student in students
}
print("Weekly attendance log:")
for student, days in attendance.items():
    print(f"{student}: {days}")
