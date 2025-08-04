testing = {"Ana", "Bob", "Charlie", "Diana"}
development = {"Charlie", "Eve", "Frank", "Ana"}
devops = {"George", "Ana", "Bob", "Eve"}

# Attended all three
all_three = testing & development & devops
print("Attended all three sessions:", all_three)

# Attended only one session
all_attendees = testing | development | devops
only_one = set()
for person in all_attendees:
    count = sum([
        person in testing,
        person in development,
        person in devops
    ])
    if count == 1:
        only_one.add(person)
print("Attended only one session:", only_one)

# Is testing subset of devops?
print("All testing attendees are in devops:", testing <= devops)

# All unique attendees sorted
sorted_all = sorted(all_attendees)
print("All attendees sorted:", sorted_all)

# Clear dev set after copying
dev_copy = development.copy()
development.clear()
print("Copied development set:", dev_copy)
print("Original development set after clearing:", development)
