import pygame
import random
import math

COLOR_BG = (18, 18, 18)
COLOR_WALL = (45, 45, 48)
COLOR_PATH = (210, 210, 210)
COLOR_VISITED = (0, 122, 204)
COLOR_ROBOT = (255, 87, 34)
COLOR_OPTIMAL = (76, 175, 80)
COLOR_START = (255, 235, 59)
COLOR_FINISH = (255, 64, 129)
COLOR_TEXT = (240, 240, 240)

ACTIONS = [0, 1, 2, 3]
DIRS = {
    0: (0, -1),
    1: (-1, 0),
    2: (0, 1),
    3: (1, 0)
}

def generate_maze(n, seed=None):
    if n % 2 == 0:
        n += 1
    if seed is not None:
        random.seed(seed)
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

def get_valid_actions(maze, state):
    x, y = state
    valid = []
    for action in ACTIONS:
        dx, dy = DIRS[action]
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(maze) and 0 <= ny < len(maze) and maze[nx][ny] == 0:
            valid.append(action)
    return valid

def step_env(maze, state, action, finish, visited_in_episode):
    x, y = state
    dx, dy = DIRS[action]
    nx, ny = x + dx, y + dy

    if not (0 <= nx < len(maze) and 0 <= ny < len(maze)):
        return state, -10, False
    if maze[nx][ny] == 1:
        return state, -10, False

    next_state = (nx, ny)

    if next_state == finish:
        return next_state, 100, True

    reward = -1

    if next_state in visited_in_episode:
        reward -= 3

    old_dist = abs(x - finish[0]) + abs(y - finish[1])
    new_dist = abs(nx - finish[0]) + abs(ny - finish[1])

    if new_dist < old_dist:
        reward += 2
    elif new_dist > old_dist:
        reward -= 2

    return next_state, reward, False

def train_q_learning(maze, start, finish, episodes=2500, alpha=0.1, gamma=0.95, epsilon=1.0, epsilon_decay=0.995, epsilon_min=0.05, max_steps=2000):
    q_table = {}
    all_rewards = []

    open_cells = []
    for i in range(len(maze)):
        for j in range(len(maze)):
            if maze[i][j] == 0:
                open_cells.append((i, j))

    for state in open_cells:
        q_table[state] = {a: 0.0 for a in ACTIONS}

    for _ in range(episodes):
        state = start
        visited_in_episode = {state}
        total_reward = 0

        for _ in range(max_steps):
            valid_actions = get_valid_actions(maze, state)
            if not valid_actions:
                break

            if random.random() < epsilon:
                action = random.choice(valid_actions)
            else:
                best_q = max(q_table[state][a] for a in valid_actions)
                best_actions = [a for a in valid_actions if q_table[state][a] == best_q]
                action = random.choice(best_actions)

            next_state, reward, done = step_env(maze, state, action, finish, visited_in_episode)
            total_reward += reward

            next_valid_actions = get_valid_actions(maze, next_state)
            if next_valid_actions:
                max_next_q = max(q_table[next_state][a] for a in next_valid_actions)
            else:
                max_next_q = 0.0

            old_q = q_table[state][action]
            q_table[state][action] = old_q + alpha * (reward + gamma * max_next_q - old_q)

            state = next_state
            visited_in_episode.add(state)

            if done:
                break

        epsilon = max(epsilon_min, epsilon * epsilon_decay)
        all_rewards.append(total_reward)

    return q_table, all_rewards

