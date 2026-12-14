import json
import os

DATA_FILE = "data/data.json"


def load_data(path=DATA_FILE):
    """Load decks and cards from the JSON file. Returns empty data if the file is missing or broken."""
    if not os.path.exists(path):
        return {"decks": [], "cards": []}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"decks": [], "cards": []}
    data.setdefault("decks", [])
    data.setdefault("cards", [])
    return data


def save_data(data, path=DATA_FILE):
    """Save decks and cards to the JSON file."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def next_id(items):
    """Return the next unique id for a list of decks or cards."""
    return max((item["id"] for item in items), default=0) + 1
