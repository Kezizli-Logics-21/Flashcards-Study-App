from ui.quiz import start_quiz
from services.deck_card_service import add_deck, add_card


def main():
    data = {"decks": [], "cards": []}

    git_deck = add_deck(data, "Git terms")
    english_deck = add_deck(data, "English words")
    add_deck(data, "Empty deck")

    add_card(
        data,
        git_deck["id"],
        "Which command initializes a Git repository?",
        "git init"
    )

    add_card(
        data,
        git_deck["id"],
        "Which command shows repository status?",
        "git status"
    )

    add_card(
        data,
        git_deck["id"],
        "Which command uploads commits?",
        "git push"
    )

    add_card(
        data,
        english_deck["id"],
        "What is the opposite of hot?",
        "cold"
    )

    add_card(
        data,
        english_deck["id"],
        "What is the opposite of big?",
        "small"
    )

    while True:
        print("\n=== FLASHCARDS STUDY APP ===")

        for deck in data["decks"]:
            print(f"{deck['id']}. {deck['name']}")

        print("0. Exit")

        choice = input("Select a deck: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if not choice.isdigit():
            print("Invalid option.")
            continue

        start_quiz(data, int(choice))


if __name__ == "__main__":
    main()
