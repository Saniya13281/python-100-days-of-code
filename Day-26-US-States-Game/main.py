import turtle
import pandas as pd

screen = turtle.Screen()
timmy = turtle.Turtle()
state_count = []
image = "blank_states_img.gif"
screen.title(f"US Quiz Game")
screen.addshape(image)
turtle.shape(image)

data = pd.read_csv("50_states.csv")
while len(state_count) < 50:
    answer_state = screen.textinput(title=f"Guess the State {len(state_count)}/50",prompt="What's another state's name?").title()#actually stores answer in string
    guessed_state = data["state"].isin([answer_state]) #It gives answer in boolean data type
    if answer_state in data["state"].values :
        if answer_state not in state_count:
            state_count.append(answer_state)
            correct_ans = data[data["state"] == answer_state]
            x = correct_ans["x"].values[0]
            y = correct_ans["y"].values[0]
            timmy.penup()
            timmy.hideturtle()
            timmy.goto(x,y)
            timmy.write(answer_state)



























# def get_mouse_click_coor(x, y):
#     print(x, y)
#
# turtle.onscreenclick(get_mouse_click_coor)
#
# turtle.mainloop()#alternative way of keeping screen open even code is finished
#


