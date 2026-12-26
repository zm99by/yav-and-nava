import random
from cards import cards
from models import make_card

deck = []
for card in cards:
    if card["in_deck"] == True and (card["faction"] == "Яў" or card["faction"] == "нейтральная"):
        deck.append(make_card(card))
        if not card["legend"]:
            deck.append(make_card(card))
random.shuffle(deck)
deck = deck[:20]
print(len(deck))

for card in deck:
    print(card.name)
