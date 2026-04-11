import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 15
BOARD_SIZE = 3
CELL_SIZE = WIDTH // BOARD_SIZE
CIRCLE_RADIUS = CELL_SIZE // 3
CROSS_WIDTH = 25
SPACE = CELL_SIZE // 4

BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
TEXT_COLOR = (255, 255, 255)
WIN_LINE_COLOR = (255, 50, 50)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")
font = pygame.font.SysFont("arial", 60, bold=True)
small_font = pygame.font.SysFont("arial", 36)

board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
current_player = "X"
game_over = False
winner = None


def draw_lines():
    for i in range(1, BOARD_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), LINE_WIDTH)


def draw_figures():
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            center_x = col * CELL_SIZE + CELL_SIZE // 2
            center_y = row * CELL_SIZE + CELL_SIZE // 2
            if board[row][col] == "O":
                pygame.draw.circle(screen, CIRCLE_COLOR, (center_x, center_y), CIRCLE_RADIUS, LINE_WIDTH)
            elif board[row][col] == "X":
                start1 = (col * CELL_SIZE + SPACE, row * CELL_SIZE + SPACE)
                end1 = (col * CELL_SIZE + CELL_SIZE - SPACE, row * CELL_SIZE + CELL_SIZE - SPACE)
                start2 = (col * CELL_SIZE + SPACE, row * CELL_SIZE + CELL_SIZE - SPACE)
                end2 = (col * CELL_SIZE + CELL_SIZE - SPACE, row * CELL_SIZE + SPACE)
                pygame.draw.line(screen, CROSS_COLOR, start1, end1, CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, start2, end2, CROSS_WIDTH)


def check_winner():
    for row in range(BOARD_SIZE):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            y = row * CELL_SIZE + CELL_SIZE // 2
            return board[row][0], ((20, y), (WIDTH - 20, y))

    for col in range(BOARD_SIZE):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            x = col * CELL_SIZE + CELL_SIZE // 2
            return board[0][col], ((x, 20), (x, HEIGHT - 20))

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0], ((20, 20), (WIDTH - 20, HEIGHT - 20))

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2], ((WIDTH - 20, 20), (20, HEIGHT - 20))

    return None, None


def is_board_full():
    return all(board[row][col] is not None for row in range(BOARD_SIZE) for col in range(BOARD_SIZE))


def draw_win_line(line_coords):
    pygame.draw.line(screen, WIN_LINE_COLOR, line_coords[0], line_coords[1], LINE_WIDTH + 5)


def draw_status():
    if game_over:
        if winner:
            text = font.render(f"{winner} Wins!", True, TEXT_COLOR)
        else:
            text = font.render("Draw!", True, TEXT_COLOR)
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        screen.blit(text, rect)
        hint = small_font.render("Press R to restart", True, TEXT_COLOR)
        hint_rect = hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60))
        screen.blit(hint, hint_rect)
    else:
        turn_text = small_font.render(f"Turn: {current_player}", True, TEXT_COLOR)
        screen.blit(turn_text, (10, 10))


def restart():
    global board, current_player, game_over, winner
    board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    current_player = "X"
    game_over = False
    winner = None


def main():
    global current_player, game_over, winner

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    restart()

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mouseX, mouseY = event.pos
                clicked_row = mouseY // CELL_SIZE
                clicked_col = mouseX // CELL_SIZE

                if 0 <= clicked_row < BOARD_SIZE and 0 <= clicked_col < BOARD_SIZE:
                    if board[clicked_row][clicked_col] is None:
                        board[clicked_row][clicked_col] = current_player
                        result, line_coords = check_winner()
                        if result:
                            winner = result
                            game_over = True
                        elif is_board_full():
                            game_over = True
                        else:
                            current_player = "O" if current_player == "X" else "X"

        screen.fill(BG_COLOR)
        draw_lines()
        draw_figures()

        if game_over and winner and line_coords:
            draw_win_line(line_coords)

        draw_status()
        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()
