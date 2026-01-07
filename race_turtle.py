import turtle
from turtle import Turtle, Screen, color
import random

screen = Screen()
screen.setup(width=500, height=400)


a = Turtle()
a.teleport(-200, 150)
b = Turtle()
b.teleport(-200, 100)
c = Turtle()
c.teleport(-200, 50)
d = Turtle()
d.teleport(-200, 0)
e = Turtle()
e.teleport(-200, -50)
f = Turtle()
f.teleport(-200, -100)

turtles_defs = [
    {"variable": "a", "color": "red"},
    {"variable": "b", "color": "blue"},
    {"variable": "c", "color": "green"},
    {"variable": "d", "color": "yellow"},
    {"variable": "e", "color": "orange"},
    {"variable": "f", "color": "pink"},
]
colors_num = 0
for _ in a, b, c, d, e, f:
    if colors_num < 7:
        defs = turtles_defs[colors_num]
        defs = defs.get("color")
        _.shape("turtle")
        _.color(defs)
        colors_num += 1

""" 215,150 """
any_winner = False

user_bet = screen.textinput(
    title="Make your bet", prompt="Which turtle will win the race? Enter a color:"
)
user_bet = user_bet.lower()
if user_bet not in ["red","blue","green","yellow","orange","pink"]:
    print("Please write a correct color!")
    exit()
def verify_winner(variable,name):
    global any_winner
    global turtles_defs
    if variable.xcor() >= 215.00:
        any_winner=True

        for i, item in enumerate(turtles_defs):
             #   "a"        {'variable':"a","color":"red"}   -> "a"         
            variable_item = item.get("variable")
#                   "a"    é igual "a"
            if variable_item == name:
                defs = turtles_defs[i]
                defs_color = defs.get("color")
                print(f"The winner is {defs_color}")
                if defs_color == user_bet:
                    print("You win!")
                else:
                    print("You lose! Try again...")
        
while any_winner == False:
    a.forward(random.randint(1,10))
    verify_winner(variable=a,name="a")
    b.forward(random.randint(1,10))
    verify_winner(variable=b,name="b")
    c.forward(random.randint(1,10))
    verify_winner(variable=c,name="c")
    d.forward(random.randint(1,10))
    verify_winner(variable=d,name="d")
    e.forward(random.randint(1,10))
    verify_winner(variable=e,name="e")
    f.forward(random.randint(1,10))
    verify_winner(variable=f,name="f")
    

screen.exitonclick()
