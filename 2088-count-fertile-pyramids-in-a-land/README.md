# 2088. Count Fertile Pyramids in a Land

[LeetCode Problem](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/) | Difficulty: Hard | Topics: Matrix, DFS, Memoization, Dynamic Programming

## 1. Problem Summary

We are given a binary matrix `grid` representing a piece of farmland.

- `1` represents fertile land.
- `0` represents barren land.

We need to count all possible **upright pyramids** and **inverted pyramids** that can be formed using only fertile cells.

A valid pyramid must:
- Contain only `1`s.
- Have at least two rows.
- Expand by one cell on each side as we move away from its apex.

### Upright Pyramid

The apex is the topmost cell. Every subsequent row expands downward.

```text
        1
       111
      11111
     1111111
```

### Inverted Pyramid

The apex is the bottommost cell. Every subsequent row expands upward.

```text
     1111111
      11111
       111
        1
```

### Important: What exactly are we counting?

Pyramids with the same apex but different heights are considered separate pyramids.

For example, if an apex supports a maximum pyramid height of 5, we count:

- Height 2
- Height 3
- Height 4
- Height 5

That gives us:

`5 - 1 = 4 pyramids`

A single fertile cell (height 1) is not a valid pyramid.

Therefore:

**Number of pyramids contributed by an apex = Maximum valid height - 1.**

---

## 2. Constraints and Their Implications

| Constraint | Value |
|---|---|
| Number of rows | 1 <= m <= 1000 |
| Number of columns | 1 <= n <= 1000 |
| Total cells | m * n <= 100000 |
| Grid values | 0 or 1 |

These constraints are important when choosing our approach.

A brute-force solution that repeatedly checks larger pyramid shapes can become expensive.

We need to avoid recalculating the same information.

Our progression:

1. Brute force: Validate every possible pyramid.
2. DFS + Cache: Calculate the maximum pyramid height at each apex and reuse results.
3. Bottom-up DP: Convert the recursive recurrence into iterative calculations.
4. C implementation: Translate the DP solution using a dynamically allocated matrix.

---

## 3. Understanding the Brute-Force Approach

The simplest approach is to consider every fertile cell as a potential apex.

For each apex `(i, j)`:

1. Try to construct a pyramid of height 2.
2. Check whether every cell in the newly added row is fertile.
3. If valid, count one pyramid.
4. Increase the height and check the next row.
5. Stop when a row contains a zero or crosses the grid boundary.

We repeat this process for upright and inverted pyramids.

### Understanding the row and column ranges

Suppose the apex is at `(i, j)` and we are checking height `h`.

For an upright pyramid, the newly added row is:

`r = i + h - 1`

The column range is:

`j - (h - 1)` through `j + (h - 1)`

In Python:

```python
r = i + h - 1

for c in range(j - h + 1, j + h):
    if grid[r][c] == 0:
        valid = False
        break
```

Notice that Python's `range()` excludes its ending value.

For example, when `h = 3`, the required columns are:

`j - 2, j - 1, j, j + 1, j + 2`

So we use:

```python
range(j - 2, j + 3)
```

### Limiting the maximum height

We must consider three boundaries:

- The number of rows remaining below the apex.
- The available columns on the left.
- The available columns on the right.

For upright pyramids:

```python
max_height = min(m - i, j + 1, n - j)
```

For inverted pyramids:

```python
max_height = min(i + 1, j + 1, n - j)
```

These limits ensure that we never try to access cells outside the matrix.

### Why brute force is expensive

For each apex, we may check multiple heights.

The width of the newly added row increases with every height:

- Height 2: 3 cells.
- Height 3: 5 cells.
- Height 4: 7 cells.
- Height 5: 9 cells.

If `k = min(m, n)`, the total work for one apex can reach O(k²).

Overall worst-case time complexity:

**O(m * n * k²)**

This motivates the next approach: instead of checking every possible height independently, can we calculate the maximum supported height at each apex?

---

## 4. DFS + Memoization (`@cache`)

Instead of validating every pyramid separately, we calculate the maximum possible pyramid height for each cell.

### DFS State

For upright pyramids:

`dfs(i, j)` returns the maximum height of an upright pyramid with `(i, j)` as its apex.

For inverted pyramids:

`inv_dfs(i, j)` returns the maximum height of an inverted pyramid with `(i, j)` as its apex.

### Base Conditions

```python
if i < 0 or i >= m or j < 0 or j >= n:
    return 0

if grid[i][j] == 0:
    return 0
```

Why return `0`?

The problem considers all cells outside the grid as barren.

