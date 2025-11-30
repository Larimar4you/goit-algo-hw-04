from turtle import Turtle, Screen


def koch_line(turtle, length, level):
    if level == 0:
        turtle.pencolor("DeepSkyBlue4")
        turtle.forward(length)
    else:
        length /= 3
        koch_line(turtle, length, level - 1)
        turtle.left(60)
        koch_line(turtle, length, level - 1)
        turtle.right(120)
        koch_line(turtle, length, level - 1)
        turtle.left(60)
        koch_line(turtle, length, level - 1)


def koch_snowflake(turtle, length, level):
    for _ in range(3):

        koch_line(turtle, length, level)
        turtle.right(120)


# --- Base ---
timmy = Turtle()
timmy.shape("turtle")
timmy.color("DeepPink3")
timmy.pensize(5)
timmy.speed(0)

LEVEL = 3
LENGTH = 350

timmy.penup()
timmy.goto(-150, 100)
timmy.pendown()

# --- Magic ---
koch_snowflake(timmy, LENGTH, LEVEL)

screen = Screen()
screen.exitonclick()
