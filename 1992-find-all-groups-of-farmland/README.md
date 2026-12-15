# [1992. Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland/)

## Problem

Given a binary matrix `land`, each group of farmland is a rectangular region of `1`s. Find every group and return its top-left and bottom-right coordinates in the form:


[topRow, leftCol, bottomRow, rightCol]


The groups do not touch each other, and each group forms a complete rectangle.

## Intuition

Because every farmland group is a rectangle, we do not need DFS or BFS to explore every cell individually.

When scanning the matrix from top to bottom and left to right, the first unvisited `1` belonging to a group must be its **top-left corner**.

Starting from that cell `(i, j)`:

1. **Find the bottom row:** Keep moving downward along column `j` while the cells contain `1`. The last such row is `r2`.
2. **Find the right column:** Starting from `(r2, j)`, keep moving right while the cells contain `1`. The last such column is `c2`.
3. The complete farmland rectangle is therefore bounded by `(i, j)` and `(r2, c2)`.
4. Record these four coordinates, then change every cell in that rectangle to `0`. This prevents the same group from being found again.

The rectangular shape and the fact that different groups do not touch make these two boundary scans sufficient.

## Python Solution

```python
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        row, col = len(land), len(land[0])
        res = []

        for i in range(row):
            for j in range(col):
                if land[i][j] == 0:
                    continue

                r1, c1, r2, c2 = i, j, i, j

                # Find the bottom boundary along the first column.
                for r in range(r1, row):
                    if land[r][c1]:
                        r2 = r
                    else:
                        break

                # Find the right boundary along the bottom row.
                for c in range(c1, col):
                    if land[r2][c]:
                        c2 = c
                    else:
                        break

                res.append([r1, c1, r2, c2])

                # Mark this entire farmland group as visited.
                for r in range(r1, r2 + 1):
                    for c in range(c1, c2 + 1):
                        land[r][c] = 0

        return res
```

## C Solution

```c
#include <stdlib.h>

int** findFarmland(int** land, int landSize, int* landColSize,
                   int* returnSize, int** returnColumnSizes) {
    int row = landSize, col = landColSize[0];

    // Allocate the maximum possible number of result rows.
    int** res = malloc(row * col * sizeof(int*));

    // Store all four coordinates for every possible group
    // in one contiguous block of memory.
    int* data = malloc(row * col * 4 * sizeof(int));

    // Make each result-row pointer point to its own block of 4 integers.
    for (int i = 0; i < row * col; i++) {
        res[i] = data + i * 4;
    }

    int count = 0;

    for (int i = 0; i < row; i++) {
        for (int j = 0; j < col; j++) {
            if (land[i][j] == 0) continue;

            int r1 = i, r2 = i;
            int c1 = j, c2 = j;

            // Find the bottom boundary along the first column.
            for (int r = r1; r < row; r++) {
                if (land[r][c1]) r2 = r;
                else break;
            }

            // Find the right boundary along the bottom row.
            for (int c = c1; c < col; c++) {
                if (land[r2][c]) c2 = c;
                else break;
            }

            // Store [topRow, leftCol, bottomRow, rightCol].
            res[count][0] = r1;
            res[count][1] = c1;
            res[count][2] = r2;
            res[count][3] = c2;
            count++;

            // Mark this entire farmland group as visited.
            for (int r = r1; r <= r2; r++) {
                for (int c = c1; c <= c2; c++) {
                    land[r][c] = 0;
                }
            }
        }
    }

    *returnSize = count;

    // Every result row contains exactly four integers.
    *returnColumnSizes = malloc(count * sizeof(int));
    for (int i = 0; i < count; i++) {
        (*returnColumnSizes)[i] = 4;
    }

    return res;
}
```

## Complexity Analysis

Let `m` be the number of rows, `n` the number of columns, and `k` the number of farmland groups.

- **Time Complexity: `O(m * n)`** — The matrix is scanned once. For each group, the boundary scans and the rectangle-marking loops only traverse cells belonging to that group. Since the groups do not overlap, the total work across all groups is bounded by the number of matrix cells.
- **Auxiliary Space:** `O(k)` for the returned coordinate lists in Python. The C implementation reserves capacity for at most `m * n` groups, so its result storage is `O(m * n)`; the returned column-size array uses `O(k)` space.

## Important Notes

- The algorithm modifies `land` by changing each discovered farmland cell from `1` to `0`.
- Each farmland group contributes exactly one result: its top-left and bottom-right coordinates.
- In the C implementation, `res` contains pointers into the single contiguous `data` allocation. The four integers for result `i` begin at `data + i * 4`.
- The C implementation allocates result capacity for the worst case (`m * n` groups), but `*returnSize` tells the caller how many rows contain valid results.
