balotnik = {"name": "Балотнік", "faction": "Нава",  "card_type": "істота", "cost": 2 , "atk": 1, "hp": 3,  "text":"Ахова", "lore": "Тоўсты, сядзіць на дне балота і трымае людзей"}
peuni_kryk = {"name": "Пеўні крык", "faction": "Яў", "card_type": "заклён", "cost": 2, "text": "Наступае новы дзень. Вазьмі карту.", "lore": "Кукарыку!!!!"}

cards = [balotnik, peuni_kryk]

for card in cards:
    if card["card_type"] == "істота":
        print(f'{card["name"]} ({card["cost"]}) {card["atk"]}/{card["hp"]} — {card["text"]}')
    elif card["card_type"] == "заклён":
        print(f'{card["name"]} ({card["cost"]}) — {card["text"]}')
    else:
        print(f'{card["card_type"]} - is wrong!!!')
