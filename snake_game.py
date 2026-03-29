#!/usr/bin/env python3
"""snake_game - Snake game simulation."""
import sys, argparse, json, random

class Snake:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.snake = [(w//2, h//2)]
        self.direction = (1, 0)
        self.food = self._place_food()
        self.score = 0; self.alive = True
    def _place_food(self):
        while True:
            pos = (random.randint(0, self.w-1), random.randint(0, self.h-1))
            if pos not in self.snake: return pos
    def step(self, direction=None):
        if direction: self.direction = direction
        hx, hy = self.snake[0]
        dx, dy = self.direction
        new_head = ((hx+dx) % self.w, (hy+dy) % self.h)
        if new_head in self.snake[:-1]:
            self.alive = False; return
        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1; self.food = self._place_food()
        else:
            self.snake.pop()
    def simulate(self, steps=100):
        dirs = [(1,0),(0,1),(-1,0),(0,-1)]
        for _ in range(steps):
            if not self.alive: break
            if random.random() < 0.3:
                self.direction = random.choice(dirs)
            self.step()
        return {"score": self.score, "length": len(self.snake), "alive": self.alive, "steps_taken": _+1 if not self.alive else steps}

def main():
    p = argparse.ArgumentParser(description="Snake game sim")
    p.add_argument("--width", type=int, default=20)
    p.add_argument("--height", type=int, default=15)
    p.add_argument("--steps", type=int, default=200)
    p.add_argument("--games", type=int, default=1)
    p.add_argument("--seed", type=int)
    args = p.parse_args()
    if args.seed: random.seed(args.seed)
    results = []
    for _ in range(args.games):
        s = Snake(args.width, args.height)
        results.append(s.simulate(args.steps))
    avg_score = sum(r["score"] for r in results) / len(results)
    print(json.dumps({"games": len(results), "avg_score": round(avg_score, 1), "best": max(r["score"] for r in results), "results": results[:10]}, indent=2))

if __name__ == "__main__": main()
