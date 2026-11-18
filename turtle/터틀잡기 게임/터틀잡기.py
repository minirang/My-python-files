import turtle as t
import random as r

t.ht()
t.setup(500, 500)
t.bgcolor('#000')
t.color('#fff')
t.title('터틀잡기 게임')
t.pu()
t.speed(0)
t.goto(-240, 225)
t.write(f'남은 시간 :       초', font=('Arial', 10))
t.goto(160, 225)
t.write(f'점수 :        점', font=('Arial', 10))

score = 0
left_time = 30
color = ['white', 'red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink']

target = t.Turtle(shape='turtle')
target.shapesize(0.01)
target.speed(0)
target.pu()
target.color('yellow')

timepen = t.Turtle(visible=False)
timepen.pu()
timepen.speed(0)
timepen.color('#fff')
timepen.goto(-150, 225)
timepen.write(left_time, align='right', font=('Arial', 10))

scorepen = t.Turtle(visible=False)
scorepen.pu()
scorepen.speed(0)
scorepen.color('#fff')
scorepen.goto(225, 225)
scorepen.write(score, align='right', font=('Arial', 10))


def turtle_move():
    global left_time
    target.color(r.choice(color))
    target.goto(r.randint(-225, 225), r.randint(-225, 195))
    target.st()
    for i in range(1, 31): # 나타나기
        target.shapesize(i / 30)
    for i in range(30, 0, -1): # 사라지기
        target.shapesize(i / 30)
    target.ht()
    if left_time <= 1:
        finish()

    else:
        t.ontimer(turtle_move, 200) # 딜레이 때문에 1000ms에서 단축하여 타이밍 맞춤
        left_time -= 1
        timepen.clear()
        timepen.write(left_time, align='right', font=('Arial', 10))


def catch(x, y):
    global score
    score += 1
    scorepen.clear()
    scorepen.write(score, align='right', font=('Arial', 10))
    target.ht()


def finish():
    t.clear()
    target.ht()
    scorepen.clear()
    timepen.clear()
    scorepen.goto(0, 0)
    scorepen.write(f'최종 점수: {score}점', align='center', font=('Arial', 25))


turtle_move()
target.onclick(catch)
t.listen()
t.done()
