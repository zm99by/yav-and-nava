import random
from cards import cards
from models import make_card
from starter_decks import DECKS

def find_card(card_name):
    for card in cards:
        if card["name"] == card_name:
            return card

def make_deck(deck_list):
    deck = []
    for item, count in deck_list.items():
        card = find_card(item)
        for i in range (count):
            new_card = make_card(card)
            deck.append(new_card)
    random.shuffle(deck)
    return deck


if __name__ == "__main__":

    print(len(make_deck(DECKS["Яў"])))
    print(len(make_deck(DECKS["Нава"])))