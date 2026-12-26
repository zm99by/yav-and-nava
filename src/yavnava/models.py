from cards import cards

class Card():
    def __init__(self, name, legend,faction, cost, text, lore, in_deck):
        self.name = name
        self.legend = legend
        self.faction = faction
        self.cost = cost
        self.text = text
        self.lore = lore
        self.in_deck = in_deck

class Spell(Card):
    def info(self):
        return f'{self.name} ({self.cost}) — {self.text}'

class Creature(Card):
    def __init__(self, name, legend, faction, kind, cost, atk, hp, text, lore, in_deck):
        super().__init__(name, legend, faction, cost, text, lore, in_deck)
        self.atk = atk
        self.hp = hp
        self.kind = kind

    def info(self):
        return f'{self.name} [{self.kind}] ({self.cost}) {self.atk}/{self.hp} — {self.text}'

    def take_damage(self, damage):
        self.hp = self.hp - damage

    def attack(self, other):
        other.take_damage(self.atk)
        self.take_damage(other.atk)

    def is_alive(self):
        return self.hp > 0

def make_card(card):
    if card["card_type"] == "істота":
        capture = Creature(card["name"],card["legend"],card["faction"], card["kind"], card["cost"], card["atk"], card["hp"], card["text"], card["lore"], card["in_deck"])
        return capture
    elif card["card_type"] == "заклён":
        spell = Spell(card["name"],card["legend"], card["faction"], card["cost"], card["text"], card["lore"],card["in_deck"])
        return spell
    else:
        raise ValueError(f" {card['name']} has wrong card_type {card['card_type']}")

all_cards = []
for card in cards:
    all_cards.append(make_card(card))

if __name__ == "__main__":

    for card in all_cards:
        print(card.info())
