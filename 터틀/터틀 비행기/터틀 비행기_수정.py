import turtle as t
import random as r
import time

t.setup(500, 200)
t.bgcolor('#ffbd35')
t.color('#fff')
t.title('터틀 비행기')
t.pu()
t.shapesize(1.3, 2)
t.speed(0)
t.goto(-230, -30)

bar = t.Turtle(shape='square')
bar.speed(0)
bar.pu()
bar.shapesize(1, 21)
bar.goto(-30, 0)

goal = t.Turtle(shape='square')
goal.speed(0)
goal.pu()
goal.goto(-200, 10)
goal.color('green')

circle1 = t.Turtle(shape='circle')
circle1.speed(0)
circle1.pu()
circle1.goto(-230, 50)
circle1.color('red')

circle2 = t.Turtle(shape='circle')
circle2.speed(0)
circle2.pu()
circle2.goto(230, -50)
circle2.color('blue')

# 시간 설정
limit_time = 30  # 제한 시간: 30초
start_time = time.time()

isGaming = True


def turnright():
    t.setheading(0)


def turnleft():
    t.setheading(180)


def turnup():
    t.setheading(90)


def turndown():
    t.setheading(270)


def move():
    global isGaming

    if isGaming:
        # 실제 경과 시간 계산
        elapsed_time = time.time() - start_time

        player = t.position()
        enemy = [circle1.xcor(), circle2.xcor()]

        # 적과 충돌
        if (
            t.distance(circle1.x