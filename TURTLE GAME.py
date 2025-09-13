from turtle import Turtle, Screen
import random

screen= Screen()
colors = ['Violet','Indigo','Blue','Green','Yellow','Orange','Red','Cyan','Magenta','Pink','Purple','white']

screen.setup(width=1000,height=1000)
user_bet=screen.textinput(title='Who will win the race? Violet,Indigo,Blue,Green,Yellow,Orange,Red,Cyan,Magenta,Pink,Purple,white',prompt= 'Enter a color:')
print(user_bet)

screen.title("Welcome To Turtle Racing Game")
screen.bgcolor("Black")
j=-300
turtles_list = []

for x in colors:
    new_t = Turtle()
    new_t.shape("turtle")
    new_t.color(x)
    new_t.up()
    new_t.goto(-400,j)
    j+=50
    new_t.speed("fastest")
    turtles_list.append(new_t)

if user_bet:
    race_on = True

while race_on:
    for each in turtles_list:
        each.fd(random.randint(0,10))
        if each.xcor()>=400:
            race_on=False
            if user_bet==each:
                print("You won")
            else:
                color = turtles_list.index(each)
                winner = colors[color]
                print(winner,"won the race, you lose")



screen.exitonclick()



