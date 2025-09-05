from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
collision_pos = (280, 280)
collision_neg = (-280, -280)

snake = Snake()
food = Food()
score = Scoreboard()

screen.listen()

screen.onkey(fun=snake.up, key="Up")
screen.onkey(fun=snake.down, key="Down")
screen.onkey(fun=snake.left, key="Left")
screen.onkey(fun=snake.right, key="Right")

game_running = True
while game_running:
    screen.update()
    time.sleep(0.1)

    # Detect collision with food
    if snake.snake_segments[0].distance(food) < 15:
        food.refresh()
        snake.extend()
        score.score += 1
        score.update_score()

    # Detect collision with wall
    if snake.snake_segments[0].xcor() > 280 or snake.snake_segments[0].xcor() < -280 or snake.snake_segments[0].ycor() > 280 or snake.snake_segments[0].ycor() < -280:
        score.reset_score()
        snake.keep_going()
        food.refresh()

    # Detect tail collision
    for segments in snake.snake_segments[1:]:
        if snake.snake_segments[0].distance(segments) < 10:
            score.reset_score()
            snake.keep_going()
            food.refresh()

    snake.move()

screen.exitonclick()
