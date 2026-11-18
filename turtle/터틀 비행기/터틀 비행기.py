import turtle as t
import random as r
import time as tm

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
bar.shapesize(1,21)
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

start_time = tm.time()
isGaming = True

text = t.Turtle(visible=False)
text.pu()
text.goto(-195, 70)
text.write('초', align='left', font=('Arial', 11))

timepen = t.Turtle(visible=False)
timepen.pu()
timepen.goto(-200, 70)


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
        elapsed_time = tm.time() - start_time
        timepen.clear()
        timepen.write(f'{format(elapsed_time, ".1f")}', align='right', font=('Arial', 11))
        player = t.position()
        enemy = [circle1.xcor(), circle2.xcor()]
        if t.distance(circle1.xcor(), circle1.ycor()) <= 15 or t.distance(circle2.xcor(), circle2.ycor()) <= 15:
            circle1.goto(-230, 50)
            circle2.goto(230, -50)
            t.goto(-230, -30)
            turnright()

        elif player[0] >= -240 and player[0] <= 180 and player[1] >= -12 and player[1] <= 12: # 바 감지
            t.goto(-230, -30)
            turnright()

        elif player[0] <= -240 or player[0] >= 240 or player[1] <= -85 or player[1] >= 85: # 플레이어 벽감지
            t.goto(-230, -30)
            turnright()

        elif t.distance(goal.xcor(), goal.ycor()) <= 12:
            isGaming = False
            print(isGaming)
            t.ht()
            goal.ht()
            bar.ht()
            circle1.ht()
            circle2.ht()
            t.home()
            t.write('게임오버', align='center', font=('Arial', 35))
            t.goto(0, -35)
            t.write(f'시간: {format(elapsed_time, ".1f")}초', align='center', font=('Arial', 25))

        if enemy[0] <= -250 or enemy[0] >= 250:
            circle1.sety(r.randint(0, 85))
            circle1.setheading(circle1.heading()+180)
            circle1.setx((circle1.heading()/180*2-1)*235) # 강제로 x좌표 이동
            # 235 또는 -235

        if enemy[1] <= -250 or enemy[1] >= 250:
            circle2.sety(r.randint(-85, 0))
            circle2.setheading(circle2.heading()+180)
            circle2.setx((circle2.heading()/180*2-1)*235*-1) # 파랑은 반대로 이동

        t.fd(10)
        circle1.fd(r.randint(3, 20))
        circle2.fd(r.randint(3, 20)*-1)
        t.ontimer(move, 20)


move()
t.onkeypress(turnright, 'Right')
t.onkeypress(turnleft, 'Left')
t.onkeypress(turnup, 'Up')
t.onkeypress(turndown, 'Down')
t.listen()
t.done()
