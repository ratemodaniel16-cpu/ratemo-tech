
import random

print("=" * 45)
print("          RATEMO TECH QUIZ GAME")
print("=" * 45)

questions = [
    {
        "question": "Which language is used to create Python programs?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "What is the output of 5 + 3?",
        "options": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "answer": "C"
    },
    {
        "question": "Which keyword creates a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Boolean", "C. Integer", "D. Float"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. show()", "D. display()"],
        "answer": "B"
    },
    {
        "question": "What does len() do?",
        "options": [
            "A. Deletes data",
            "B. Counts items",
            "C. Prints text",
            "D. Creates a loop"
        ],
        "answer": "B"
    },
    {
        "question": "Which loop repeats while a condition is true?",
        "options": ["A. for", "B. if", "C. while", "D. switch"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for multiplication?",
        "options": ["A. +", "B. /", "C. -", "D. *"],
        "answer": "D"
    },
    {
        "question": "Which collection stores key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Dictionary", "D. Set"],
        "answer": "C"
    }
]


def start_quiz():
    score = 0
    total = len(questions)

    random.shuffle(questions)

    print("\nThe quiz is starting!")
    print(f"You have {total} questions.")
    print("Choose A, B, C or D.\n")

    for number, question in enumerate(questions, start=1):

        print("-" * 45)
        print(f"QUESTION {number}/{total}")
        print(question["question"])

        for option in question["options"]:
            print(option)

        while True:
            answer = input("\nYour answer: ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Invalid choice. Enter A, B, C or D.")

        if answer == question["answer"]:
            print("Correct! Well done.")
            score += 1
        else:
            print(
                f"Incorrect! The correct answer is "
                f"{question['answer']}."
            )

    percentage = (score / total) * 100

    print("\n" + "=" * 45)
    print("             QUIZ RESULTS")
    print("=" * 45)

    print(f"Total Questions: {total}")
    print(f"Correct Answers: {score}")
    print(f"Wrong Answers: {total - score}")
    print(f"Final Score: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent performance!")
    elif percentage >= 60:
        print("Good work! Keep improving.")
    elif percentage >= 40:
        print("Fair attempt. More practice will help.")
    else:
        print("Keep learning. You can improve!")

    print("=" * 45)


while True:
    print("\nMAIN MENU")
    print("1. Start Quiz")
    print("2. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        start_quiz()

    elif choice == "2":
        print("\nThank you for playing Ratemo Tech Quiz!")
        break

    else:
        print("Invalid option. Try again.")
