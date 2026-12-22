# number-of-islands-flood-fill

Counting islands in a 2D grid of land/water cells, built entirely
from scratch via flood fill.

## Decisions worth knowing

- **Each unvisited land cell found while scanning the grid is the
  start of a brand-new island**, and flood fill from there marks
  every land cell reachable through 4-directional neighbors as
  part of the same island - so the outer scan never double-counts
  a cell already absorbed into a previously-found island.
- **Connectivity is 4-directional only (up/down/left/right), not
  diagonal** - two land cells touching only at a corner count as
  two separate islands, which `test_diagonal_land_cells_are_separate_islands`
  checks explicitly, since this distinction is easy to get wrong
  silently.
- **A `visited` set tracks explored cells rather than mutating the
  input grid in place** - this keeps the function free of side
  effects on its argument, which matters if the caller wants to
  inspect the same grid again afterward.
- **Flood fill uses an explicit queue (BFS), not recursion** - a
  large, fully-connected grid could recurse as deep as the grid
  has cells with a naive recursive DFS, hitting Python's recursion
  limit; an iterative BFS has no such limit.

## Usage

```python
from number_of_islands_flood_fill import count_islands

grid = [
    ["1", "1", "0"],
    ["1", "1", "0"],
    ["0", "0", "1"],
]
count_islands(grid)  # 2
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a satellite-image
landmass-counting scenario, the diagonal-vs-4-directional
distinction, degenerate cases, validation, and 100 random grids
matched against an independent DFS-stack-based reference
implementation.

- `test_many_random_grids_match_an_independent_dfs_stack_reference`
  is the strongest available correctness check - confirming the
  "mark visited, never recount" logic holds across many random
  grid shapes and land/water densities.

## Known limitations

- Only two cell values are recognized (`"1"` for land, `"0"` for
  water); any other value is simply treated as not-land, with no
  validation that the grid contains only these two values.
- All rows must have the same length (checked, and rejected with
  `GridError` if not); there is no support for a genuinely
  irregular (jagged) grid shape.
