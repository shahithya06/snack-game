import pygame
import random

from config import *


class Food:

    def __init__(self):

        self.x = 0
        self.y = 0

        self.spawn()

    def spawn(self):

        self.x = (
            random.randint(
                0,
                WIDTH // CELL - 1
            )
            * CELL
        )

        self.y = (
            random.randint(
                0,
                HEIGHT // CELL - 1
            )
            * CELL
        )

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            RED,
            (
                self.x,
                self.y,
                CELL,
                CELL
            )
        )