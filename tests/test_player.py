from player import Player

def test_first_turn_gives_one_mana():
    vova = Player("Вова", "Яў")
    vova.start_turn()
    assert vova.mana == 1

def test_first_turn_gives_ten_mana():
    vova = Player("Вова", "Яў")
    for i in range (12):
        vova.start_turn()
    assert vova.mana == 10