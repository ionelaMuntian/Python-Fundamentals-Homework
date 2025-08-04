# Create 'log.txt' with example content (run once)
with open("log.txt", "w") as f:
    f.write("Line one\nLine two\nLine three\nLine four\nLine five\n")

# Reverse content
with open("log.txt", "r") as log_file:
    lines = log_file.readlines()

with open("reversed_log.txt", "w") as rev_file:
    for line in reversed(lines):
        rev_file.write(line)

print("Reversed content written to reversed_log.txt.")
