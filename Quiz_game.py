question = ("How many elements in periodic table?: ",
            "Which animal lays the largest eggs? ",
            "How many bones are in the human body?: ",
            "Which planet in the solar system is the hottest?: ",
            "what is the abundant gas in th earth atmosphere?: ",
            "What is the name of our galaxy?:")
options = (("A. 116", "B. 278", "C. 118", "D. 167"),
          ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
          ("A. 206", "B. 278", "C. 188", "D. 209"), #2
          ("A. Mercury", "B. Venus", "C. Earth", "D. Mars"),
          ("A. Hydrogen", "B. Oxygen", "C. Nitrogen", "D. Carbon"),
           ( "A. Prostar", "B. Milkway", "C. Andromida", "D. M18"))
answer = ("C","D", "A", "A","B","B")
guess = []
scor = 0
question_num = 0
for ques in question:
    print(ques)
    for op in options[question_num]:
        print(op)
    gues = input("Enter your answer: ").upper()
    guess.append(gues)
    if gues == answer[question_num]:
        scor += 1

    else:
        print("Wrong Answer")
        print("Correct Answer is: " ,answer[question_num])
    question_num += 1

print("----------------------------")
print("-----------RESULT-----------")
print("----------------------------")
print("Correct Answer: ", end="")
for ans in answer:
    print(ans, end=" ")
print()
print("Your Guesses: ", end= "")
for gues in guess:
    print( gues, end=" ")
print()
Total_mark = len(question) * 1.5
Your_scor = scor * 1.5
print()
print(f"Your scored: {Your_scor} Out of {Total_mark}")



