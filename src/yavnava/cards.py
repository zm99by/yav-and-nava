cards = [
  {"name": "Пеўні крык","legend": False,"faction": "Яў","in_deck":True,   "card_type": "заклён", "kind":  None,       "cost": 2,               "text": "Наступае новы дзень. Вазьмі карту.",                       "lore": "Ку-ка-рыку!!!!"},
  {"name": "Жменя солі","legend": False,"faction": "Яў","in_deck":False,   "card_type": "заклён", "kind":  None,       "cost": 0,               "text": "+1 мана на гэты ход. Толькі ў гульца, які ходзіць другім.","lore": "Соль, галоўны абярэг ад нячысці"},
  {"name": "Асінавы кол","legend": False,"faction": "Яў","in_deck":True,   "card_type": "заклён", "kind":  None,       "cost": 3,               "text": "Знішчы істоту-нежыць. Калі мэта не нежыць, 3 урону.",       "lore": "Асіна забівае вупыра"},
  {"name": "Купальскае вогнішча","legend": False,"faction": "Яў","in_deck":True,   "card_type": "заклён", "kind":  None,       "cost": 4,               "text": "2 урону ўсім варожым істотам.",                            "lore": "Праз купальскае вогнішча нячысць не пройдзе"},
  {"name": "Падпасак","legend": False,"faction": "Яў","in_deck":False,   "card_type": "істота", "kind": "чалавек",    "cost": 0, "atk": 1, "hp": 1,  "text": "Жэтон: прыклікае здольнасць Пастуха ўдзень.",              "lore": "Прыходзіць на зоў, каб глядзець за жывёлай на пашы"},
  {"name": "Дамавік","legend": False,"faction": "Яў","in_deck":True,   "card_type": "істота", "kind": "дух",        "cost": 1, "atk": 1, "hp": 2,  "text": "Ахова",                                                    "lore": "Гаспадар хаты, ахоўвае дом"},
  {"name": "Бусел","legend": False,"faction": "Яў","in_deck":True,  "card_type": "істота", "kind": "звер",       "cost": 2, "atk": 2, "hp": 1,  "text": "Пры выхадзе: вазьмі карту.",                               "lore": "Бусел прыносіць у дом шчасце"},
  {"name": "Хорт","legend": False,"faction": "Яў","in_deck":True,  "card_type": "істота", "kind": "звер",       "cost": 2, "atk": 2, "hp": 2,  "text": "Імклівасць",                                               "lore": "Хуткі паляўнічы сабака"},
  {"name": "Каваль","legend": False,"faction": "Яў","in_deck":True,   "card_type": "істота", "kind": "чалавек",    "cost": 4, "atk": 3, "hp": 4,  "text": "Ахова. Нежыць, якая атакуе Каваля, атрымлівае 2 урону.",    "lore": "Нячысць баіцца жалеза"},
  {"name": "Бабка-шаптуха","legend": False,"faction": "Яў","in_deck":True,   "card_type": "істота", "kind": "чалавек",    "cost": 3, "atk": 2, "hp": 3,  "text": "Пры выхадзе: вылечы свайго героя на 3, удзень на 5.",      "lore": "Знахарка шэпча над вадой"},
  {"name": "Пушчанскі Зубр","legend": True,"faction": "Яў","in_deck":True,   "card_type": "істота", "kind": "звер",       "cost": 7, "atk": 6, "hp": 8,  "text": "Ахова. Легендарная.",                                      "lore": "Гаспадар Белавежскай пушчы"},
  {"name": "Пякельнік","legend": True,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "пярэварацень","cost": 7, "atk": 6, "hp": 6,  "text": "Пры выхадзе: 2 урону ўсім іншым істотам. Легендарная.",    "lore": "Вогненны чорт з пекла"},
  {"name": "Хапун","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "дух",         "cost": 4, "atk": 3, "hp": 3,  "text": "Пры выхадзе: вярні варожую істоту ў руку суперніка.",      "lore": "Хапае і нясе ў мяшку"},
  {"name": "Русалка","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "дух вады",    "cost": 3, "atk": 2, "hp": 3,  "text": "Пры выхадзе: 2 урону варожай істоце.",                     "lore": "Зацягвае ў ваду"},
  {"name": "Шэшка","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "дух",         "cost": 3, "atk": 1, "hp": 2,  "text": "Пры выхадзе: забяры выпадковую карту з рукі суперніка.",   "lore": "Дробны чорцік-пакаснік, крадзе"},
  {"name": "Мара","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "дух",         "cost": 2, "atk": 3, "hp": 1,  "text": "Ноччу: Нябачная",                                          "lore": "Прыходзіць у сне"},
  {"name": "Балотнік","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "дух вады",    "cost": 2,"atk": 1, "hp": 3,  "text": "Ахова",                                            "lore": "Тоўсты, сядзіць на дне балота і трымае людзей"},
  {"name": "Вупыр","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "нежыць",      "cost": 3,"atk": 3, "hp": 3,  "text": "Ноччу: Смактанне",                                 "lore": "Ноччу п'е кроў"},
  {"name": "Ваўкалак","legend": False,"faction": "Нава","in_deck":True, "card_type": "істота", "kind": "пярэварацень","cost": 3,"atk": 3, "hp": 3,  "text": "Ноччу: +2 да атакі",                               "lore": "Ноччу ператвараецца ў ваўка"},
  {"name": "Шэпт з балота","legend": False,"faction": "Нава", "in_deck":False,"card_type": "заклён", "kind": None,        "cost": 0,"text": "+1 мана на гэты ход. Толькі ў гульца, які ходзіць другім.",            "lore": "Балота кліча і падказвае"},
  {"name": "Начны туман","legend": False,"faction": "Нава","in_deck":True, "card_type": "заклён", "kind": None,        "cost": 3,"text": "Наступае ноч. Твае істоты атрымліваюць +1 да атакі да канца ходу.", "lore": "Ноч, час нячысці"},
  {"name": "Блукаючы агеньчык","legend": False,"faction":"нейтральная","in_deck":True,"card_type": "істота", "kind": "дух",   "cost": 1,"atk": 1, "hp": 1,"text": "Пасля смерці: вазьмі карту.",                      "lore": "Агеньчыкі гараць над закапанымі скарбамі"},
  {"name": "Лясун","legend": False,"faction":"нейтральная","in_deck":True,"card_type": "істота", "kind": "дух",   "cost": 3,"atk": 2, "hp": 3,"text": "Пры выхадзе: зачаруй варожую істоту.",             "lore": "Водзіць падарожнікаў кругамі, і тыя губляюць дарогу"},
  {"name": "Цмок","legend": True,"faction":"нейтральная","in_deck":True,"card_type": "істота", "kind": "дракон","cost": 8,"atk": 7, "hp": 7,"text": "Ахова. Пры выхадзе: 2 урону дзвюм розным варожым мэтам. Калі мэта адна, яна атрымлівае 2 урону. Легендарная.", "lore": "Змей дыхае агнём над заклятымі скарбамі"},
]

if __name__ == "__main__":

    for card in cards:
        if card["card_type"] == "істота":
            print(f'{card["name"]} [{card["kind"]}] ({card["cost"]}) {card["atk"]}/{card["hp"]} — {card["text"]}')
        elif card["card_type"] == "заклён":
            print(f'{card["name"]} ({card["cost"]}) — {card["text"]}')
        else:
            print(f'{card["card_type"]} - is wrong!!!')
