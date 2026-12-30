"""Draws a bouquet of flowers. Run with: python bouquet.py"""
import random
import turtle

TIE = (0, -130)  # where the stems are gathered

# (x, y, petal color, size)
FLOWERS = [
    (-130, 90, "#e63971", 34), (-70, 160, "#ffb703", 36),
    (10, 190, "#d62828", 40), (90, 155, "#9d4edd", 36),
    (140, 80, "#ff7b54", 34), (-60, 70, "#ff8fab", 38),
    (50, 80, "#f72585", 38), (-5, 115, "#ffffff", 32),
]


def jump(t, x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def shape(t, points, color):
    jump(t, *points[0])
    t.color(color)
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()


def petal(t, x, y, heading, length, color):
    jump(t, x, y)
    t.setheading(heading - 30)
    t.color("#7a1f3d", color)
    t.pensize(1)
    t.begin_fill()
    for _ in range(2):
        t.circle(length, 60)
        t.left(120)
    t.end_fill()


def stem(t, x, y):
    jump(t, x * -0.3, -240)
    t.color("#2d6a4f")
    t.pensize(6)
    t.goto(TIE)
    t.goto(x, y)


def leaves(t):
    for x, heading in [(-20, 160), (20, 20), (-15, 130), (15, 50),
                       (-5, 105), (5, 75)]:
        petal(t, x, -60, heading, random.randint(100, 140), "#52b788")


def flower(t, x, y, color, size):
    for i in range(8):
        petal(t, x, y, i * 45, size, color)
    for i in range(6):
        petal(t, x, y, i * 60 + 22, size * 0.6, color)
    jump(t, x, y)
    t.dot(int(size * 0.6), "#ffd60a")
    for _ in range(12):  # pollen
        jump(t, x + random.randint(-7, 7), y + random.randint(-7, 7))
        t.dot(3, "#9c6644")


def wrapping(t):
    shape(t, [(-115, -20), (0, -230), (0, -100)], "#e9c9a0")
    shape(t, [(115, -20), (0, -230), (0, -100)], "#ddb892")


def ribbon(t):
    x, y = TIE
    shape(t, [(x, y), (x - 55, y + 25), (x - 55, y - 25)], "#c1121f")
    shape(t, [(x, y), (x + 55, y + 25), (x + 55, y - 25)], "#c1121f")
    shape(t, [(x, y), (x - 35, y - 70), (x - 12, y - 65)], "#a4161a")
    shape(t, [(x, y), (x + 35, y - 70), (x + 12, y - 65)], "#a4161a")
    jump(t, x, y)
    t.dot(22, "#780000")


def main():
    screen = turtle.Screen()
    screen.setup(600, 650)
    screen.bgcolor("#fdf0f3")
    screen.title("A bouquet for you")
    screen.tracer(4)  # raise to draw faster

    t = turtle.Turtle()
    t.hideturtle()

    for x, y, _, _ in FLOWERS:
        stem(t, x, y)
    leaves(t)
    for f in FLOWERS:
        flower(t, *f)
    wrapping(t)
    ribbon(t)

    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    main()