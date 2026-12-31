# [1791. Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/)

## Problem

We are given an undirected star graph consisting of `n` nodes labeled from `1` to `n` and `n - 1` edges.

A star graph has one central node that is directly connected to every other node.

Our task is to find and return the center node.

## Intuition

The important property of a star graph is that **every edge must contain the center node**.

For example, consider this graph:

```text
       1
       |
       2
      / \
     3   4
```

The center is node `2`.

Every edge contains node `2`:

- `[1, 2]`
- `[2, 3]`
- `[2, 4]`

Since every edge must contain the center, we don't need to examine all the edges.

We only need to compare the first two edges.

### Why are two edges enough?

Consider:

```python
edges = [[1, 2], [2, 3], [2, 4]]
```

The first edge contains nodes `1` and `2`.

The second edge contains nodes `2` and `3`.

The common node is `2`.

Because both edges must contain the center, their common node can only be the center.

There are two possibilities:

1. If the first node of the first edge appears in the second edge, that node is the center.
2. Otherwise, the second node of the first edge must be the center.

This gives us a constant-time solution without building an adjacency list or traversing the graph.

## Approach

1. Take the first two edges.
2. Compare the first node of the first edge with both nodes of the second edge.
3. If a match is found, return that node.
4. Otherwise, return the second node of the first edge.

## Python Solution

```python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first, second = edges[0], edges[1]

        if first[0] == second[0] or first[0] == second[1]:
            return first[0]
        else:
            return first[1]
```

## C Solution

```c
int findCenter(int** edges, int edgesSize, int* edgesColSize) {
    int first = edges[0][1];

    if (first == edges[1][0] || first == edges[1][1])
        return first;

    return edges[0][0];
}
```

## Complexity Analysis

Let `n` be the number of nodes in the graph.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(1) | Only the first two edges are accessed and compared. |
| Space | O(1) | No additional data structures are created. |

## Notes

- A star graph always has exactly one center node.
- Every edge in a star graph contains the center.
- Comparing just two edges is sufficient because their only common node must be the center.
- There is no need for DFS, BFS, an adjacency list, or a degree-counting array.

**Key takeaway:** Sometimes understanding a problem's structural property can eliminate the need for a graph traversal entirely.