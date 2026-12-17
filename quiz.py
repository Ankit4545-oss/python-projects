questions = [
    {"question" : "What is the Financial capital of India? " ,
     "options" : ["A. Delhi","B. Mumbai","C. Kolkata","D. Chennai"],
     "answer" : "B"},
    {"question": "Whats the speciallity of python?",
     "options": ["A. Vast number of libraries","B. Easy syntax", "C. Easy to learn","D. Web development"],
     "answer": "A"},
    {"question" : "Whats the national animal of Austraillia?",
     "options": ["A. Ostrich","B. Tiger","C. Wolf", "D. Kangaroo"],
     "answer": "D"}
]

score = 0
total = len(questions)
print("-----Python Quiz-----")
print("Choose The correct option(A/B/C/D)")
print("--------------------------------------")
for i , q in enumerate(questions,1):
    print(f"\nQ{i}.{q['question']}")
    for option in q['options']:
        print(option)
    user_ans = input("Enter your answer : ").strip().upper()
    if user_ans == q['answer']:
        score += 1
    else:
        print(f"Wrong option buddy, correct answer is {q['answer']}\n ")
print("-----Quiz Completed-----")
print(f"Your scroe : {score} out of {total}")