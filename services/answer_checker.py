def check_answer(user_answer, expected_answer):
    """Return True if the answers match, ignoring spaces at the ends and upper/lower case."""
    if user_answer is None or expected_answer is None:
        return False
    return user_answer.strip().casefold() == expected_answer.strip().casefold()
