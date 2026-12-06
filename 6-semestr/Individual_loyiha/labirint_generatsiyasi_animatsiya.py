import pygame
import random

COLOR_BG = (18, 18, 18)
COLOR_WALL = (45, 45, 48)
COLOR_PATH = (190, 190, 190)
COLOR_CURRENT = (255, 87, 34)
COLOR_START = (255, 235, 59)

def generate_maze_steps(n):
    if n % 2 == 0:
        n += 1

    maze = [[1 for _ in range(n)] for _ in range(n)]
    stack = [(1, 1)]
    maze[1][1] = 0

    yield maze, (1, 1)

    while stack:
        x, y = stack[-1]

        neighbors = []
        directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 1 <= nx < n - 1 and 1 <= ny < n - 1 and maze[nx][ny] == 1:
                neighbors.append((nx, ny, dx, dy))

        if neighbors:
            nx, ny, dx, dy = random.choice(neighbors)

            maze[x + dx // 2][y + dy // 2] = 0
            maze[nx][ny] = 0

            stack.append((nx, ny))

            yield maze, (nx, ny)
        else:
            stack.pop()
            yield maze, (x, y)

    maze[0][1] = 0
    maze[n - 1][n - 2] = 0

    yield maze, None


def draw_maze(screen, maze, current, n, cell_size, margin):
    screen.fill(COLOR_BG)

    for i in range(n):
        for j in range(n):
            rect = (
                j * (cell_size + margin) + margin,
                i * (cell_size + margin) + margin,
                cell_size,
                cell_size
            )

            if maze[i][j] == 1:
                color = COLOR_WALL
            else:
                color = COLOR_PATH

            if current == (i, j):
                color = COLOR_CURRENT

            if (i, j) == (0, 1) or (i, j) == (n - 1, n - 2):
                color = COLOR_START

            pygame.draw.rect(screen, color, rect, border_radius=3)


pygame.init()

N = 17
CELL_SIZE = 40
MARGIN = 1

WIDTH = HEIGHT = N * (CELL_SIZE + MARGIN) + MARGIN

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Labirint hosil bo'lishi - DFS Recursive Backtracking")

clock = pygame.time.Clock()

maze_generator = generate_maze_steps(N)
maze = [[1 for _ in range(N)] for _ in range(N)]
current = None

running = True
finished = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not finished:
        try:
            maze, current = next(maze_generator)
        except StopIteration:
            finished = True

    draw_maze(screen, maze, current, N, CELL_SIZE, MARGIN)

    pygame.display.flip()
    clock.tick(5)

pygame.quit()