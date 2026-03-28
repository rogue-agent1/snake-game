#!/usr/bin/env python3
"""Terminal snake game using curses."""
import curses, random, time

def main(stdscr):
    curses.curs_set(0)
    sh, sw = stdscr.getmaxyx()
    w = curses.newwin(sh, sw, 0, 0)
    w.keypad(1)
    w.timeout(100)
    snk_x = sw//4; snk_y = sh//2
    snake = [[snk_y, snk_x],[snk_y, snk_x-1],[snk_y, snk_x-2]]
    food = [sh//2, sw//2]; w.addch(food[0], food[1], '●')
    key = curses.KEY_RIGHT; score = 0
    while True:
        nk = w.getch()
        key = nk if nk != -1 else key
        if key == curses.KEY_DOWN: ny, nx = snake[0][0]+1, snake[0][1]
        elif key == curses.KEY_UP: ny, nx = snake[0][0]-1, snake[0][1]
        elif key == curses.KEY_LEFT: ny, nx = snake[0][0], snake[0][1]-1
        elif key == curses.KEY_RIGHT: ny, nx = snake[0][0], snake[0][1]+1
        elif key == ord('q'): break
        else: continue
        if ny in [0, sh-1] or nx in [0, sw-1] or [ny, nx] in snake:
            w.addstr(sh//2, sw//2-5, f'GAME OVER! Score: {score}')
            w.timeout(-1); w.getch(); break
        snake.insert(0, [ny, nx])
        if [ny, nx] == food:
            score += 1
            food = None
            while food is None:
                nf = [random.randint(1,sh-2), random.randint(1,sw-2)]
                food = nf if nf not in snake else None
            w.addch(food[0], food[1], '●')
        else:
            tail = snake.pop()
            w.addch(tail[0], tail[1], ' ')
        w.addch(snake[0][0], snake[0][1], '█')
        w.addstr(0, 2, f' Score: {score} ')

if __name__ == '__main__':
    curses.wrapper(main)
