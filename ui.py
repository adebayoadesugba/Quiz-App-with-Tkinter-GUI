THEME_COLOR = "#375362"
Celadon = "#375362"
from tkinter import *
from quiz_brain import QuizBrain



class QuizInterface:
    def __init__(self,quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Computer Quiz")
        self.window.config(padx=30, pady=50, bg=Celadon)
        
        self.score_board = Label(text=f"Score:", bg=Celadon, fg="white", font=("Arial", 15, "normal"))
        self.score_board.grid(column=1, row=0)

        self.canvas = Canvas(width=400, height=300, highlightthickness=0, bg="white")
        self.question_text = self.canvas.create_text(200, 150, text="Quiz Time", fill="black", font=("Arial", 15, "italic"), width=380)
        self.canvas.grid(column=0, row=1, columnspan=2, pady=30)
        



        self.cross_image = PhotoImage(file="images/false.png")
        self.unknown_button = Button(image=self.cross_image, highlightthickness=0, command=self.wrong_answer)
        self.unknown_button.grid(row=2, column=0)
        

        self.check_image = PhotoImage(file="images/true.png")
        self.known_button = Button(image=self.check_image, highlightthickness=0, command=self.right_answer)
        self.known_button.grid(row=2, column=1)

        self.get_next_question()
        self.window.mainloop()



    def get_next_question(self):
        self.canvas.config(bg= "white")
        if self.quiz.still_has_questions():
            self.score_board.config(text=f"Score:{self.quiz.score}/{self.quiz.question_number + 1}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text =q_text)
        else:
            self.canvas.itemconfig(self.question_text, text ="You have reach the end of the quiz")
            self.unknown_button.config(state="disabled")
            self.known_button.config(state="disabled")


    def right_answer(self):
        
        self.feed_back(self.quiz.check_answer("True"))


    def wrong_answer(self):
        self.feed_back(self.quiz.check_answer("False"))


    def feed_back(self, is_right):

        if is_right:
            self.canvas.config(bg= "green")
        else:
            self.canvas.config(bg= "red")
        self.window.after(1000, self.get_next_question)
