"""Conway's Game of Life -- readable source for the one-liner in main.py.

A glider crawls 40 generations across a 32x16 board, printed as ASCII
art. The one-liner in main.py is this exact program golfed into a single
expression: one functools.reduce folds the evolution loop, a set
comprehension applies the birth/survival rules, and the board prints
with '#' for live cells. The glider visibly travels ten cells diagonally,
which is the proof the simulation really ran.
"""

import functools

WIDTH, HEIGHT = 32, 16
GENERATIONS = 40


def live_neighbours(cells, x, y):
    """Live neighbours of (x, y): the 3x3 block around it, minus itself."""
    return sum(
        (x + dx, y + dy) in cells
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
    ) - ((x, y) in cells)


def step(cells):
    """One generation: born on 3 neighbours, survive on 2 or 3."""
    nxt = set()
    for x in range(WIDTH):
        for y in range(HEIGHT):
            n = live_neighbours(cells, x, y)
            if n == 3 or ((x, y) in cells and n == 2):
                nxt.add((x, y))
    return nxt


def render(cells):
    """The board as text: '#' for a live cell, ' ' for an empty one."""
    return "\n".join(
        "".join(" #"[(x, y) in cells] for x in range(WIDTH))
        for y in range(HEIGHT)
    )


GLIDER = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}

if __name__ == "__main__":
    cells = functools.reduce(lambda c, _: step(c), range(GENERATIONS), GLIDER)
    print(render(cells))
