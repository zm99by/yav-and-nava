import random
from cards import cards
from models import make_card
from starter_decks import DECKS

def find_card(card_name):
    for card in cards:
        if card["name"] == card_name:
            return card

def check_deck(deck_list, faction):
    total = sum(deck_list.values())
    if total != 20:
        raise ValueError(f"трэба 20 карт, а зараз {total}")
    for item, count in deck_list.items():
        card = find_card(item)
        if card is None:
            raise ValueError(f"няма такой карты: {item}")
        if count > 2:
            raise ValueError(f"можа быць толькi 2 {item}")
        if card["legend"] and count > 1:
            raise ValueError(f"Заклятая можа быць толькi 1 {item}")
        if not card["in_deck"]:
            raise ValueError(f"нельга класці ў калоду {item}")
        if card["faction"] not in (faction,"нейтральная"):
            raise ValueError(f"нельга класці ў калоду іншай фракцыі {item}")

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
    check_deck(DECKS["Яў"],"Яў")
    check_deck(DECKS["Нава"],"Нава")