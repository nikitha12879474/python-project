import pygame
import random
import os

pygame.init()

width_of_screen = 900
height_of_screen = 600
gameWindow = pygame.display.set_mode((width_of_screen, height_of_screen))
pygame.display.set_caption("Python Snake Game")

white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)
pink = (255, 182, 193)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

if not os.path.exists("highscore.txt"):
    with open("highscore.txt", "w") as f:
        f.write("0")

def score_on_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    gameWindow.blit(screen_text, (x, y))

def plot_snake(gameWindow, color, snake_list, snake_size):
    for x, y in snake_list:
        pygame.draw.rect(gameWindow, color, [x, y, snake_size, snake_size])

def welcome():
    game_exit = False
    while not game_exit:
        gameWindow.fill(pink)
        score_on_screen("Welcome to Snake Game", black, 220, 250)
        score_on_screen("Press SPACE to Play", black, 260, 290)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_exit = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game()

        pygame.display.update()
        clock.tick(60)

def game():
    game_exit = False
    game_over = False

    snake_x = 45
    snake_y = 55
    velocity_x = 0
    velocity_y = 0
    init_velocity = 5

    score = 0
    snake_size = 20
    snake_list = []
    snake_length = 1
    fps = 40

    apple_x = random.randint(20, width_of_screen // 2)
    apple_y = random.randint(20, height_of_screen // 2)

    with open("highscore.txt", "r") as f:
        highscore = int(f.read())

    while not game_exit:
        if game_over:
            with open("highscore.txt", "w") as f:
                f.write(str(highscore))

            gameWindow.fill(white)
            score_on_screen("Game Over! Press ENTER", red, 200, 250)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_exit = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_exit = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0

            snake_x += velocity_x
            snake_y += velocity_y

            if abs(snake_x - apple_x) < 15 and abs(snake_y - apple_y) < 15:
                score += 10
                apple_x = random.randint(20, width_of_screen // 2)
                apple_y = random.randint(20, height_of_screen // 2)
                snake_length += 5
                if score > highscore:
                    highscore = score

            gameWindow.fill(white)
            score_on_screen(f"Score: {score}  Highscore: {highscore}", red, 5, 5)
            pygame.draw.rect(gameWindow, red, [apple_x, apple_y, snake_size, snake_size])

            head = [snake_x, snake_y]
            snake_list.append(head)
            if len(snake_list) > snake_length:
                del snake_list[0]

            if head in snake_list[:-1]:
                game_over = True

            if snake_x < 0 or snake_x > width_of_screen or snake_y < 0 or snake_y > height_of_screen:
                game_over = True

            plot_snake(gameWindow, black, snake_list, snake_size)
            pygame.display.update()
            clock.tick(fps)

    pygame.quit()
    quit()

welcome()
