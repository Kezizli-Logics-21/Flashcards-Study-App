from ui.quiz import start_quiz
from services.deck_card_service import (
    add_deck,
    delete_deck,
    get_cards,
    add_card,
    edit_card,
    delete_card,
)
# Eğer storage/storage.py içinde load_data ve save_data varsa açabilirsin:
# from storage.storage import load_data, save_data


def seed_sample_data(data):
    if data["decks"]:
        return

    git_deck = add_deck(data, "Git terms")
    english_deck = add_deck(data, "English words")
    add_deck(data, "Empty deck")

    add_card(data, git_deck["id"], "Which command initializes a Git repository?", "git init")
    add_card(data, git_deck["id"], "Which command shows repository status?", "git status")
    add_card(data, git_deck["id"], "Which command uploads commits?", "git push")
    add_card(data, english_deck["id"], "What is the opposite of hot?", "cold")
    add_card(data, english_deck["id"], "What is the opposite of big?", "small")


def print_decks(data):
    if not data["decks"]:
        print("No decks available.")
        return
    for deck in data["decks"]:
        card_count = len(get_cards(data, deck["id"]))
        print(f"{deck['id']}. {deck['name']} ({card_count} cards)")


def manage_cards(data):
    print_decks(data)
    raw_id = input("Enter deck ID to manage cards: ").strip()
    if not raw_id.isdigit():
        print("Invalid deck ID.")
        return

    deck_id = int(raw_id)
    deck = next((d for d in data["decks"] if d["id"] == deck_id), None)
    if not deck:
        print("Deck not found.")
        return

    while True:
        cards = get_cards(data, deck_id)
        print(f"\n--- Cards in '{deck['name']}' ---")
        if not cards:
            print("No cards in this deck.")
        else:
            for c in cards:
                print(f"ID {c['id']} | Q: {c['question']} | A: {c['answer']}")

        print("\n1. Add card")
        print("2. Edit card")
        print("3. Delete card")
        print("0. Back")
        sub = input("Choose an option: ").strip()

        try:
            if sub == "1":
                q = input("Question: ")
                a = input("Answer: ")
                add_card(data, deck_id, q, a)
                print("Card added.")
            elif sub == "2":
                cid = input("Card ID to edit: ").strip()
                if not cid.isdigit():
                    print("Invalid card ID.")
                    continue
                q = input("New question: ")
                a = input("New answer: ")
                edit_card(data, int(cid), q, a)
                print("Card updated.")
            elif sub == "3":
                cid = input("Card ID to delete: ").strip()
                if not cid.isdigit():
                    print("Invalid card ID.")
                    continue
                if delete_card(data, int(cid)):
                    print("Card deleted.")
                else:
                    print("Card not found.")
            elif sub == "0":
                break
            else:
                print("Invalid option.")
        except ValueError as e:
            print(f"Warning: {e}")


def main():
    # data = load_data()
    data = {"decks": [], "cards": []}
    seed_sample_data(data)

    while True:
        print("\n=== FLASHCARDS STUDY APP ===")
        print("1. List decks")
        print("2. Create deck")
        print("3. Delete deck")
        print("4. Manage cards (Add / Edit / Delete)")
        print("5. Start quiz")
        print("0. Exit")

        choice = input("Select an option: ").strip()

        try:
            if choice == "0":
                # save_data(data)
                print("Goodbye!")
                break
            elif choice == "1":
                print_decks(data)
            elif choice == "2":
                name = input("New deck name: ")
                deck = add_deck(data, name)
                print(f"Created deck '{deck['name']}' (ID: {deck['id']}).")
            elif choice == "3":
                print_decks(data)
                raw_id = input("Deck ID to delete: ").strip()
                if not raw_id.isdigit():
                    print("Invalid deck ID.")
                    continue
                if delete_deck(data, int(raw_id)):
                    print("Deck deleted.")
                else:
                    print("Deck not found.")
            elif choice == "4":
                manage_cards(data)
            elif choice == "5":
                print_decks(data)
                raw_id = input("Select deck ID for quiz: ").strip()
                if not raw_id.isdigit():
                    print("Invalid deck ID.")
                    continue
                start_quiz(data, int(raw_id))
            else:
                print("Invalid option.")
        except ValueError as e:
            print(f"Warning: {e}")


if __name__ == "__main__":
    main()