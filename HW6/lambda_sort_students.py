names = ["Lucas", "Nataly", "Megi", "Maria", "Steven"]
scores = [85, 92, 78, 81, 67]

# Combine and filter
students = [(name, score) for name, score in zip(names, scores) if score >= 80]

# Sort by score descending using lambda
students_sorted = sorted(students, key=lambda x: x[1], reverse=True)

# Output
for name, score in students_sorted:
    print(f"{name}: {score}")
