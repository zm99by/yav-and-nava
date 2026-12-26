from cards import cards

class Card():
    def __init__(self, name, faction, cost, text, lore):
        self.name = name
        self.faction = faction
        self.cost = cost
        self.text = text
        self.lore = lore

class Spell(Card):
    def info(self):
        return f'{self.name} ({self.cost}) — {self.text}'

class Creature(Card):
    def __init__(self, name, faction, kind, cost, atk, hp, text, lore):
        super().__init__(name, faction, cost, text, lore)
        self.atk = atk
        self.hp = hp
        self.kind = kind

    def info(self):
        return f'{self.name} [{self.kind}] ({self.cost}) {self.atk}/{self.hp} — {self.text}'

def make_card(card):
    if card["card_type"] == "істота":
        capture = Creature(card["name"], card["faction"], card["kind"], card["cost"], card["atk"], card["hp"], card["text"], card["lore"])
        return capture
    elif card["card_type"] == "заклён":
        spell = Spell(card["name"], card["faction"], card["cost"], card["text"], card["lore"])
        return spell
    else:
        raise ValueError(f" {card['name']} has wrong card_type {card['card_type']}")

deck = []
for card in cards:
    deck.append(make_card(card))

# for card in deck:
#     print(card.info())
