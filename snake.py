from turtle import Turtle
MOVE_DISTANCE = 20
INITIAL_SNAKE_LENGTH = 3
UP, DOWN, LEFT, RIGHT = 90, 270, 180, 0


class Snake:
    def __init__(self):
        self.snake_body = []
        self.create_snake()
        self.head = self.snake_body[0]

    def create_snake(self):
        for turtle_index in range(INITIAL_SNAKE_LENGTH):
            position = (-turtle_index*MOVE_DISTANCE, 0)
            self.add_segment(position)

    def reset(self):
        for part in self.snake_body:
            part.goto(1000, 1000)
        self.snake_body.clear()
        self.create_snake()
        self.head = self.snake_body[0]

    def extend(self):
        """Add a new segment to the snake body"""
        self.add_segment(self.snake_body[-1].position())

    def add_segment(self, position):
        body = Turtle('square')
        body.color('white')
        body.penup()
        body.goto(position)
        self.snake_body.append(body)

    def move(self):
        for seg_num in range(len(self.snake_body) - 1, 0, -1):
            new_pos = self.snake_body[seg_num - 1].pos()
            self.snake_body[seg_num].goto(new_pos)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def hit_the_wall(self):
        previous_y_cor = self.head.ycor()
        previous_x_cor = self.head.xcor()
        if previous_x_cor > 280:
            self.head.goto(x=-300, y=previous_y_cor)
        elif previous_x_cor < -300:
            self.head.goto(x=300, y=previous_y_cor)
        elif previous_y_cor > 280:
            self.head.goto(x=previous_x_cor, y=-300)
        elif previous_y_cor < -300:
            self.head.goto(x=previous_x_cor, y=300)
