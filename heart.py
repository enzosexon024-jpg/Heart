import math
from turtle import *


def heart_x(t):
    return 16 * math.sin(t) ** 3


def heart_y(t):
    return (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )


setup(width=800, height=800)
bgcolor("black")
shape("turtle")
speed(0)
pensize(2)

color("#ff4d6d")
penup()
goto(0, 0)
pendown()

for i in range(0, 400):
    t = i * 0.05
    x = heart_x(t) * 15
    y = heart_y(t) * 15
    goto(x, y)

color("#ff0a54")
penup()
goto(0, 0)
pendown()
pensize(4)

for i in range(0, 400):
    t = i * 0.05
    x = heart_x(t) * 15
    y = heart_y(t) * 15
    goto(x, y)

penup()
goto(0, -30)
color("white")
write("I Love You", align="center", font=("Arial", 28, "bold"))

hideturtle()
done()
