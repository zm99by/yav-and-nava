from deck import make_deck
from starter_decks import DECKS
from deck import check_deck
from models import Creature

class Player:
    def __init__(self, name, faction):
        self.name = name
        self.faction = faction
        self.hp = 30
        self.hand = []
        self.max_mana = 0
        self.mana = 0
        if faction not in DECKS:
            raise ValueError(f"няма такой фракцыі: {faction}")
        check_deck(DECKS[faction], faction)
        self.deck = make_deck(DECKS[faction])
        self.board = []

    def start_turn(self):
        if self.max_mana < 10:
            self.max_mana += 1
        self.mana = self.max_mana

    def draw_card(self):
        if len(self.deck) > 0:
            card = self.deck.pop()
            if len(self.hand) <= 9:
                self.hand.append(card)

    def play_card(self, card):
        if isinstance(card,Creature) and len(self.board) >= 6:
            return
        if card not in self.hand:
            return
        if card.cost <= self.mana:
            self.mana -= card.cost
            self.hand.remove(card)
            if isinstance(card,Creature):
                self.board.append(card)

if __name__ == "__main__":
    vova = Player("Вова", "Яў")
    nina = Player("Ніна", "Нава")

    for i in range(3):
        vova.draw_card()

    for i in range(4):
        nina.draw_card()

    print("Вова:", len(vova.deck), len(vova.hand))
    print("Ніна:", len(nina.deck), len(nina.hand))

    vova.mana = 10
    vova.play_card(vova.hand[0])
    print(len(vova.hand), len(vova.board))