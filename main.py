import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

turtle_player = Player()
scoreboard = Scoreboard()
car = CarManager()

screen.listen()
screen.onkey(fun=turtle_player.move, key="Up")

cycles = 0
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    # IF TURTLE REACHES THE TOP
    if turtle_player.ycor() >= 280:
        turtle_player.reset_position()
        scoreboard.score_level += 1
        scoreboard.increase_score()
    # BY EVERY 6 CYCLES CREATES A NEW CAR
    cycles += 1
    if cycles % 6 == 0:
        car.new_car()
    #  INITIAL CARS MOVEMENT AND INCREASED CARS MOVEMENT
    car.moving_cars(score_level=scoreboard.score_level)
    # DETECT COLLISION WITH A CAR
    for car_object in car.list_of_cards:
        if turtle_player.distance(car_object) <= 30 and (turtle_player.ycor() - 10) < (car_object.ycor() + 10):
            scoreboard.final_text()
            game_is_on = False





screen.exitonclick()