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


