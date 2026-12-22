from datetime import date

# Prompt the user for input
def get_user_input():
    """Prompt the user for a guess and feedback."""
    guess = input("Enter your guess (e.g., 'apple'): ").strip().lower()

    while True:
        feedback = input("Enter the feedback (e.g., 'GBBBB'): ").strip().upper()
        if len(feedback) == 5 and all(c in 'GBY' for c in feedback):
            break
        print("Invalid feedback format. Use 'G', 'B', 'Y' only and ensure it's 5 characters long.")

    return guess, feedback

# helpers.py
def generate_wordle_result_string(history):
    """
    Generate the Wordle-style result string from the guess history.

    :param history: A list of dictionaries, each containing 'guess' and 'feedback'.
                    Feedback follows the pattern: 'GBBBB' (G = Green, B = Gray, Y = Yellow).
    :return: A formatted string representing the Wordle-style result and emoji grid.
    """
    result = []
    for entry in history:
        feedback = entry["feedback"]  # Feedback in 'GBY' format
        row = ""
        for char in feedback:
            if char == "G":  # Green (correct letter & position)
                row += "🟩"
            elif char == "Y":  # Yellow (correct letter but wrong position)
                row += "🟨"
            elif char == "B":  # Gray (incorrect letter)
                row += "⬛"
        result.append(row)  # Appends the emoji row

    # Guess count
    guess_count = len(history)

    # Construct and return the final formatted string
    return f"Wordle {calculate_wordle_day():,} {guess_count}/6*\n\n" + "\n".join(result)


def calculate_wordle_day():
    """
    Calculate the Wordle day number based on the official start date (June 19, 2021).

    :return: An integer representing the day number of Wordle.
    """
    start_date = date(2021, 6, 19)
    today = date.today()
    return (today - start_date).days
