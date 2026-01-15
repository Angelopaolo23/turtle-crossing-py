from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]

class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.x_cor = 300
        self.list_of_cards = []
        self.STARTING_MOVE_DISTANCE = 5
        self.MOVE_INCREMENT = 10

    def new_car(self):
        new_car = Turtle(shape="square")
        new_car.setheading(180)
        new_car.penup()
        new_car.turtlesize(stretch_wid=1, stretch_len=2)
        new_car.color(random.choice(COLORS))
        starting_y_cor = random.randint(-250, 250)
        new_car.goto(self.x_cor, starting_y_cor)
        self.list_of_cards.append(new_car)

    def moving_cars(self, score_level):
        for car in self.list_of_cards:
            if score_level == 0:
                car.forward(self.STARTING_MOVE_DISTANCE)
            # INCREASES THE MOVE DISTANCE WHEN THE TOP IS REACHED
            if score_level > 0:
                car.forward(self.MOVE_INCREMENT)


