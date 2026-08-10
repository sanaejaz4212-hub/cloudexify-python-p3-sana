import random
import time
EASY_QUESTIONS = [
    {
        "question": "What is the output of: print(2 ** 3)?",
        "options": {"A": "6", "B": "8", "C": "9", "D": "23"},
        "answer": "B"
    },
    {
        "question": "Which keyword defines a function?",
        "options": {"A": "function", "B": "define", "C": "def", "D": "func"},
        "answer": "C"
    },
    {
        "question": "What data type is: x = [1, 2, 3]?",
        "options": {"A": "tuple", "B": "dict", "C": "string", "D": "list"},
        "answer": "D"
    },
    {
        "question": "How do you get user input?",
        "options": {"A": "get()", "B": "input()", "C": "read()", "D": "scan()"},
        "answer": "B"
    },
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A": "3", "B": "5", "C": "4", "D": "0"},
        "answer": "C"
    },
    {
        "question": "Which function displays output on the screen?",
        "options": {
            "A": "show()",
            "B": "display()",
            "C": "print()",
            "D": "output()"
        },
        "answer": "C"
    },
    {
        "question": "What is the correct file extension for a Python file?",
        "options": {
            "A": ".java",
            "B": ".py",
            "C": ".cpp",
            "D": ".txt"
        },
        "answer": "B"
    },
    {
        "question": "Which symbol is used for multiplication in Python?",
        "options": {
            "A": "x",
            "B": "*",
            "C": "%",
            "D": "+"
        },
        "answer": "B"
    }   
]

HARD_QUESTIONS = [
    {
        "question": "Which statement is used to make decisions in Python?",
        "options": {"A": "if", "B": "loop", "C": "switch", "D": "case"},
        "answer": "A"
    },
    {
        "question": "Which function generates a sequence of numbers?",
        "options": {"A": "list()", "B": "range()", "C": "numbers()", "D": "loop()"},
        "answer": "B"
    },
    {
        "question": "Which data type stores key-value pairs?",
        "options": {"A": "List", "B": "Tuple", "C": "Dictionary", "D": "Set"},
        "answer": "C"
    },
    {
        "question": "Which keyword is used to repeat a block a fixed number of times?",
        "options": {"A": "repeat", "B": "while", "C": "for", "D": "loop"},
        "answer": "C"
    },
    {
        "question": "Which method converts text to uppercase?",
        "options": {"A": ".upper()", "B": ".lower()", "C": ".title()", "D": ".capitalize()"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": {
            "A": "object",
            "B": "class",
            "C": "define",
            "D": "new"
        },
        "answer": "B"
    },
    {
        "question": "Which function converts a string into an integer?",
        "options": {
            "A": "str()",
            "B": "float()",
            "C": "int()",
            "D": "bool()"
        },
        "answer": "C"
    }
]

def ask_question(question_data, q_number, total):
    print(f"\nQuestion {q_number} of {total}")
    print("-" * 40)
    print(question_data["question"])
    print()

    for letter, option in question_data["options"].items():
        print(f"{letter}) {option}")

    print()

    while True:
        start_time = time.time()

        answer = input("Your answer (A/B/C/D): ").strip().upper()

        end_time = time.time()

        if end_time - start_time > 30:
            print("Time's up!")
            return False

        if answer in ["A", "B", "C", "D"]:
            break

        print("Please enter A, B, C, or D only!")

    correct = question_data["answer"]

    if answer == correct:
        print("Correct! Well done!")
        return True
    else:
        correct_text = question_data["options"][correct]
        print(f"Wrong! Correct answer was {correct}) {correct_text}")
        return False

def get_grade(score, total):
    percentage = (score / total) * 100

    if percentage >= 90:
        return "A", "Excellent! Outstanding performance!"
    elif percentage >= 80:
        return "B", "Great job! Very good performance!"
    elif percentage >= 70:
        return "C", "Good. You passed with decent marks."
    elif percentage >= 60:
        return "D", "You passed but need improvement."
    else:
        return "F", "You did not pass. Keep practicing!"


def show_results(score, total):
    percentage = (score / total) * 100
    grade, message = get_grade(score, total)

    print("\n" + "=" * 40)
    print("        QUIZ COMPLETED!")
    print("=" * 40)
    print(f"Score      : {score} / {total}")
    print(f"Percentage : {percentage:.1f}%")
    print(f"Grade      : {grade}")
    print(f"Result     : {message}")
    print("=" * 40)

def load_high_score():
    try:
        with open("highscore.txt", "r") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score):
    current_high = load_high_score()

    if score > current_high:
        with open("highscore.txt", "w") as file:
            file.write(str(score))
        print(f"\n🎉 NEW HIGH SCORE: {score}!")
        return True

    return False

def save_leaderboard(name, score):
    with open("leaderboard.txt", "a") as file:
        file.write(f"{name} - {score}\n")

def play_quiz():
    player_name = input("Enter your name: ").strip()

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Hard")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        questions = EASY_QUESTIONS.copy()
        print("\nEasy Mode Selected!")
    elif choice == "2":
        questions = HARD_QUESTIONS.copy()
        print("\nHard Mode Selected!")
    else:
        print("Invalid choice. Easy Mode Selected!")
        questions = EASY_QUESTIONS.copy()

    random.shuffle(questions)

    game_questions = questions[:5]

    score = 0
    total = len(game_questions)

    high_score = load_high_score()

    print("=" * 45)
    print("   PYTHON QUIZ GAME    ")
    print(f"Welcome, {player_name}!")
    print("=" * 45)
    print(f"Questions : {total}")
    print(f"High Score: {high_score}")
    print("Answer using A, B, C or D")
    print("=" * 45)

    input("\nPress Enter to Start...")

    wrong_answers = []

    for i, question in enumerate(game_questions, start=1):
        if ask_question(question, i, total):
            score += 1
        else:
            wrong_answers.append(question)
    show_results(score, total)

    print("\nCorrect Answers Review")
    print("-" * 40)

    for q in wrong_answers:
        answer = q["answer"]
        print(q["question"])
        print(f"Correct Answer: {answer}) {q['options'][answer]}")
        print()

    save_high_score(score)
    save_leaderboard(player_name, score)

    print("\nLeaderboard")
    print("-" * 30)

    try:
        with open("leaderboard.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No scores yet.")

def main():
    while True:
        play_quiz()

        again = input("\nPlay Again? (yes/no): ").strip().lower()

        if again not in ["yes", "y"]:
            print("\nThank you for playing!")
            break


if __name__ == "__main__":
    main()