A barren cell also cannot be part of a valid pyramid.

Returning zero means that the current pyramid cannot extend through that cell.

### Upright Pyramid Recurrence

For a pyramid to expand downward, the next row must contain three supporting cells:

```text
        1
       111
      11111
```

If the current apex is `(i, j)`, its three supporting positions are:

- `(i + 1, j - 1)`
- `(i + 1, j)`
- `(i + 1, j + 1)`

Therefore:

```python
return 1 + min(
    dfs(i + 1, j - 1),
    dfs(i + 1, j),
    dfs(i + 1, j + 1)
)
```

### Why do we use `min()`?

Suppose the three recursive calls return:

```python
left = 4
middle = 3
right = 2
```

The current apex cannot support a height greater than the weakest of its three supporting positions.

Therefore:

```python
1 + min(4, 3, 2) = 3
```

The current cell itself contributes one row, which is why we add `1`.

If any supporting position is barren or outside the grid, its result is `0`. The current cell can then support only height 1.

### Inverted Pyramid Recurrence

The same logic applies in the opposite direction.

For an inverted pyramid, the supporting cells are in the previous row:

```python
return 1 + min(
    inv_dfs(i - 1, j - 1),
    inv_dfs(i - 1, j),
    inv_dfs(i - 1, j + 1)
)
```

### Complete DFS Code

```python
from functools import cache

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        @cache
        def dfs(i, j):
            if i < 0 or i >= m or j < 0 or j >= n:
                return 0

            if grid[i][j] == 0:
                return 0

            return 1 + min(
                dfs(i + 1, j - 1),
                dfs(i + 1, j),
                dfs(i + 1, j + 1)
            )

        @cache
        def inv_dfs(i, j):
            if i < 0 or i >= m or j < 0 or j >= n:
                return 0

            if grid[i][j] == 0:
                return 0

            return 1 + min(
                inv_dfs(i - 1, j - 1),
                inv_dfs(i - 1, j),
                inv_dfs(i - 1, j + 1)
            )

        res = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue

                res += dfs(i, j) - 1
                res += inv_dfs(i, j) - 1

        return res
```

### Why subtract 1?

DFS returns the maximum height, including the apex itself.

But a single cell is not a valid pyramid.

If DFS returns a maximum height of 5, the valid pyramid heights are 2, 3, 4 and 5.

Therefore, the number of pyramids is:

```python
maximum_height - 1
```

We also skip zero cells so that they do not contribute negative values.

### Why use `@cache`?

Consider a cell that is required by several recursive calls.

Without caching, its entire recursive subtree could be recalculated multiple times.

With `@cache`:

- The first call calculates and stores the result.
- Every subsequent call returns the stored result.

There are only O(m * n) grid positions, and each position has a constant number of recursive dependencies.

**Time Complexity: O(m * n)**

**Space Complexity: O(m * n)** for memoization, plus O(m) recursion-stack depth.

Note: Although memoization makes the number of calculations efficient, recursion depth can approach the number of rows. For maximum-sized inputs, Python's recursion limit can become an issue. Bottom-up DP avoids this problem.

---

## 5. Bottom-Up Dynamic Programming

Now we convert the recursive solution into iterative DP.

The recurrence remains the same, but we change what the DP array stores.

### DP State

In DFS, we stored the maximum pyramid height, including the apex.

In the bottom-up DP solution, we store:

**dp[i][j] = Number of valid pyramids contributed by the cell `(i, j)` as an apex.**

This is equivalent to:

`dp[i][j] = Maximum valid height - 1`

That means:

| Maximum height | DP value |
|---:|---:|
| 1 | 0 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |
| 5 | 4 |

A DP value of 3 means that the apex contributes three valid pyramids of different heights.

### DP Base Conditions

We use three different cases.

**Case 1: Barren cell**

```python
if grid[i][j] == 0:
    dp[i][j] = -1
```

Why `-1`?

A barren cell cannot support a pyramid.

Using `-1` also makes the recurrence convenient:

```python
1 + min(-1, 0, 0) = 0
```

So if even one of the three supporting cells is barren, the current cell cannot form a height-2 pyramid.

**Case 2: Fertile cell on a boundary**

For inverted pyramids:

```python
elif i == 0 or j == 0 or j == n - 1:
    dp[i][j] = 0
```

For upright pyramids:

```python
elif i == m - 1 or j == 0 or j == n - 1:
    dp[i][j] = 0
```

Why?

A pyramid of height at least 2 needs:

