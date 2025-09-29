import turtle as t
import time
import random

screen = t.Screen()
screen.bgcolor("black")
screen.tracer(0)
screen.title("SAGAR'S SAAP KA KHEL")

starting_position = [(0,0), (-20,0), (-40,0)]   # corrected spacing
snake = []

score = 0
score_display = t.Turtle()
score_display.hideturtle()       # Hide the turtle arrow
score_display.color("white")     # Score color
score_display.penup()            # Don't draw lines
score_display.goto(0, 260)
score_display.write(f"Score: {score}", align="center", font=("Arial", 24, "bold"))
# Position at top of screen



# create snake body
for tt in starting_position:
    tut = t.Turtle("circle")
    tut.color("lime")
    tut.shapesize(1.5, 1.5)
    tut.penup()
    snake.append(tut)

food = t.Turtle()
food.shape("square")
food.color("red")
food.shapesize(1, 1)
food.penup()
food.goto(random.randint(-280, 280), random.randint(-280, 280))


def go_up():
    if snake[0].heading()  != 270:
        snake[0].setheading(90)
def go_down():
    if snake[0].heading() != 90:
        snake[0].setheading(270)
def go_left():
    if snake[0].heading() != 0:
        snake[0].setheading(180)
def go_right():
    if snake[0].heading() != 180:
        snake[0].setheading(0)

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

speed = 0.1
snake_game = True
while snake_game:
    screen.update()
    time.sleep(speed)
    for movement in range(len(snake) -1, 0, -1):
        new_x = snake[movement - 1].xcor()
        new_y = snake[movement - 1].ycor()
        snake[movement].goto(new_x, new_y)
    snake[0].forward(20)


    if snake[0].distance(food) < 20:
        score +=  1
        new_tail = t.Turtle()
        new_tail.color("lime")
        new_tail.shape("circle")
        new_tail.shapesize(1.5, 1.5)
        new_tail.penup()
        snake.append(new_tail)
        food.goto(random.randint(-280, 280), random.randint(-280, 280))
        score_display.clear()
        score_display.write(f"Score: {score}", align="center", font=("Arial", 24, "bold"))


        if score >= 10:
            speed *= 0.8
        elif score >= 2:
            speed *= 0.9




    if snake[0].xcor() > 370 or snake[0].xcor() < -370 or snake[0].ycor() > 319 or snake[0].ycor() < -319:
        snake_game = False
        final = t.Turtle()
        final.hideturtle()  # Hide the turtle arrow
        final.color("white")  # Score color
        final.penup()  # Don't draw lines
        final.goto(0, 0)
        if score>= 10:
            you = "PRO"
        elif score>=5:
            you = "WORK HARD"
        elif score<5:
            you = "NOOB"
        final.write(f"YOUR SCORE IS: {score} ({you})", align="center", font=("Arial", 24, "bold"))



screen.exitonclick()