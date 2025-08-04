numbers = [10, 20, 30, 40, 50]

# Access and print
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Middle element:", numbers[len(numbers) // 2])

# Add 60 at the end
numbers.append(60)
print("After appending 60:", numbers)

# Insert 15 at index 1
numbers.insert(1, 15)
print("After inserting 15 at index 1:", numbers)

# Remove last element
numbers.pop()
print("After removing last element:", numbers)

# Length
print("Length of the list:", len(numbers))

# Sort and print
numbers.sort()
print("Sorted list:", numbers)
