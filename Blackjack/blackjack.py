'''
Terminal Blackjack
Aryona Lewis
'''

import random

# Cash 
CHIPS = [1, 5, 10, 25, 50]
STARTING_BANKROLL = 500

def create_deck(): # Figure out how to add in ace or 1 or 11. 
    card_values = {
        "King of Spade": 10, "King of Heart": 10, "King of Diamonds": 10, "King of Clubs": 10,
        "Queen of Spade": 10, "Queen of Heart": 10, "Queen of Diamond": 10, "Queen of Clubs": 10,
        "Jack of Spade": 10, "Jack of Heart": 10, "Jack of Diamond": 10, "Jack of Clubs": 10,
        "Ten of Spades": 10, "Ten of Heart": 10, "Ten of Diamond": 10, "Ten of Clubs": 10,
        "Nine of Spades": 9, "Nine of Heart": 9, "Nine of Diamond": 9, "Nine of Clubs": 9,
        "Eight of Spades": 8, "Eight of Hearts": 8, "Eight of Diamonds": 8, "Eight of Clubs":8,
        "Seven of Spades": 7, "Seven of Hearts": 7, "Seven of Diamonds": 7, "Seven of Clubs": 7,
        "Six of Spades": 6, "Six of Hearts": 6, "Six of Diamonds": 6, "Six of Clubs": 6,
        "Five of Spades": 5, "Five of Hearts": 5, "Five of Diamonds": 5, 'Five of Clubs': 5,
        "Four of Spades": 4, "Four of Hearts": 4, "Four of Diamonds": 4, "Four of Clubs": 4,
        "Three of Spades": 3, "Three of Hearts": 3, "Three of Diamonds": 3, "Three of Clubs": 3,
        "Two of Spades": 2, "Two of Hearts": 2, "Two of Diamonds": 2, "Two of Clubs": 2,
        "Ace of Spades": 11, "Ace of Hearts": 11, "Ace of Diamonds": 11, "Ace of Clubs": 11

    }
    deck = list(card_values.keys())
    random.shuffle(deck)
    return deck, card_values

def get_card_value(card, card_value):
    # helper for getting the numerical value
    return card_value(card)

def calculate_score(hand_cards, card_values):
    score = 0
    aces = 0
    for card in hand_cards:
        val = card_values[card]
        card += val
        if "Ace" in card:
            ace += 1

    while score > 21 and aces > 0:
        score -= 10
        aces -= 1
    return score

class Hand:
    def __init__(self,bet):
        self.cards = []
        self.bet = bet
        self.done = False
        self.bust = False 
        self.doubled = False
        self.score = 0

# While for most of the game. 
# Calculating deck, value of ace changes depending. 