def extract_policy_path(maze, q_table, start, finish, max_steps=3000):
    state = start
    path = [state]
    visited = {state}

    for _ in range(max_steps):
        if state == finish:
            break

        valid_actions = get_valid_actions(maze, state)
        if not valid_actions:
            break

        best_q = max(q_table[state][a] for a in valid_actions)
        best_actions = [a for a in valid_actions if q_table[state][a] == best_q]
        action = random.choice(best_actions)

        dx, dy = DIRS[action]
        next_state = (state[0] + dx, state[1] + dy)

        if next_state in visited:
            alternatives = []
            for a in valid_actions:
                dx2, dy2 = DIRS[a]
                cand = (state[0] + dx2, state[1] + dy2)
                if cand not in visited:
                    alternatives.append(a)
            if alternatives:
                best_q = max(q_table[state][a] for a in alternatives)
                best_actions = [a for a in alternatives if q_table[state][a] == best_q]
                action = random.choice(best_actions)
                dx, dy = DIRS[action]
                next_state = (state[0] + dx, state[1] + dy)

        state = next_state
        path.append(state)
        visited.add(state)

        if state == finish:
            break

    return path

def bfs_shortest_path(maze, start, finish):
    queue = [start]
    parent = {start: None}
    head = 0

    while head < len(queue):
        state = queue[head]
        head += 1

        if state == finish:
            break

        for action in get_valid_actions(maze, state):
            dx, dy = DIRS[action]
            nxt = (state[0] + dx, state[1] + dy)
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)

    if finish not in parent:
        return []

    path = []
    cur = finish
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path

def animate_robot(path):
    for state in path:
        yield state

def draw_maze(screen, maze, visited_path, final_path, current_pos, start, finish, cell_size, margin, font, info_lines):
    screen.fill(COLOR_BG)
    n = len(maze)

    visited_set = set(visited_path)
    final_set = set(final_path) if final_path else set()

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

            if (i, j) in visited_set:
                color = COLOR_VISITED

            if (i, j) in final_set:
                color = COLOR_OPTIMAL

            if [i, j] == start:
                color = COLOR_START

            if [i, j] == finish:
                color = COLOR_FINISH

            pygame.draw.rect(screen, color, rect, border_radius=4)

    if current_pos is not None:
        r_x = current_pos[1] * (cell_size + margin) + margin
        r_y = current_pos[0] * (cell_size + margin) + margin
        robot_rect = (r_x + 3, r_y + 3, cell_size - 6, cell_size - 6)
        pygame.draw.rect(screen, COLOR_ROBOT, robot_rect, border_radius=6)
        pygame.draw.rect(screen, COLOR_ROBOT, robot_rect, 2, border_radius=6)

    text_y = 10
    for line in info_lines:
        surf = font.render(line, True, COLOR_TEXT)
        screen.blit(surf, (10, text_y))
        text_y += 24

def main():
    pygame.init()

    N = 25
    CELL_SIZE = 25
    MARGIN = 1
    WIDTH = N * (CELL_SIZE + MARGIN) + MARGIN
    HEIGHT = WIDTH + 110

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Q-Learning Maze Solver")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 22)

    maze = generate_maze(N)
    start = [N - 1, N - 2]
    finish = [0, 1]

    q_table, rewards = train_q_learning(
        maze,
        tuple(start),
        tuple(finish),
        episodes=1000,
        alpha=0.1,
        gamma=0.95,
        epsilon=1.0,
        epsilon_decay=0.995,
        epsilon_min=0.05,
        max_steps=1500
    )

    learned_path = extract_policy_path(maze, q_table, tuple(start), tuple(finish))
    shortest_path = bfs_shortest_path(maze, tuple(start), tuple(finish))

    robot_gen = animate_robot(learned_path)
    visited_path = []
    current_pos = start[:]
    finished_animation = False

    running = True
    while running:
        clock.tick(8)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not finished_animation:
            try:
                current_pos = list(next(robot_gen))
                visited_path.append(tuple(current_pos))
            except StopIteration:
                finished_animation = True

        info_lines = [
            "Algoritm: Q-Learning",
            f"Training episodes: 3000",
            f"O'rganilgan yo'l uzunligi: {len(learned_path)}",
            f"Eng qisqa yo'l (BFS): {len(shortest_path)}"
        ]

        draw_maze(
            screen,
            maze,
            visited_path,
            shortest_path if finished_animation else [],
            current_pos,
            start,
            finish,
            CELL_SIZE,
            MARGIN,
            font,
            info_lines
        )

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()