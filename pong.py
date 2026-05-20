import pygame

#initialize pygame
pygame.init()
pygame.event.set_allowed([pygame.QUIT, pygame.KEYDOWN, pygame.KEYUP])



#Game consultants
WIDTH, HEIGHT =800, 600
BALL_RADIUS =10
PADDLE_WIDTH, PADDLE_HEIGHT =10 , 100
WHITE =(255, 255, 255)
BLACK =(0, 0 ,0)
FPS =60

#create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Pong Game')

#Ball properties
ball_x, ball_y =WIDTH //2, HEIGHT //2
ball_dx, ball_dy=4, 4

#Paddle properties 
paddle_speed = 6 
left_paddle_y = HEIGHT // 2 - PADDLE_HEIGHT // 2
right_paddle_y = HEIGHT // 2 - PADDLE_HEIGHT // 2

# Score and game state
left_score = 0
right_score = 0
winning_score = 5
winner_text = ""
font = pygame.font.Font(None, 48)

#Game loop
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BLACK)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get keys pressed
    keys = pygame.key.get_pressed()

    # left paddle movement (W/S keys)
    if keys[pygame.K_w] and left_paddle_y > 0:
        left_paddle_y -= paddle_speed
    if keys[pygame.K_s] and left_paddle_y < HEIGHT - PADDLE_HEIGHT:
        left_paddle_y += paddle_speed

    # Right paddle movement (UP/DOWN arrow keys)
    if keys[pygame.K_UP] and right_paddle_y > 0:
        right_paddle_y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle_y < HEIGHT - PADDLE_HEIGHT:
        right_paddle_y += paddle_speed

    if not winner_text:
        # ball movement
        ball_x += ball_dx
        ball_y += ball_dy

        # ball collision with top/bottom
        if ball_y - BALL_RADIUS <= 0 or ball_y + BALL_RADIUS >= HEIGHT:
            ball_dy *= -1

        # ball collision with paddles
        if (
            ball_x - BALL_RADIUS <= PADDLE_WIDTH and left_paddle_y < ball_y < left_paddle_y + PADDLE_HEIGHT
        ) or (
            ball_x + BALL_RADIUS >= WIDTH - PADDLE_WIDTH and right_paddle_y < ball_y < right_paddle_y + PADDLE_HEIGHT
        ):
            ball_dx *= -1

        # ball out of bounds (score point)
        if ball_x < 0:
            right_score += 1
            ball_x, ball_y = WIDTH // 2, HEIGHT // 2
            ball_dx = abs(ball_dx)
        elif ball_x > WIDTH:
            left_score += 1
            ball_x, ball_y = WIDTH // 2, HEIGHT // 2
            ball_dx = -abs(ball_dx)

        # check for winner
        if left_score >= winning_score:
            winner_text = "Left player wins!"
        elif right_score >= winning_score:
            winner_text = "Right player wins!"

    # Draw paddles, ball, score, and winner message
    pygame.draw.rect(screen, WHITE, (0, left_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    pygame.draw.rect(screen, WHITE, (WIDTH - PADDLE_WIDTH, right_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT))

    if not winner_text:
        pygame.draw.circle(screen, WHITE, (ball_x, ball_y), BALL_RADIUS)

    score_surface = font.render(f"{left_score}  -  {right_score}", True, WHITE)
    score_x = WIDTH // 2 - score_surface.get_width() // 2
    screen.blit(score_surface, (score_x, 20))

    if winner_text:
        winner_surface = font.render(winner_text, True, WHITE)
        winner_x = WIDTH // 2 - winner_surface.get_width() // 2
        winner_y = HEIGHT // 2 - winner_surface.get_height() // 2
        screen.blit(winner_surface, (winner_x, winner_y))

    # update display
    pygame.display.flip()
    clock.tick(FPS)

# quit pygame
pygame.quit()