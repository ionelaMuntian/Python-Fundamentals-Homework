data = [
    ['2021-01-01', 20, 10],
    ['2021-01-02', 20, 18],
    ['2021-01-03', 10, 10],
    ['2021-01-04', 102, 100],
    ['2021-01-05', 45, 25]
]

# Add difference at index 1
for row in data:
    difference = row[1] - row[2]
    row.insert(1, difference)

# Find the date with the largest difference
max_diff = -1
max_date = ""
for row in data:
    if row[1] > max_diff:
        max_diff = row[1]
        max_date = row[0]

# Print mutated data and result
for row in data:
    print(row)
print(f"Date with largest difference: {max_date}")
