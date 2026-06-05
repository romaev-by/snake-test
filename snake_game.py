import pygame
import random
import sys
import os

pygame.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
COLS = WINDOW_WIDTH // CELL_SIZE
ROWS = WINDOW_HEIGHT // CELL_SIZE

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
DARK_RED = (150, 0, 0)
GRAY = (40, 40, 40)
LIGHT_GRAY = (100, 100, 100)

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font_large = pygame.font.Font(None, 60)
font_medium = pygame.font.Font(None, 36)
font_small = pygame.font.Font(None, 24)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        start_x = COLS // 2
        start_y = ROWS // 2
        self.body = [(start_x, start_y)]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.grow_flag = False

    def set_direction(self, direction):
        opposite = (-self.direction[0], -self.direction[1])
        if direction != opposite:
            self.next_direction = direction

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.body[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        self.body.insert(0, new_head)
        if self.grow_flag:
            self.grow_flag = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_flag = True

    def check_collision(self):
        head = self.body[0]
        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS):
            return True
        if head in self.body[1:]:
            return True
        return False

    def check_food(self, food_pos):
        return self.body[0] == food_pos

    def draw(self):
        for i, (x, y) in enumerate(self.body):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if i == 0:
                pygame.draw.rect(screen, DARK_GREEN, rect)
                pygame.draw.rect(screen, GREEN, rect.inflate(-4, -4))
            else:
                color = GREEN if i % 2 == 0 else DARK_GREEN
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, BLACK, rect, 1)


class Food:
    def __init__(self):
        self.position = (0, 0)
        self.spawn([])

    def spawn(self, snake_body):
        while True:
            pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
            if pos not in snake_body:
                self.position = pos
                break

    def draw(self):
        x, y = self.position
        rect = pygame.Rect(x * CELL_SIZE + 2, y * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4)
        pygame.draw.rect(screen, DARK_RED, rect)
        pygame.draw.rect(screen, RED, rect.inflate(-4, -4))


def show_text(text, font, color, center_x, center_y):
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=(center_x, center_y))
    screen.blit(surface, rect)
    return rect


def draw_grid():
    for x in range(0, WINDOW_WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, WINDOW_HEIGHT))
    for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WINDOW_WIDTH, y))


def main_menu():
    while True:
        screen.fill(BLACK)
        show_text("SNAKE GAME", font_large, GREEN, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 3)
        show_text("Press SPACE to start", font_medium, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        show_text("Use arrow keys to move", font_small, LIGHT_GRAY, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50)
        show_text("Press ESC to quit", font_small, LIGHT_GRAY, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 80)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def game_over_menu(score):
    while True:
        screen.fill(BLACK)
        show_text("GAME OVER", font_large, RED, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 3)
        show_text(f"Score: {score}", font_large, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        show_text("Press SPACE to restart", font_medium, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60)
        show_text("Press ESC to quit", font_small, LIGHT_GRAY, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 100)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def game_loop():
    snake = Snake()
    food = Food()
    score = 0
    speed = 10
    running = True
    paused = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_UP:
                    snake.set_direction(UP)
                if event.key == pygame.K_DOWN:
                    snake.set_direction(DOWN)
                if event.key == pygame.K_LEFT:
                    snake.set_direction(LEFT)
                if event.key == pygame.K_RIGHT:
                    snake.set_direction(RIGHT)
                if event.key == pygame.K_p:
                    paused = not paused

        if paused:
            screen.fill(BLACK)
            show_text("PAUSED", font_large, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            show_text("Press P to resume", font_medium, LIGHT_GRAY, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50)
            pygame.display.flip()
            clock.tick(10)
            continue

        snake.move()

        if snake.check_collision():
            game_over_menu(score)
            snake.reset()
            food.spawn(snake.body)
            score = 0
            speed = 10
            continue

        if snake.check_food(food.position):
            snake.grow()
            score += 1
            food.spawn(snake.body)
            if score % 5 == 0:
                speed = min(speed + 2, 25)

        screen.fill(BLACK)
        draw_grid()
        food.draw()
        snake.draw()

        score_text = font_medium.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(speed)


def main():
    main_menu()
    game_loop()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
