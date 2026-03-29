import argparse, random, collections

def run_game(width=20, height=10, seed=42, max_steps=200):
    random.seed(seed)
    snake = collections.deque([(height//2, width//2)])
    direction = (0, 1)
    food = (random.randint(0, height-1), random.randint(0, width-1))
    score = 0
    dirs = [(0,1),(0,-1),(1,0),(-1,0)]
    frames = []
    for step in range(max_steps):
        head = snake[0]
        # Simple AI: move toward food
        best_dir = direction
        best_dist = float("inf")
        for dr, dc in dirs:
            nr, nc = head[0]+dr, head[1]+dc
            if (nr, nc) in snake: continue
            d = abs(nr-food[0]) + abs(nc-food[1])
            if d < best_dist: best_dist = d; best_dir = (dr, dc)
        direction = best_dir
        new_head = (head[0]+direction[0], head[1]+direction[1])
        if not (0 <= new_head[0] < height and 0 <= new_head[1] < width):
            break
        if new_head in snake: break
        snake.appendleft(new_head)
        if new_head == food:
            score += 1
            while food in snake:
                food = (random.randint(0, height-1), random.randint(0, width-1))
        else:
            snake.pop()
        if step % 20 == 0:
            grid = [["."]*width for _ in range(height)]
            for r, c in snake: grid[r][c] = "#"
            grid[food[0]][food[1]] = "*"
            grid[snake[0][0]][snake[0][1]] = "@"
            frames.append((step, score, ["".join(row) for row in grid]))
    return frames, score

def main():
    p = argparse.ArgumentParser(description="Snake game simulation")
    p.add_argument("-w", "--width", type=int, default=20)
    p.add_argument("-H", "--height", type=int, default=10)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--steps", type=int, default=200)
    args = p.parse_args()
    frames, score = run_game(args.width, args.height, args.seed, args.steps)
    for step, sc, grid in frames:
        print(f"--- Step {step} (Score: {sc}) ---")
        for row in grid: print(row)
        print()
    print(f"Final score: {score}")

if __name__ == "__main__":
    main()
