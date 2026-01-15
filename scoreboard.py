from turtle import Turtle
FONT = ("Courier", 20, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.score_level = 0
        self.level_board()

    def level_board(self):
        self.goto(-240, 260)
        self.write(arg=f"Level: {self.score_level}", align="center", font=FONT)

    def increase_score(self):
        self.clear()
        self.level_board()

    def final_text(self):
        self.goto(0, 0)
        self.write(arg=f"GAME OVER! Your current level was: {self.score_level}", align="center", font=FONT)

