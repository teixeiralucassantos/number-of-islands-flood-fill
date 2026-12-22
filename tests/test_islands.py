import random

import pytest

from number_of_islands_flood_fill import GridError, count_islands


def _brute_force_count(grid):
    rows = len(grid)
    cols = len(grid[0]) if grid else 0
    visited = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                count += 1
                stack = [(r, c)]
                visited.add((r, c))
                while stack:
                    cr, cc = stack.pop()
                    for nr, nc in ((cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)):
                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == "1"
                            and (nr, nc) not in visited
                        ):
                            visited.add((nr, nc))
                            stack.append((nr, nc))
    return count


class TestCountIslands:
    def test_a_classic_three_island_grid(self):
        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
        assert count_islands(grid) == 3

    def test_an_empty_grid(self):
        assert count_islands([]) == 0

    def test_a_grid_with_empty_rows(self):
        assert count_islands([[]]) == 0

    def test_all_water(self):
        assert count_islands([["0", "0"], ["0", "0"]]) == 0

    def test_a_single_land_cell(self):
        assert count_islands([["1"]]) == 1

    def test_diagonal_land_cells_are_separate_islands(self):
        """Connectivity is 4-directional only, not diagonal - two
        land cells touching only at a corner must count as two
        separate islands, not one."""
        grid = [["1", "0"], ["0", "1"]]
        assert count_islands(grid) == 2


class TestValidation:
    def test_rows_of_differing_length_are_rejected(self):
        with pytest.raises(GridError):
            count_islands([["1", "0"], ["1"]])


class TestRandomStressAgainstBruteForce:
    def test_many_random_grids_match_an_independent_dfs_stack_reference(self):
        """The core correctness property: the BFS-based flood fill
        must count the same number of islands as an independent
        implementation using an explicit DFS stack - confirming
        the "mark visited, never recount" logic is correct across
        many random grid shapes and densities."""
        rng = random.Random(1)
        for _ in range(100):
            rows = rng.randint(1, 10)
            cols = rng.randint(1, 10)
            grid = [[rng.choice(["0", "1"]) for _ in range(cols)] for _ in range(rows)]
            assert count_islands(grid) == _brute_force_count(grid)
