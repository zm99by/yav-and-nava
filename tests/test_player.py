from player import Player
from models import Creature, Spell
import pytest

def test_first_turn_gives_one_mana():
    vova = Player("Вова", "Яў")
    vova.start_turn()
    assert vova.mana == 1

def test_first_turn_gives_ten_mana():
    vova = Player("Вова", "Яў")
    for i in range (12):
        vova.start_turn()
    assert vova.mana == 10

def test_playing_creature_puts_it_on_board():

    foo = Creature(name="foo", legend=False, faction="Нава", kind="дух", cost=2, atk=2, hp=2, text="foo", lore="bar", in_deck=True)
    nine = Player("Ніна", "Нава")
    nine.hand.append(foo)
    nine.mana = 3
    nine.play_card(foo)
    assert nine.mana == 1
    assert len(nine.hand) == 0
    assert len(nine.board) == 1

def test_playing_spell():
    bar = Spell(name="bar", legend=False, faction="Нава", cost=2, text="foo", lore="bar", in_deck=True)
    nine = Player("Ніна", "Нава")
    nine.hand.append(bar)
    nine.mana = 3
    nine.play_card(bar)
    assert nine.mana == 1
    assert len(nine.hand) == 0
    assert len(nine.board) == 0

def test_playing_creature_stays_in_hand_low_mana():

    foo = Creature(name="foo", legend=False, faction="Нава", kind="дух", cost=2, atk=2, hp=2, text="foo", lore="bar", in_deck=True)
    nine = Player("Ніна", "Нава")
    nine.hand.append(foo)
    nine.mana = 1
    nine.play_card(foo)
    assert nine.mana == 1
    assert len(nine.hand) == 1
    assert len(nine.board) == 0

def test_playing_creature_stays_in_hand_full_board():

    foo = Creature(name="foo", legend=False, faction="Нава", kind="дух", cost=2, atk=2, hp=2, text="foo", lore="bar", in_deck=True)
    nine = Player("Ніна", "Нава")
    nine.hand.append(foo)
    nine.mana = 2
    for i in range(6):
        nine.board.append(foo)
    nine.play_card(foo)
    assert nine.mana == 2
    assert len(nine.hand) == 1
    assert len(nine.board) == 6


def test_playing_if_card_not_in_hand():
    foo = Creature(name="foo", legend=False, faction="Нава", kind="дух", cost=2, atk=2, hp=2, text="foo", lore="bar", in_deck=True)
    nine = Player("Ніна", "Нава")
    nine.mana = 3
    nine.play_card(foo)
    assert nine.mana == 3
    assert len(nine.hand) == 0
    assert len(nine.board) == 0

def test_unknown_faction():
    with pytest.raises(ValueError, match="няма такой фракцыі"):
        nine = Player("Ніна", "Нава2")
