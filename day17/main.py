from question_module import Ques,QuizBrain
from data import question_data

question_bank=[]
for question in question_data:
    ques=Ques(question["question"], question["correct_answer"])
    # print(ques.question)
    question_bank.append(ques)
print(question_bank)

quiz=QuizBrain(question_bank)
quiz.next_question()
print("you are completed the quiz")
print(f"Your final score id: {quiz.score}/{quiz.question_number}")