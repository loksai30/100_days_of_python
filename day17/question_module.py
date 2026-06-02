from operator import truediv


class Ques:
    def __init__(self,q_que,q_ans):
        self.question=q_que
        self.answer=q_ans

class QuizBrain:

    score=0
    def __init__(self,question_bank):
        self.question_list=question_bank
        self.question_number= 0

    def while_still_questions(self):
        if self.question_number < len(self.question_list):
            return True
        else:
            return False

    def next_question(self):
        answer=True

        while self.while_still_questions()  :
            current_question=self.question_number
            self.question_number += 1
            ques = self.question_list[current_question]
            ans=input(f"Q.{self.question_number} {ques.question}?.(True/False)")
            self.check_answer(ans,ques.answer)

    def check_answer(self,ans,question):
        if ans.lower()==question.lower():
            self.score+=1
        else:
            print("wrong answer")
        print(f"your score is: {self.score}/{self.question_number}")



