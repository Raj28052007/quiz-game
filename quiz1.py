import random

# List of questions
quiz = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. HTML", "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "2 + 2 * 2 = ?",
        "options": ["A. 6", "B. 8", "C. 4", "D. 2"],
        "answer": "A"
    }
     {
        "question": "4 + 4 * 4 = ?",
        "options": ["A. 16", "B. 18", "C. 20", "D. 14"],
        "answer": "C"
    }
     {
        "question": "which planet is known as red planet",
        "options": ["A. mercury", "B. venus", "C. earth", "D. mars"],
        "answer": "D"
    }
]

score = 0

# Shuffle questions
random.shuffle(quiz)

for q in quiz:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

    user = input("Enter your answer (A/B/C/D): ").upper()

    if user == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print(f"\nFinal Score: {score}/{len(quiz)}")
