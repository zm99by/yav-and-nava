from models import all_cards

for card in all_cards:
    if card.name == "Балотнік":
        balotnik = card
    if card.name == "Хорт":
        hort = card

balotnik.attack(hort)
print(hort.info(),balotnik.info())
hort.attack(balotnik)
print(hort.info(),balotnik.info())
print(balotnik.is_alive(),hort.is_alive())
