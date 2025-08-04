sentence = "Python is fun because Python is powerful"
target_word = "Python"
new_word = "Programming"

words = sentence.split()
modified_words = [new_word if word == target_word else word for word in words]
new_sentence = " ".join(modified_words)

print("Original:", sentence)
print("Modified:", new_sentence)
