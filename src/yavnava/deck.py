import random
from cards import cards
from models import make_card

def make_deck(faction):
    deck = []
    if faction not in ("Нава", "Яў", "нейтральная"):
        raise ValueError(f"няма такой фракцыі: {faction}")
    for card in cards:
        if card["in_deck"] == True and (card["faction"] == faction or card["faction"] == "нейтральная"):
            deck.append(make_card(card))
            if not card["legend"]:
                deck.append(make_card(card))
    random.shuffle(deck)
    deck = deck[:20]
    return deck

if __name__ == "__main__":
    print(len(make_deck("Нава")))
    print(len(make_deck("Яў")))