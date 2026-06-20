from turtle import Turtle, Screen

import main

screen = Screen()
turtle = Turtle()

screen.setup(width=800, height=600)
screen.title("Ping Pong Game")
screen.bgcolor("black")
turtle.shape("square")
turtle.color("white")
turtle.shapesize(stretch_wid=5, stretch_len=1)
turtle.penup()
turtle.setposition(350, 0)


def up():
    turtle.setheading(90)


def down():
    turtle.setheading(270)

screen.listen()
screen.onkey(up, "Up")
screen.onkey(down, "Down")




screen.exitonclick()