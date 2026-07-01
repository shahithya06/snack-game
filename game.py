import pygame

from snake import Snake
from food import Food
from config import *


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption(
            "Snake Xenzia"
        )

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont(
            "Arial",
            30
        )

        self.restart()

    def restart(self):

        self.snake = Snake()

        self.food = Food()

        self.score = 0

        self.running = True

    def handle_input(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_w:
                    self.snake.change_direction(
                        "UP"
                    )

                elif event.key == pygame.K_s:
                    self.snake.change_direction(
                        "DOWN"
                    )

                elif event.key == pygame.K_a:
                    self.snake.change_direction(
                        "LEFT"
                    )

                elif event.key == pygame.K_d:
                    self.snake.change_direction(
                        "RIGHT"
                    )

                elif (
                    not self.running
                    and event.key == pygame.K_r
                ):
                    self.restart()

        return True

    def update(self):

        if not self.running:
            return

        self.snake.move()

        head = self.snake.body[0]

        if (
            head[0] == self.food.x
            and head[1] == self.food.y
        ):
            self.snake.eat()

            self.food.spawn()

            self.score += 1

        if self.snake.collision():
            self.running = False

    def draw_grid(self):

        for x in range(
            0,
            WIDTH,
            CELL
        ):
            pygame.draw.line(
                self.screen,
                GRAY,
                (x, 0),
                (x, HEIGHT)
            )

        for y in range(
            0,
            HEIGHT,
            CELL
        ):
            pygame.draw.line(
                self.screen,
                GRAY,
                (0, y),
                (WIDTH, y)
            )

    def draw(self):

        self.screen.fill(BLACK)

        self.draw_grid()

        self.food.draw(
            self.screen
        )

        self.snake.draw(
            self.screen
        )

        score = self.font.render(
            f"Score: {self.score}",
            True,
            WHITE
        )

        self.screen.blit(
            score,
            (20, 20)
        )

        if not self.running:

            msg = self.font.render(
                "Game Over | Press R",
                True,
                RED
            )

            self.screen.blit(
                msg,
                (
                    WIDTH // 4,
                    HEIGHT // 2
                )
            )

        pygame.display.update()

    def run(self):

        while True:

            if not self.handle_input():
                break

            self.update()

            self.draw()

            self.clock.tick(FPS)

        pygame.quit()