# Create 'students.txt' with sample content (run once)
with open("students.txt", "w") as f:
    f.write("Alice\nBob\nEve\nOscar\nUma\nCharlie\nIgor\n")

# Read and filter
with open("students.txt", "r") as f_in, open("filtered.txt", "w") as f_out:
    for line in f_in:
        name = line.strip()
        if name and name[0].upper() in "AEIOU":
            f_out.write(name + "\n")

print("Filtered names written to filtered.txt.")
