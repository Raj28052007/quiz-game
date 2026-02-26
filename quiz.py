Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import random
... 
... # List of questions
... quiz = [
...     {
...         "question": "What is the capital of India?",
...         "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
...         "answer": "B"
...     },
...     {
...         "question": "Which language is used for web apps?",
...         "options": ["A. Python", "B. Java", "C. HTML", "D. All of the above"],
...         "answer": "D"
...     },
...     {
...         "question": "2 + 2 * 2 = ?",
...         "options": ["A. 6", "B. 8", "C. 4", "D. 2"],
...         "answer": "A"
...     }
... ]
... 
... score = 0
... 
... # Shuffle questions
... random.shuffle(quiz)
... 
... for q in quiz:
...     print("\n" + q["question"])
...     for option in q["options"]:
...         print(option)
... 
...     user = input("Enter your answer (A/B/C/D): ").upper()
... 
...     if user == q["answer"]:
...         print("Correct!")
...         score += 1
...     else:
...         print("Wrong!")
... 
