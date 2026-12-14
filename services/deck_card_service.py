from storage.storage import next_id


def _clean(text, field):
    """Trim the text and reject it if it is empty."""
    if text is None or not text.strip():
        raise ValueError(f"{field} cannot be empty.")
    return text.strip()


def add_deck(data, name):
    name = _clean(name, "Deck name")
    deck = {"id": next_id(data["decks"]), "name": name}
    data["decks"].append(deck)
    return deck


def delete_deck(data, deck_id):
    """Delete a deck and all its cards. Returns True if the deck existed."""
    before = len(data["decks"])
    data["decks"] = [d for d in data["decks"] if d["id"] != deck_id]
    data["cards"] = [c for c in data["cards"] if c["deckId"] != deck_id]
    return len(data["decks"]) < before


def get_cards(data, deck_id):
    return [c for c in data["cards"] if c["deckId"] == deck_id]


def add_card(data, deck_id, question, answer):
    if not any(d["id"] == deck_id for d in data["decks"]):
        raise ValueError("Deck does not exist.")
    question = _clean(question, "Question")
    answer = _clean(answer, "Answer")
    card = {"id": next_id(data["cards"]), "deckId": deck_id,
            "question": question, "answer": answer}
    data["cards"].append(card)
    return card


def edit_card(data, card_id, question, answer):
    question = _clean(question, "Question")
    answer = _clean(answer, "Answer")
    for card in data["cards"]:
        if card["id"] == card_id:
            card["question"] = question
            card["answer"] = answer
            return card
    raise ValueError("Card does not exist.")


def delete_card(data, card_id):
    """Delete a card. Returns True if the card existed."""
    before = len(data["cards"])
    data["cards"] = [c for c in data["cards"] if c["id"] != card_id]
    return len(data["cards"]) < before
