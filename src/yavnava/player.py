from deck import make_deck
from starter_decks import DECKS
from deck import check_deck

class Player:
    def __init__(self, name, faction):
        self.name = name
        self.faction = faction
        self.hp = 30
        self.hand = []
        check_deck(DECKS[faction], faction)
        self.deck = make_deck(DECKS[faction])

    def draw_card(self):
        if len(self.deck) > 0:
            card = self.deck.pop()
            if len(self.hand) <= 9:
                self.hand.append(card)


if __name__ == "__main__":
    vova = Player("Вова", "Яў")
    nina = Player("Ніна", "Нава")

    for i in range(3):
        vova.draw_card()

    for i in range(4):
        nina.draw_card()

    print("Вова:", len(vova.deck), len(vova.hand))
    print("Ніна:", len(nina.deck), len(nina.hand))