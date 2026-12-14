from services.answer_checker import check_answer
from services.scoring import calculate_score
from services.deck_card_service import get_cards


def start_quiz(data, deck_id):
    # Find the selected deck
    deck = next(
        (d for d in data["decks"] if d["id"] == deck_id),
        None
    )

    if deck is None:
        print("Deck not found.")
        return

    # Get cards from the selected deck
    cards = get_cards(data, deck_id)

    if not cards:
        print("This deck has no cards.")
        print("Please add flashcards first.")
        return

    total = len(cards)

    while True:
        correct = 0

        print("\n==========================")
        print(f"Quiz: {deck['name']}")
        print("==========================")

        for number, card in enumerate(cards, start=1):
            print(f"\nQuestion {number}/{total}")
            print(card["question"])

            user_answer = input("Your answer: ")

            if check_answer(user_answer, card["answer"]):
                correct += 1
                print("Correct!")
            else:
                print("Wrong!")
                print(f"Expected answer: {card['answer']}")

        # Calculate the final score
        score = calculate_score(correct, total)

        print("\n==========================")
        print("       FINAL SCORE")
        print("==========================")

        print(f"Correct answers: {score['correct']}")
        print(f"Total questions: {score['total']}")
        print(f"Wrong answers: {total - correct}")
        print(f"Percentage: {score['percentage']:.1f}%")

        # Retry or return to decks
        while True:
            print("\n1. Retry quiz")
            print("2. Return to decks")

            choice = input("Choose an option: ").strip()

            if choice in ("1", "2"):
                break

            print("Invalid option. Please enter 1 or 2.")

        if choice == "2":
            print("Returning to decks...")
            return
