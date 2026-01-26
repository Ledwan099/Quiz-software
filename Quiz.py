# Quiz lists

quiz_questions = []
answer_options = []
correct_answers = []

score = 0


# Add questions

print("Do you want to add a new question to the quiz? Yes/No" )
player_choice = input().lower() # Lower method used to conver player input to lowercase so program accepts both

while player_choice == "yes":

    question = input("Enter the question: ")
    options = input("Enter answer options (A, B, C, D) for example A) -option- B) -option- C) -option- D) -option-: ") # Keeps confusion away by explaining
    correct = input("Enter the correct answer (A/B/C/D): ")

    quiz_questions.append(question) # Append allows me to add to the list of quiz lists above this section Questions, Options, Answers
    answer_options.append(options)
    correct_answers.append(correct)

    print("Do you want to add a new question? Yes or No")
    player_choice = input()

# Questions bank with answers and options, Original number of questions is 10 but player can add more

quiz_questions.append("What is the square root of 49")
answer_options.append("A) 7  B) 4  C) 5  D) 6")
correct_answers.append("A") # Append here is allowing me to store the correct answer for the player input

quiz_questions.append("What is the capital of the Poland?")
answer_options.append("A) London  B) Paris  C) Warsaw  D) Tokyo")
correct_answers.append("C")

quiz_questions.append("Which is a programming language?")
answer_options.append("A) Python  B) Word  C) English  D) PC")
correct_answers.append("A")

quiz_questions.append("What is the fastest land animal?")
answer_options.append("A) Elephant  B) Tiger  C) Cheetah  D) Giraffe")
correct_answers.append("C")

quiz_questions.append("What is 5 x 5?")
answer_options.append("A) 20  B) 25  C) 30  D) 10")
correct_answers.append("B")

quiz_questions.append("What year did the titanic sink?")
answer_options.append("A) 1912  B) 1940  C) 1900  D) 1919")
correct_answers.append("A")

quiz_questions.append("What is 10 ÷ 2?")
answer_options.append("A) 2  B) 4  C) 10  D) 5")
correct_answers.append("D")

quiz_questions.append("What year was iphone released?")
answer_options.append("A) 2013  B) 2000  C) 2007  D) 2010")
correct_answers.append("C")

quiz_questions.append("Which symbol is used for comments in Python?")
answer_options.append("A) /  B) +  C) #  D) *")
correct_answers.append("C")

quiz_questions.append("How many planets is there in our solar system?")
answer_options.append("A) 9  B) 8  C) 7  D) 6")
correct_answers.append("B")

# Quiz starts, Questions are displayed with options

for i in range(len(quiz_questions)):
                                   #I use len here so that it pulls the 10 questions in the container and runs the loop
    print("\n" + quiz_questions[i])
    print(answer_options[i])

    player_answer = input("Enter your answer (A/B/C/D): ").upper() # Converts players input to uppercase so it can process valid input

    while player_answer not in ["A","B","C","D"]: # While loop used so that only ABCD can be inputted or else you will be asked to try again
        print("Please enter a valid option, A/B/C/D")
        player_answer = input("Enter your answer (A/B/C/D): ").upper() # upper here allows the input to turn to uppercase so its acceptable

    if player_answer == correct_answers[i]:
        score = score + 1


print("\nYour final score is:", score, "Thank you for taking part.")
# Quiz ends here and is fully functional, everything works.


