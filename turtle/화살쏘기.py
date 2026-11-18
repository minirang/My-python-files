import turtle as t
import random as rd

t.setup(500, 500)
t.bgcolor('#FFAB76')
t.title('화살쏘기 게임')
score = 0
ready = True
count = 0
left_time = 30
game_over = False
t.ht()
t.penup()
t.goto(-220, 220)
t.write(f'점수 : {score}점', font=('Arial', 11))

ball = t.Turtle()
ball.penup()
ball.speed(0)
ball.shape('circle')
ball.color('red')
ball.goto(300, 180)
ball.setheading(180)

player = t.Turtle()
player.shapesize(1, 2)
player.speed(0)
player.penup()
player.goto(0, -220)
player.setheading(90)

score_pen = t.Turtle()
score_pen.ht()
score_pen.speed(0)
score_pen.penup()
score_pen.goto(-220, 200)
score_pen.write(f'남은 시간 : {left_time}초', font=('Arial', 11))


def ball_move():
    global count, left_time, game_over
    if game_over: # 게임 끝났으면 진행 X
        return

    count += 1
    # ball_move는 20ms마다 실행되고, 50번 실행될 때마다 1000ms(1초)가 되므로
    # count % 50 == 0 일 때 1초가 지난 것으로 판단, 그러나 딜레이 때문에 20으로 함
    if count % 20 == 0:
        if left_time == 1:
            turtleClear()
            return # 종료 (아래 ball.fd 등 실행 안 함)

        else:
            left_time -= 1
            score_pen.clear()
            score_pen.write(f'남은 시간 : {left_time}초', font=('Arial', 11))

    if ball.xcor() <= -250:
        ball.setx(250)

    ball.fd(rd.randint(2, 27))
    t.ontimer(ball_move, 20)


def fire(x, y):
    global ready, score
    if ready == True and game_over == False:
        ready = False
        player.pd()
        player.setheading(player.towards(x, y))
        player.goto(x, y)

        if player.distance(ball) < 16:
            score += 1
            ball.color('yellow')
            t.clear()
            t.write(f'점수 : {score}점', font=('Arial', 11))

        player.pu()
        player.clear()
        player.setheading(90)
        player.goto(0, -220)
        ball.color('red')
        ready = True


def turtleClear():
    global left_time, game_over
    game_over = True
    left_time = 0
    t.clear()
    player.clear()
    ball.clear()
    score_pen.clear()
    player.ht()
    ball.ht()
    player.pu()

    t.goto(0, 0)
    t.write(f'점수 : {score}점', align='center', font=('Arial', 30))    


# 실행
t.onscreenclick(fire)
ball_move()
t.listen()
t.done()
