import pytest
from deck import make_deck, check_deck
from starter_decks import DECKS

def test_deck_yav_count():
    deck = make_deck(DECKS["Яў"])
    assert len(deck) == 20

def test_deck_nava_count():
    deck = make_deck(DECKS["Нава"])
    assert len(deck) == 20