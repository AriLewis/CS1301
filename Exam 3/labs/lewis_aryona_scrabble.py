'''
Program: Scrabble
Author: Aryona Lewis
Description: Calculate the base Scrabble point value of words using a letter score dictionary.
'''

# Dictionary of Scrabble point values for each letter
letter_values = {
    'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 'F': 4, 'G': 2, 'H': 4,
    'I': 1, 'J': 8, 'K': 5, 'L': 1, 'M': 3, 'N': 1, 'O': 1, 'P': 3,
    'Q': 10, 'R': 1, 'S': 1, 'T': 1, 'U': 1, 'V': 4, 'W': 4, 'X': 8,
    'Y': 4, 'Z': 10
}

def calculate_score(word):
    total = 0
    for letter in word:
        total += letter_values[letter]
    return total

# Main program: keep asking for words until quit/q
word = input(":> ")
while word != 'quit' and word != 'q':
    word = word.upper()
    score = calculate_score(word)
    print(f"{word} is worth {score} points.")
    word = input(":> ")
