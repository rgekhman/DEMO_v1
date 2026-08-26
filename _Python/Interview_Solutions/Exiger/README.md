# islands.py

Interview solution: counts the number of islands in a 2D grid, where an island is a group of connected `1` cells surrounded by `0` (water) cells.

### Problem

Given a 2D matrix of `0`s and `1`s (`_lst_ocean`), return the count of distinct islands, where a `1` cell belongs to an island if it's adjacent — including diagonally — to another `1` cell in that island.

### Approach

- **`Island`** — represents one grid cell (`x`, `y`, `val`, `visited`), plus a list of its `_neighbours` (adjacent cells with `val > 0`, found by scanning all 8 surrounding positions).
- **`Ocean`** — wraps the full grid:
  - Builds a 2D list of `Island` objects from the input matrix, plus a `_oceanDict` lookup keyed by concatenated coordinates (e.g. `"12"` for `x=1, y=2`) for fast neighbor lookup.
  - `initNeighbours()` — populates each cell's neighbor list via `Island.find_neighbours`.
  - `buildIslands()` — repeatedly picks an unvisited land cell and calls `buildIsland` (depth-first traversal via recursion) to collect the full connected island, until no unvisited land cells remain. Appends each discovered island (list of cells) to `self._islands`.
- Final output: `len(_ocean._islands)`, the island count, printed along with each island's cell list.

### Usage

```
python islands.py
```

No arguments — the grid is hardcoded as `_lst_ocean` at the top of the file. Edit that list (or swap in the commented-out smaller example) to test other inputs.

### Notes / known limitations

- **8-directional connectivity**: neighbors are found by scanning `x-1..x+1` × `y-1..y+1`, so diagonal cells count as connected. This differs from the classic "Number of Islands" problem, which typically uses 4-directional (up/down/left/right only) connectivity.
- **Fragile dictionary key**: `_oceanDict` keys are built by naively concatenating coordinates as strings (`str(x) + str(y)`), which is ambiguous in general (e.g. `x=1, y=23` and `x=12, y=3` both produce `"123"`). It happens to work for the current 1-indexed grid sizes used here, but would break for larger grids or a coordinate scheme that reintroduces collisions. A tuple key `(x, y)` would be a safer choice.
