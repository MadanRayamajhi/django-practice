def calculate_average(numbers):
    if not numbers:
        raise ValueError("Numbers list cannot be empty.")

    return sum(numbers) / len(numbers)


def is_passing_score(score, pass_mark=40):
    return score >= pass_mark