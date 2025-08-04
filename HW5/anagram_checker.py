def letter_freq(word):
    freq = {}
    for char in word:
        freq[char] = freq.get(char, 0) + 1
    return freq

word1 = "listen"
word2 = "silent"

dict1 = letter_freq(word1)
dict2 = letter_freq(word2)

print("Before modification:")
print(f"{word1} → {dict1}")
print(f"{word2} → {dict2}")
print("Anagram:", dict1 == dict2)

# Modify one of them
dict2.pop('t')

print("\nAfter modification:")
print(f"{word1} → {dict1}")
print(f"{word2} → {dict2}")
