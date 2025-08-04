grades = {
    "Alice": "A",
    "Bob": "B",
    "Charlie": "A",
    "Diana": "C"
}

inverted = {}
for student, grade in grades.items():
    if grade not in inverted:
        inverted[grade] = []
    inverted[grade].append(student)

print("Inverted dictionary:")
print(inverted)
