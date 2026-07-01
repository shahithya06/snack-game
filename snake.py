import pygame
from config import *


class Snake:

    def __init__(self):

        self.body = [
            [200, 200],
            [180, 200],
            [160, 200]
        ]

        self.direction = "RIGHT"

        self.grow = False

    def move(self):

        head_x = self.body[0][0]
        head_y = self.body[0][1]

        if self.direction == "RIGHT":
            head_x += CELL

        elif self.direction == "LEFT":
            head_x -= CELL

        elif self.direction == "UP":
            head_y -= CELL

        elif self.direction == "DOWN":
            head_y += CELL

        new_head = [head_x, head_y]

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()

        self.grow = False

    def change_direction(self, new_direction):

        invalid = {
            "RIGHT": "LEFT",
            "LEFT": "RIGHT",
            "UP": "DOWN",
            "DOWN": "UP"
        }

        if invalid[self.direction] != new_direction:
            self.direction = new_direction

    def eat(self):
        self.grow = True

    def collision(self):

        head = self.body[0]

        x = head[0]
        y = head[1]

        if (
            x < 0
            or x >= WIDTH
            or y < 0
            or y >= HEIGHT
        ):
            return True

        if head in self.body[1:]:
            return True

        return False

    def draw(self, screen):

        for i, segment in enumerate(self.body):

            color = GREEN

            if i == 0:
                color = DARK_GREEN

            pygame.draw.rect(
                screen,
                color,
                (
                    segment[0],
                    segment[1],
                    CELL,
                    CELL
                )
            )