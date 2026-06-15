def run_quiz(questions):
    score = 0

    for q in questions:
        print("\n" + q["question"])

        for i, option in enumerate(q["options"]):
            print(f"{i + 1}, {option}")

        choice = int(input("Enter your answer (number): "))
    
        selected = q["options"][choice - 1]

        if selected == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong! The correct answer was: ", q["answer"])

    print("\nQuiz finished!")
    print(f"Your score: {score}/{len(questions)}")

questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["1", "2", "3", "4"],
        "answer": "4"
    },
    {
     "question": "Capital of France?",
    "options": ["Berlin", "Paris", "Rome", "Madrid"],
    "answer": "Paris"   
    },
    {
     "question": "CWhich language are we learning?",
    "options": ["Python", "Java", "C++", "JavaScript"],
    "answer": "Python" 
    }
]
run_quiz(questions)