- Another row in the appropriate direction.
- One supporting cell to the left.
- One supporting cell in the middle.
- One supporting cell to the right.

A cell at the left or right edge cannot expand because one of the required columns would be outside the grid.

Similarly, a cell at the relevant outer row cannot expand because there is no row available in that direction.

A fertile boundary cell therefore contributes zero pyramids.

### Case 3: Fertile interior cell

For inverted pyramids:

```python
dp[i][j] = 1 + min(
    dp[i - 1][j - 1],
    dp[i - 1][j],
    dp[i - 1][j + 1]
)
```

For upright pyramids:

```python
dp[i][j] = 1 + min(
    dp[i + 1][j - 1],
    dp[i + 1][j],
    dp[i + 1][j + 1]
)
```

The recurrence is exactly the same as DFS.

The difference is that the previous row's DP values are already calculated when we reach the current cell.

---

## 6. Why Does the Loop Direction Matter?

This is one of the most important parts of the DP solution.

Our recurrence depends on three cells in an adjacent row.

We must calculate that adjacent row before processing the current cell.

### Inverted Pyramids: Top to Bottom

The inverted pyramid recurrence uses:

```python
dp[i - 1][j - 1]
dp[i - 1][j]
dp[i - 1][j + 1]
```

It depends on the previous row.

Therefore, we must start at row `0` and move downward.

```python
for i in range(m):
```

At each iteration, the row above has already been processed.

The boundary row is:

```python
i == 0
```

There is no row above it, so its DP value is zero for fertile cells.

### Upright Pyramids: Bottom to Top

The upright pyramid recurrence uses:

```python
dp[i + 1][j - 1]
dp[i + 1][j]
dp[i + 1][j + 1]
```

It depends on the next row.

Therefore, we must start at the bottom and move upward.

```python
for i in range(m - 1, -1, -1):
```

At each iteration, the row below has already been processed.

The boundary row is:

```python
i == m - 1
```

There is no row below it, so its DP value is zero for fertile cells.

### Understanding the Python range

```python
range(m - 1, -1, -1)
```

The arguments are:

- Start: `m - 1`, the last valid row.
- Stop: `-1`, which is excluded.
- Step: `-1`, moving backward.

For a matrix with 4 rows, this produces:

```text
3, 2, 1, 0
```

We use `-1` as the stopping value because Python excludes the ending value. This ensures row 0 is also processed.

---

## 7. Why Can We Reuse the Same DP Matrix?

We need to calculate two independent things:

1. Inverted pyramids.
2. Upright pyramids.

We could create two separate DP matrices, but that is unnecessary.

First, we calculate inverted pyramids from top to bottom.

After adding their contributions to the answer, we calculate upright pyramids from bottom to top.

During the second pass, the previous DP values can be overwritten because we no longer need the inverted pyramid results.

This allows us to reuse the same matrix:

```python
dp = [[0] * n for _ in range(m)]
```

It saves us from allocating and maintaining a second matrix.

---

## 8. Complete Python DP Solution

```python
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        dp = [[0] * n for _ in range(m)]
        res = 0

        # Inverted pyramids: top to bottom
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    dp[i][j] = -1

                elif i == 0 or j == 0 or j == n - 1:
                    dp[i][j] = 0

                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j - 1],
                        dp[i - 1][j],
                        dp[i - 1][j + 1]
                    )

                    res += dp[i][j]

        # Upright pyramids: bottom to top
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 0:
                    dp[i][j] = -1

                elif i == m - 1 or j == 0 or j == n - 1:
                    dp[i][j] = 0

                else:
                    dp[i][j] = 1 + min(
                        dp[i + 1][j - 1],
                        dp[i + 1][j],
                        dp[i + 1][j + 1]
                    )

                    res += dp[i][j]

        return res
```

### Complexity Analysis

We traverse every cell twice:

- Once for inverted pyramids.
- Once for upright pyramids.

Each cell performs constant-time work using three neighboring DP values.

**Time Complexity: O(m * n)**

We maintain one `m x n` DP matrix.

**Space Complexity: O(m * n)**

Unlike the DFS solution, this version does not require a recursion stack.

---

## 9. C Implementation

Now we translate the exact same bottom-up DP approach into C.

The algorithm does not change.

We still:

1. Calculate inverted pyramids from top to bottom.
2. Reuse the same DP matrix.
3. Calculate upright pyramids from bottom to top.
4. Add the contribution of every fertile interior cell to the answer.

### Understanding the C Matrix Allocation

LeetCode provides:

```c
int** grid
int gridSize
int* gridColSize
```

