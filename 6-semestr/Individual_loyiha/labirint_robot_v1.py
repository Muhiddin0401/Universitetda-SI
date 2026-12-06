import pygame
import random

# =========================
# KONSTANTALAR (ZAMONAVIY PALITRA)
# =========================
COLOR_BG = (18, 18, 18)  # To'q fon
COLOR_WALL = (45, 45, 48)  # Devor (Steel Gray)
COLOR_PATH = (190, 190, 190)  # Yo'lak
COLOR_VISITED = (0, 122, 204)  # Tashrif buyurilgan (Soft Blue)
COLOR_ROBOT = (255, 87, 34)  # Robot (Deep Orange)
COLOR_OPTIMAL = (176, 175, 80)  # Optimal yo'l (Emerald Green)
COLOR_START = (255, 235, 59)  # Start/Finish nuqtalari


# =========================
# MAZE GENERATOR (O'zgarishsiz)
# =========================
def generate_maze(n):
    if n % 2 == 0: n += 1
    maze = [[1 for _ in range(n)] for _ in range(n)]

    def dfs(x, y):
        maze[x][y] = 0
        directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < n - 1 and 1 <= ny < n - 1 and maze[nx][ny] == 1:
                maze[x + dx // 2][y + dy // 2] = 0
                dfs(nx, ny)

    dfs(1, 1)
    maze[0][1] = 0
    maze[n - 1][n - 2] = 0
    return maze


def count_0(x, y, l):
    zeros = 0
    for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(l) and 0 <= ny < len(l) and l[nx][ny] == 0:
            zeros += 1
    return zeros


# =========================
# ROBOT LOGIKASI (Yaxshilangan)
# =========================
def robot_steps(l, start, finish):
    stack = []
    x, y = start
    path_history = []
    optimal_yul = [[x, y]]

    while [x, y] != finish:
        if count_0(x, y, l) >= 2:
            stack.append((x, y))

        moved = False
        # Navbat: Chap, Yuqori, O'ng, Past
        for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(l) and 0 <= ny < len(l) and l[nx][ny] == 0:
                l[x][y] = 2  # Visited
                x, y = nx, ny
                moved = True
                break

        if moved:
            optimal_yul.append([x, y])
        else:
            l[x][y] = 2
            if stack:
                x, y = stack.pop()
                # Optimal yo'lni qayta tiklash (Backtracking)
                while optimal_yul[-1] != [x, y]:
                    optimal_yul.pop()
            else:
                break

        yield x, y, None
    yield x, y, optimal_yul


# =========================
# PYGAME SOZLAMALARI
# =========================
pygame.init()
N = 17  # Maze o'lchami
CELL_SIZE = 35
MARGIN = 1  # Kataklar orasidagi chiziq
WIDTH = HEIGHT = N * (CELL_SIZE + MARGIN) + MARGIN

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Maze Solver - Professional Edition")
clock = pygame.time.Clock()

# Labirint va Robotni ishga tushirish
original_maze = generate_maze(N)
solve_maze = [row[:] for row in original_maze]  # Nusxa olish
start, finish = [N - 1, N - 2], [0, 1]
robot_gen = robot_steps(solve_maze, start, finish)

current_pos = list(start)
target_pos = list(start)
final_path = None
lerp_factor = 0.0  # Silliq harakat uchun

running = True
finished = False

while running:
    screen.fill(COLOR_BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Robot harakati va Silliqlash (Lerp logic)
    if not finished:
        if lerp_factor >= 1.0 or lerp_factor == 0.0:
            try:
                step = next(robot_gen)
                target_pos = [step[0], step[1]]
                lerp_factor = 0.1  # Harakat boshlanishi
                if step[2]:
                    final_path = step[2]
                    finished = True
            except StopIteration:
                finished = True

        # Silliq siljish animatsiyasi
        current_pos[0] += (target_pos[0] - current_pos[0]) * 0.4
        current_pos[1] += (target_pos[1] - current_pos[1]) * 0.4
        if abs(current_pos[0] - target_pos[0]) < 0.01 and abs(current_pos[1] - target_pos[1]) < 0.01:
            lerp_factor = 1.0

    # 1. LABIRINTNI CHIZISH
    for i in range(N):
        for j in range(N):
            rect = (j * (CELL_SIZE + MARGIN) + MARGIN, i * (CELL_SIZE + MARGIN) + MARGIN, CELL_SIZE, CELL_SIZE)

            # Rangni aniqlash
            if original_maze[i][j] == 1:
                color = COLOR_WALL
            elif solve_maze[i][j] == 2:
                color = COLOR_VISITED
            else:
                color = COLOR_PATH

            # Chiqish va Kirish nuqtalari
            if [i, j] == start or [i, j] == finish:
                color = COLOR_START

            pygame.draw.rect(screen, color, rect, border_radius=3)

    # 2. OPTIMAL YO'L (Agar topilgan bo'lsa)
    if final_path:
        for cell in final_path:
            p_rect = (cell[1] * (CELL_SIZE + MARGIN) + MARGIN + 5,
                      cell[0] * (CELL_SIZE + MARGIN) + MARGIN + 5,
                      CELL_SIZE - 10, CELL_SIZE - 10)
            pygame.draw.rect(screen, COLOR_OPTIMAL, p_rect, border_radius=10)

    # 3. ROBOTNI CHIZISH
    r_x = current_pos[1] * (CELL_SIZE + MARGIN) + MARGIN
    r_y = current_pos[0] * (CELL_SIZE + MARGIN) + MARGIN
    robot_rect = (r_x + 2, r_y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
    pygame.draw.rect(screen, COLOR_ROBOT, robot_rect, border_radius=5)

    # Robot atrofiga nur (Glow effect)
    pygame.draw.rect(screen, COLOR_ROBOT, robot_rect, 2, border_radius=5)

    pygame.display.flip()
    clock.tick(60)  # Yuqori FPS silliq harakat beradi

pygame.quit()