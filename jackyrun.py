import pygame

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Running Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Font
font = pygame.font.SysFont(None, 36)

# Score and High Score
score = 0
high_score_file = "high_score.txt"
if os.path.exists(high_score_file):
    with open(high_score_file, "r") as f:
        high_score = int(f.read())
else:
    high_score = 0

# Player settings
player_size = 50
player_x = 100
player_y = HEIGHT - player_size
player_vel_y = 0
gravity = 1
jump_strength = -15
is_jumping = False

# Obstacle settings
obstacle_width = 50
obstacle_height = 50
obstacle_x = WIDTH
obstacle_y = HEIGHT - obstacle_height
obstacle_speed = 7

# Game loop
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Jump
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_jumping:
                player_vel_y = jump_strength
                is_jumping = True

    # Player movement
    player_y += player_vel_y
    player_vel_y += gravity

    if player_y >= HEIGHT - player_size:
        player_y = HEIGHT - player_size
        is_jumping = False

    # Obstacle movement
    obstacle_x -= obstacle_speed
    if obstacle_x < -obstacle_width:
        obstacle_x = WIDTH
        score += 1

    # Collision detection
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    obstacle_rect = pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height)

    if player_rect.colliderect(obstacle_rect):
        print("Game Over! Final Score:", score)
        if score > high_score:
            with open(high_score_file, "w") as f:
                f.write(str(score))
        running = False

    # Draw player and obstacle
    pygame.draw.rect(screen, BLACK, player_rect)
    pygame.draw.rect(screen, BLACK, obstacle_rect)

    # Draw score and high score
    score_text = font.render(f"Score: {score}", True, BLACK)
    high_score_text = font.render(f"High Score: {high_score}", True, BLACK)
    screen.blit(score_text, (10, 10))
    screen.blit(high_score_text, (10, 40))

pygame.quit()