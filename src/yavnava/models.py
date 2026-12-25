from cards import cards

class Spell():
    def __init__(self, name, faction, cost, text, lore):
        self.name = name
        self.faction = faction
        self.cost = cost
        self.text = text
        self.lore = lore
    def info(self):
        return f'{self.name} ({self.cost}) — {self.text}'

class Creature():
    def __init__(self, name, faction, kind, cost, atk, hp, text, lore):
        self.name = name
        self.atk = atk
        self.hp = hp
        self.faction = faction
        self.kind = kind
        self.cost = cost
        self.text = text
        self.lore = lore

    def info(self):
        return f'{self.name} [{self.kind}] ({self.cost}) {self.atk}/{self.hp} — {self.text}'

balotnik_card = cards[15]
piewny_krik_card = cards[0]

balotnik = Creature(
    name=balotnik_card["name"],
    faction=balotnik_card["faction"],
    kind=balotnik_card["kind"],
    cost=balotnik_card["cost"],
    atk=balotnik_card["atk"],
    hp=balotnik_card["hp"],
    text=balotnik_card["text"],
    lore=balotnik_card["lore"],
)

piewny_krik = Spell(
    name=piewny_krik_card["name"],
    faction=piewny_krik_card["faction"],
    cost=piewny_krik_card["cost"],
    text=piewny_krik_card["text"],
    lore=piewny_krik_card["lore"],
)

cards_list = [balotnik, piewny_krik]

for card in cards_list:
    print(card.info())