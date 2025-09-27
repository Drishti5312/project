import pygame
import random
import sys

# Initialize
pygame.init()

# Window settings
WIDTH, HEIGHT = 800, 600
TILE_SIZE = 100
GAP = 15
ROWS, COLS = 4, 4
FPS = 30

# Colors and fonts
BG_COLOR = (30, 30, 60)
WHITE = (255, 255, 255)
GRAY = (180, 180, 180)
GREEN = (0, 150, 0)
RED = (150, 0, 0)
FONT = pygame.font.SysFont("Segoe UI Emoji", 48)
SMALL_FONT = pygame.font.SysFont("Arial", 28)

# Fruit emojis
FRUITS = ["🍎", "🍌", "🍇", "🍉", "🍓", "🍍", "🥝", "🍒"]

# Setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fruit Memory Puzzle")
clock = pygame.time.Clock()

# Buttons
restart_btn = pygame.Rect(620, 100, 150, 50)
exit_btn = pygame.Rect(620, 170, 150, 50)

def draw_text(text, x, y, font, color=WHITE):
    screen.blit(font.render(text, True, color), (x, y))

def draw_button(text, rect, color):
    pygame.draw.rect(screen, color, rect)
    draw_text(text, rect.x + 10, rect.y + 10, SMALL_FONT)

def create_board():
    items = FRUITS * 2
    random.shuffle(items)
    return [[items.pop() for _ in range(COLS)] for _ in range(ROWS)]

def reset_game():
    board = create_board()
    revealed = [[False] * COLS for _ in range(ROWS)]
    return board, revealed, None, 0, 0

def draw_board(board, revealed):
    for row in range(ROWS):
        for col in range(COLS):
            x = col * (TILE_SIZE + GAP) + GAP
            y = row * (TILE_SIZE + GAP) + GAP
            rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
            if revealed[row][col]:
                pygame.draw.rect(screen, WHITE, rect)
                draw_text(board[row][col], x + 25, y + 20, FONT)
            else:
                pygame.draw.rect(screen, GRAY, rect)

# Game state
board, revealed, first_pick, score, matched = reset_game()

# Main loop
running = True
while running:
    screen.fill(BG_COLOR)
    draw_board(board, revealed)
    draw_button("Restart", restart_btn, GREEN)
    draw_button("Exit", exit_btn, RED)
    draw_text(f"Score: {score}", 620, 250, SMALL_FONT)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            if restart_btn.collidepoint(mx, my):
                board, revealed, first_pick, score, matched = reset_game()
            elif exit_btn.collidepoint(mx, my):
                pygame.quit()
                sys.exit()

            for row in range(ROWS):
                for col in range(COLS):
                    x = col * (TILE_SIZE + GAP) + GAP
                    y = row * (TILE_SIZE + GAP) + GAP
                    tile_rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

                    if tile_rect.collidepoint(mx, my) and not revealed[row][col]:
                        revealed[row][col] = True
                        if first_pick is None:
                            first_pick = (row, col)
                        else:
                            r1, c1 = first_pick
                            r2, c2 = row, col
                            if board[r1][c1] == board[r2][c2]:
                                score += 10
                                matched += 1
                            else:
                                pygame.display.update()
                                pygame.time.delay(700)
                                revealed[r1][c1] = False
                                revealed[r2][c2] =False
                                score -= 1
                            first_pick = None

    if matched == 8:
        draw_text("🎉 You Win! 🎉", 280, 20, small_font, (0, 255, 0))  # pyright: ignore[reportUndefinedVariable] # Green color

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
# puzzle.pygame.cdrom.play(track, start=None, end=None) --- IGNORE ---