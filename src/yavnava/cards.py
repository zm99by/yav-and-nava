cards = [
  {"name": "Балотнік",   "faction": "Нава", "card_type": "істота", "kind": "дух вады",  "cost": 2, "atk": 1, "hp": 3,  "text": "Ахова",                                            "lore": "Тоўсты, сядзіць на дне балота і трымае людзей"},
  {"name": "Пеўні крык", "faction": "Яў",   "card_type": "заклён", "kind":  None,       "cost": 2,                     "text": "Наступае новы дзень. Вазьмі карту.",               "lore": "Ку-ка-рыку!!!!"},
  {"name": "Дамавік",    "faction": "Яў",   "card_type": "істота", "kind": "дух",       "cost": 1, "atk": 1, "hp": 2,  "text": "Ахова",                                            "lore": "Гаспадар хаты, ахоўвае дом"},
  {"name": "Бусел",      "faction": "Яў",   "card_type": "істота", "kind": "звер",      "cost": 2, "atk": 2, "hp": 1,  "text": "Пры выхадзе: вазьмі карту.",                       "lore": "Бусел прыносіць у дом шчасце"},
  {"name": "Каваль",     "faction": "Яў",   "card_type": "істота", "kind": "чалавек",   "cost": 4, "atk": 3, "hp": 4,  "text": "Ахова. Нежыць, якая атакуе Каваля, атрымлівае 2 урону", "lore": "Нячысць баіцца жалеза"}

]

for card in cards:
    if card["card_type"] == "істота":
        print(f'{card["name"]} ({card["cost"]}) {card["atk"]}/{card["hp"]} — {card["text"]} {card["kind"]}')
    elif card["card_type"] == "заклён":
        print(f'{card["name"]} ({card["cost"]}) — {card["text"]}')
    else:
        print(f'{card["card_type"]} - is wrong!!!')
