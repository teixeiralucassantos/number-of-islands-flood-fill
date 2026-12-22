"""Counting islands in a 2D grid of land/water cells, built from
scratch via flood fill: each unvisited land cell found while
scanning the grid is the start of a brand-new island, and flood
fill from there marks every land cell reachable through its
4-directionally-connected neighbors as belonging to that same
island, so the outer scan never counts it again."""

from __future__ import annotations

from collections import deque

__all__ = ["count_islands", "GridError"]

_LAND = "1"
_WATER = "0"


class GridError(ValueError):
    pass


def count_islands(grid: list[list[str]]) -> int:
    """Returns the number of islands in `grid`, where `"1"` marks
    land and `"0"` marks water, and an island is a maximal group
    of land cells connected horizontally or vertically (not
    diagonally).

    A `visited` set (rather than mutating the input grid in place)
    keeps this function free of side effects on its argument - the
    caller's grid is read-only as far as this function is
    concerned, which matters if the same grid is inspected again
    afterward. Flood fill itself uses an explicit queue (BFS)
    rather than recursion, avoiding Python's recursion depth limit
    on a large, fully-connected grid where a DFS could recurse as
    deep as the grid has cells.
    """
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    if any(len(row) != cols for row in grid):
        raise GridError("all rows must have the same length")

    visited: set[tuple[int, int]] = set()
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != _LAND or (r, c) in visited:
                continue

            islands += 1
            queue = deque([(r, c)])
            visited.add((r, c))
            while queue:
                cr, cc = queue.popleft()
                for nr, nc in ((cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)):
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and grid[nr][nc] == _LAND
                        and (nr, nc) not in visited
                    ):
                        visited.add((nr, nc))
                        queue.append((nr, nc))

    return islands
