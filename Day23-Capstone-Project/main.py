import time
from turtle import Screen

import scoreboard
from player import Player, FINISH_LINE_Y, STARTING_POSITION
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(player.up,"Up")

counter = 0
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    counter += 1
    if counter % 6 == 0:
        car_manager.create_car()

    car_manager.move_cars()

    for car in car_manager.all_cars:
        if player.distance(car) <= 20:
            game_is_on = False
            scoreboard.game_over()
            screen.update()
            time.sleep(2)
            screen.bye()


    if player.ycor() > FINISH_LINE_Y:
        player.goto(STARTING_POSITION)
        car_manager.max_speed()
        scoreboard.update_scoreboard()