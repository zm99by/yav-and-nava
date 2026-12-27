import pytest
from deck import make_deck, check_deck
from starter_decks import DECKS

def test_deck_yav_count():
    deck = make_deck(DECKS["Яў"])
    assert len(deck) == 20

def test_deck_nava_count():
    deck = make_deck(DECKS["Нава"])
    assert len(deck) == 20

def test_small_deck_is_rejected():
    with pytest.raises(ValueError):
        check_deck({"Хорт": 2}, "Яў")

def test_too_many_copies():
    with pytest.raises(ValueError):
        check_deck({"Хорт": 20}, "Яў")

def test_unknown_card():
    with pytest.raises(ValueError, match="няма такой карты"):
        check_deck({"Хортт": 20}, "Яў")

def test_other_faction_is_rejected():
    with pytest.raises(ValueError, match="нельга класці ў калоду іншай фракцыі"):
            check_deck(DECKS["Нава"], "Яў")

def test_card_is_legend():
    with pytest.raises(ValueError, match="Заклятая можа быць толькi 1 Цмок"):
            check_deck({"Цмок": 2, "Хорт": 18}, "Яў")

def test_same_cards_every_game():
    first = make_deck(DECKS["Яў"])
    second = make_deck(DECKS["Яў"])
    first_names = []
    for ithem in first:
        first_names.append(ithem.name)
    second_names = []
    for ithem in second:
            second_names.append(ithem.name)
    assert sorted(first_names) == sorted(second_names)