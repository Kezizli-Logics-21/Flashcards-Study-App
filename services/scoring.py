def calculate_score(correct, total):
    """Return the quiz result as a dict: correct, total and percentage (0-100)."""
    if correct < 0 or total < 0 or correct > total:
        raise ValueError("Invalid score: correct must be between 0 and total.")
    percentage = 0.0 if total == 0 else round(correct / total * 100, 1)
    return {"correct": correct, "total": total, "percentage": percentage}
