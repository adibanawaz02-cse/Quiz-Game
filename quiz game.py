import random
questions = [
    {"question": "In which year was Python created?",
     "options": ["A. 1989", "B. 1991", "C. 1995", "D. 2000"],
     "answer": "B"},
    {"question": "What is the full form of HTML?",
     "options": ["A. Hyper Text Makeup Language", "B. High Text Markup Language", "C. Hyper Text Markup Language", "D. None"],
     "answer": "C"},
    {"question": "What is the starting index of a list in Python?",
     "options": ["A. 1", "B. -1", "C. 0", "D. 2"],
     "answer": "C"},
    {"question": "Which loop does not exist in Python?",
     "options": ["A. for", "B. while", "C. do-while", "D. nested"],
     "answer": "C"},
    {"question": "Which symbol is used for comments in Python?",
     "options": ["A. //", "B. /* */", "C. #", "D. --"],
     "answer": "C"},
    {"question": "What is the full form of CSS?",
     "options": ["A. Computer Style Sheets", "B. Cascading Style Sheets", "C. Creative Style Sheets", "D. Colorful Style Sheets"],
     "answer": "B"},
    {"question": "How do you write the print function in Python?",
     "options": ["A. print[]", "B. Print()", "C. echo()", "D. print()"],
     "answer": "D"},
    {"question": "What is the full form of RAM?",
     "options": ["A. Random Access Memory", "B. Read Access Memory", "C. Random Actual Memory", "D. Read Actual Memory"],
     "answer": "A"},
    {"question": "What does binary 10 represent?",
     "options": ["A. 1", "B. 2", "C. 3", "D. 4"],
     "answer": "B"},
    {"question": "What does the 'O' in OOP stand for?",
     "options": ["A. Optional", "B. Object", "C. Operator", "D. Output"],
     "answer": "B"}
]
def play_quiz():
    print("=" * 45)
    print("WELCOME TO QUIZ GAME")
    print("=" * 45)
    name = input("Enter your name: ")
    print(f"\nHello {name}! The quiz is starting...\n")
    score = 0
    random.shuffle(questions)
    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['question']}")
        for option in q['options']:
            print(option)
        while True:
            answer = input("Enter your answer (A/B/C/D): ").strip().upper()
            if answer in ["A", "B", "C", "D"]:
                break
            print("Enter only A, B, C or D!")
        if answer == q["answer"]:
            print("Correct Answer!\n")
            score += 1
        else:
            print(f"Wrong Answer! Correct answer is {q['answer']}\n")
    print("=" * 45)
    print(f"Quiz Completed! Results for {name}")
    print("=" * 45)
    print(f"Total Questions : {len(questions)}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers : {len(questions) - score}")
    print(f"Score : {score}/{len(questions)}")
    percentage = (score / len(questions)) * 100
    print(f"Percentage : {percentage:.1f}%")
    if percentage == 100:
        print("Perfect Score! You are a Champion!")
    elif percentage >= 80:
        print("Excellent Work!") 
        print(
        )
    elif percentage >= 60:
        print("Good Job! Keep Practicing.")
    elif percentage >= 40:
        print("You Passed! Keep Improving.")
    else:
        print("Better Luck Next Time!")
while True:
    play_quiz()
    again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        print("Thank you for playing!")
        break

    