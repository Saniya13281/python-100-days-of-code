from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.all_cars=[]
        self.speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        car = Turtle()
        car.shape("square")
        car.shapesize(stretch_wid=1, stretch_len=2, outline=None)
        car.penup()
        random_y = random.randint(-200,200)
        car.goto(290,random_y)
        car.setheading(180)
        color=random.choice(COLORS)
        car.color(color)
        self.all_cars.append(car)

    def move_cars(self):
        for car in self.all_cars:
            new_x = car.xcor() - self.speed
            car.goto(new_x,car.ycor())

    def max_speed(self):
        self.speed = self.speed + MOVE_INCREMENT