We obtain the dimensions using:

```c
int m = gridSize;
int n = gridColSize[0];
```

`gridSize` represents the number of rows.

`gridColSize[0]` represents the number of columns. The matrix is rectangular, so every row has the same number of columns.

We allocate our DP matrix as follows:

```c
int** dp = (int**)malloc(m * sizeof(int*));

for (int i = 0; i < m; i++) {
    dp[i] = (int*)malloc(n * sizeof(int));
}
```

The first allocation reserves space for `m` row pointers.

The loop then allocates `n` integers for each row.

### C Implementation

```c
#include <stdlib.h>

int countPyramids(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize;
    int n = gridColSize[0];

    int** dp = (int**)malloc(m * sizeof(int*));

    for (int i = 0; i < m; i++) {
        dp[i] = (int*)malloc(n * sizeof(int));
    }

    int res = 0;

    // Inverted pyramids: top to bottom
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {

            if (grid[i][j] == 0) {
                dp[i][j] = -1;
            }
            else if (i == 0 || j == 0 || j == n - 1) {
                dp[i][j] = 0;
            }
            else {
                int minVal = dp[i - 1][j - 1];

                if (dp[i - 1][j] < minVal)
                    minVal = dp[i - 1][j];

                if (dp[i - 1][j + 1] < minVal)
                    minVal = dp[i - 1][j + 1];

                dp[i][j] = minVal + 1;
                res += dp[i][j];
            }
        }
    }

    // Upright pyramids: bottom to top
    for (int i = m - 1; i >= 0; i--) {
        for (int j = 0; j < n; j++) {

            if (grid[i][j] == 0) {
                dp[i][j] = -1;
            }
            else if (i == m - 1 || j == 0 || j == n - 1) {
                dp[i][j] = 0;
            }
            else {
                int minVal = dp[i + 1][j - 1];

                if (dp[i + 1][j] < minVal)
                    minVal = dp[i + 1][j];

                if (dp[i + 1][j + 1] < minVal)
                    minVal = dp[i + 1][j + 1];

                dp[i][j] = minVal + 1;
                res += dp[i][j];
            }
        }
    }

    // Release allocated memory
    for (int i = 0; i < m; i++) {
        free(dp[i]);
    }

    free(dp);

    return res;
}
```

### Understanding the C Minimum Calculation

Python provides the built-in `min()` function.

C does not provide an equivalent standard function for three integers, so we calculate the minimum manually.

```c
int minVal = dp[i - 1][j - 1];

if (dp[i - 1][j] < minVal)
    minVal = dp[i - 1][j];

if (dp[i - 1][j + 1] < minVal)
    minVal = dp[i - 1][j + 1];
```

We initialize `minVal` using the first neighbor, then compare the remaining two values.

Finally:

```c
dp[i][j] = minVal + 1;
```

This is the same recurrence used in Python.

### Important: Memory Management in C

Because we use `malloc()`, we must release the allocated memory.

First, free each row:

```c
for (int i = 0; i < m; i++) {
    free(dp[i]);
}
```

Then free the array of row pointers:

```c
free(dp);
```

This prevents a memory leak.

---

## 10. Final Complexity Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute force | O(m * n * k²) | O(1) |
| DFS + Cache | O(m * n) | O(m * n) |
| Python DP | O(m * n) | O(m * n) |
| C DP | O(m * n) | O(m * n) |

Here, `k = min(m, n)`.

The DFS and DP approaches both perform O(m * n) calculations, but DP avoids recursion overhead and potential recursion-depth limitations.

## 11. Key Takeaways

1. **Count shapes by apex and height.** A single apex can contribute multiple pyramids because different heights are counted separately.

2. **Use the weakest supporting cell.** The `min()` operation ensures that all three required neighboring positions can support the next layer.

3. **Understand the meaning of the DP state.** DFS stores maximum height, while the iterative DP stores maximum height minus one, which is directly the number of valid pyramids contributed by that apex.

4. **Loop direction follows dependencies.** Inverted pyramids depend on the previous row, so process top to bottom. Upright pyramids depend on the next row, so process bottom to top.

5. **Reuse memory when calculations are independent.** Once inverted pyramids have been counted, we can overwrite the same DP matrix for upright pyramids.

6. **The recurrence stays the same when changing languages.** Moving from Python to C requires changing memory allocation and minimum calculations, not the underlying DP logic.

The biggest lesson from this problem is recognizing that we don't need to enumerate every possible pyramid. By calculating the maximum supported height at every apex, we can count all valid pyramid heights in constant time per cell.