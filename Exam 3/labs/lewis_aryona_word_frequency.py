'''
Program: Word Frequency
Author: Aryona Lewis
Description: Build a bag-of-words dictionary from input text and display word frequencies sorted by key.
'''
def build_dictionary(words):
    word_counts = {}

def build_dictionary(words):
    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
    return word_counts


text = input(":> ")
words = text.lower().split()
print(words)

word_counts = build_dictionary(words)

for key in sorted(word_counts.keys()):
    print(f"{key} - {word_counts[key]}")
