import pygame
import sys 

#initialize pygame
pygame.init()
pygame.event.set_allowed([pygame.QUIT, pygame.KEYDOWN, pygame.KEYUP])


#screen dimensions
WIDTH, HEIGHT=800, 600
screen= pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('simple pygame Example')

#colors
WHITE=(255,255,255)
RED=(255,0,0)

#players settings
player_size=50
player_pos=[WIDTH//2, HEIGHT//2]
player_speed=5

#Game loop
running = True
clock = pygame.time.Clock()
while running:
    screen.fill(WHITE)

    # event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += player_speed

    # boundary checks so the player stays on-screen
    player_pos[0] = max(0, min(player_pos[0], WIDTH - player_size))
    player_pos[1] = max(0, min(player_pos[1], HEIGHT - player_size))

    # Draw player
    pygame.draw.rect(screen, RED, (player_pos[0], player_pos[1], player_size, player_size))

    # Refresh screen
    pygame.display.flip()
    clock.tick(60)

# Quit pygame
pygame.quit()
sys.exit()
