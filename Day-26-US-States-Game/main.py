import turtle
import pandas as pd

screen = turtle.Screen()
image = "blank_states_img.gif"
screen.title("US Quiz Game")
screen.addshape(image)
turtle.shape(image)

data = pd.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_state=[]

while len(guessed_state) < 50:
    answer_state = screen.textinput(title=f"Guess the State {len(guessed_state)}/50",prompt="What's the another state").title()
    if answer_state == "Exit":
        missing_states = [] #missed_answers = list(set(all_states) - set(guessed_state))
        for state in all_states:
            if state not in guessed_state:
                missing_states.append(state)
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("learn_this_states.csv")
        break
    if answer_state in all_states :
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.penup()
        t.hideturtle()
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state)





























# def get_mouse_click_coor(x, y):
#     print(x, y)
#
# turtle.onscreenclick(get_mouse_click_coor)
#
# turtle.mainloop()#alternative way of keeping screen open even code is finished
#


