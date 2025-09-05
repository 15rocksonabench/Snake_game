from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVING_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:

    def __init__(self):
        self.snake_segments = []
        self.create_snake()

    def create_snake(self):
        for i in STARTING_POSITIONS:
            self.add_snake(i)

    def add_snake(self, position):
        snake = Turtle(shape="square")
        snake.penup()
        snake.color("white")
        snake.goto(position)
        self.snake_segments.append(snake)

    def keep_going(self):
        for seg in self.snake_segments:
            seg.reset()
        self.snake_segments = []
        self.create_snake()

    def extend(self):
        self.add_snake(self.snake_segments[-1].position())

    def move(self):
        for seg in range(len(self.snake_segments) - 1, 0, -1):
            self.snake_segments[seg].goto(self.snake_segments[seg - 1].position())
        self.snake_segments[0].forward(MOVING_DISTANCE)

    def up(self):
        if self.snake_segments[0].heading() != DOWN:
            self.snake_segments[0].setheading(UP)

    def down(self):
        if self.snake_segments[0].heading() != UP:
            self.snake_segments[0].setheading(DOWN)

    def left(self):
        if self.snake_segments[0].heading() != RIGHT:
            self.snake_segments[0].setheading(LEFT)

    def right(self):
        if self.snake_segments[0].heading() != LEFT:
            self.snake_segments[0].setheading(RIGHT)
