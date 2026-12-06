# 2097. Valid Arrangement of Pairs

[LeetCode 2097 – Valid Arrangement of Pairs](https://leetcode.com/problems/valid-arrangement-of-pairs/)

## Problem Summary

You are given a list of directed pairs. Each pair `[u, v]` represents a directed edge from `u` to `v`.

Rearrange the pairs so that:

- Every given pair is used exactly once.
- The second number of each pair is the first number of the next pair.

For example, after `[1, 2]`, the next pair must start with `2`.

The important detail is that **we must use every edge exactly once**. We are allowed to visit the same number (vertex) multiple times.

## Main Observation: This Is an Eulerian Path Problem

Think of every pair as a directed edge:

- The first value is the source vertex.
- The second value is the destination vertex.

We need a path that uses every directed edge exactly once. This is called an **Eulerian path** in a directed graph.

It is important to distinguish between visiting vertices and using edges. A vertex can appear many times in the answer, but each input pair must be consumed only once.

## 1. Build the Graph and Count Degrees

We use an adjacency list to store all outgoing edges from each vertex:

```python
graph = defaultdict(list)
indegree = defaultdict(int)
outdegree = defaultdict(int)

for s, e in pairs:
    graph[s].append(e)
    outdegree[s] += 1
    indegree[e] += 1
```

For every pair `[s, e]`:

- Add `e` to `graph[s]`, because we can travel from `s` to `e`.
- Increase `outdegree[s]`, because `s` has one more outgoing edge.
- Increase `indegree[e]`, because `e` has one more incoming edge.

We use a list instead of `graph[s] = e` because one vertex can have multiple outgoing edges. A list also preserves duplicate edges: if the same pair appears more than once, each copy must be used.

### Finding the starting vertex

For a directed graph that has a valid Eulerian path:

- The starting vertex has exactly one more outgoing edge than incoming edges.
- The ending vertex has exactly one more incoming edge than outgoing edges.
- Every other vertex has equal incoming and outgoing degrees.

So we initially choose the first pair's source. Then we look for a vertex with more outgoing than incoming edges:

```python
start = pairs[0][0]

for node in outdegree:
    if outdegree[node] > indegree[node]:
        start = node
        break
```

If an Eulerian path has different start and end vertices, this finds its start. If the graph forms an Eulerian circuit, every vertex has equal incoming and outgoing degrees, so the fallback `pairs[0][0]` is a valid starting vertex.

## 2. The Key Algorithm: Hierholzer's Algorithm

We use **Hierholzer's algorithm** to construct the Eulerian path.

The central idea is:

1. Start from the chosen vertex.
2. Follow an unused outgoing edge.
3. Continue until the current vertex has no unused outgoing edges.
4. Only then add that vertex to the path.
5. Reverse the collected path at the end.

The most important part is step 4. We do **not** add a vertex to the answer as soon as we reach it. We add it only after all of its outgoing edges have been used.

This delayed addition is what allows the algorithm to handle branches and cycles correctly.

---

## Solution 1: Recursive DFS

```python
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for s, e in pairs:
            graph[s].append(e)
            outdegree[s] += 1
            indegree[e] += 1

        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node] > indegree[node]:
                start = node
                break

        path = []

        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)
            path.append(node)

        dfs(start)
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
```

### How the recursive DFS works

Look at these lines:

```python
while graph[node]:
    nxt = graph[node].pop()
    dfs(nxt)

path.append(node)
```

For the current vertex:

- `while graph[node]` checks whether it still has an unused outgoing edge.
- `pop()` takes one destination from its adjacency list. Removing it means that edge has now been used.
- `dfs(nxt)` explores from that destination before the current call continues.
- When no outgoing edges remain, `path.append(node)` adds the current vertex to the path.

Because we append after exploring the outgoing edges, this is a **postorder DFS**.

We do not use a `visited` set. Visiting a vertex again is allowed; what matters is that each edge is removed from the adjacency list exactly once.

### Why do we reverse `path`?

A vertex is appended only after all of its outgoing edges have been explored. Therefore, the nodes are collected in the reverse of the final arrangement.

Reversing the list restores the correct order. We then turn consecutive vertices into pairs.

---

## Solution 2: Iterative DFS Using a Stack

The recursive DFS can also be written with an explicit stack. This follows the same logic, but avoids Python's recursion-depth limit.

```python
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for s, e in pairs:
            graph[s].append(e)
            outdegree[s] += 1
            indegree[e] += 1

        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node] > indegree[node]:
                start = node
                break

        path = []
        stack = [start]

        while stack:
            node = stack[-1]

            if graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())

        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
```

### How the iterative version works

The stack represents the current route we are exploring.

```python
node = stack[-1]
```

We inspect the vertex at the top of the stack without removing it.

**Case 1: The vertex has an unused outgoing edge.**

```python
nxt = graph[node].pop()
stack.append(nxt)
```

Consume one edge and move to its destination by pushing that destination onto the stack. This is the iterative equivalent of calling `dfs(nxt)`.

**Case 2: The vertex has no unused outgoing edges.**

```python
path.append(stack.pop())
```

We cannot continue from this vertex, so we remove it from the stack and append it to `path`. This is the iterative equivalent of reaching the end of the recursive DFS call and executing `path.append(node)`.

After the stack becomes empty, reverse `path` and convert consecutive vertices into pairs, just as in the recursive version.

### How the two versions correspond

| Recursive DFS | Iterative DFS |
|---|---|
| `dfs(nxt)` | `stack.append(nxt)` |
| Return from a call after all edges are used | Pop the vertex after all edges are used |
| `path.append(node)` | `path.append(stack.pop())` |
| `path.reverse()` | `path.reverse()` |

Both versions implement the same postorder edge traversal. The iterative version simulates the recursive call stack explicitly.

---

## Dry Run: Why Do We Append First and Reverse Later?

Consider:

```python
pairs = [[1, 2], [1, 3], [2, 1], [3, 4]]
```

The directed edges are:

```text
1 -> 2
1 -> 3
2 -> 1
3 -> 4
```

The degree counts are:

| Vertex | Incoming | Outgoing |
|---|---:|---:|
| 1 | 1 | 2 |
| 2 | 1 | 1 |
| 3 | 1 | 1 |
| 4 | 1 | 0 |

Vertex `1` has one more outgoing edge than incoming edges, so we start at `1`.

The adjacency list for vertex `1` contains `[2, 3]`. Since we use `pop()`, the algorithm takes `3` first.

### Recursive traversal

The calls and appends happen in this order:

| Action | Current result (`path`) | Explanation |
|---|---|---|
| Start at `1`, take `1 -> 3` | `[]` | Explore from `3` first |
| From `3`, take `3 -> 4` | `[]` | Explore from `4` |
| `4` has no outgoing edge | `[4]` | Append `4` after finishing it |
| `3` has no remaining outgoing edge | `[4, 3]` | Append `3` when its DFS call finishes |
| Return to `1`, take `1 -> 2` | `[4, 3]` | The other edge from `1` still needs to be used |
| From `2`, take `2 -> 1` | `[4, 3]` | Visit vertex `1` again |
| This visit to `1` has no unused edge | `[4, 3, 1]` | Append this visit to `1` |
| `2` has no remaining outgoing edge | `[4, 3, 1, 2]` | Append `2` |
| Original DFS call for `1` finishes | `[4, 3, 1, 2, 1]` | Append the original visit to `1` |

At this point:

```python
path = [4, 3, 1, 2, 1]
```

This order is backwards. Reverse it:

```python
path = [1, 2, 1, 3, 4]
```

Now take every two consecutive vertices to rebuild the pairs:

```python
[
    [1, 2],
    [2, 1],
    [1, 3],
    [3, 4]
]
```

Every original edge is used exactly once, and the end of each pair matches the start of the next pair.

### The key point from the dry run

When the traversal reaches `4`, it cannot go further, so `4` is appended. Then `3` is appended. But vertex `1` still has another unused edge, so the traversal returns to `1` and explores that edge before the original call to `1` is appended.

That is why we must append vertices **after** consuming their outgoing edges, then reverse the collected path.

---

## Why We Do Not Use a `visited` Set

In many DFS problems, we mark a vertex as visited to avoid processing it again. That would be incorrect here.

For example, the valid arrangement can visit vertex `1` more than once:

```text
1 -> 2 -> 1 -> 3 -> 4
```

We are allowed to revisit `1`. The restriction is on edges, not vertices.

Instead, this line marks an edge as used by removing it from the graph:

```python
nxt = graph[node].pop()
```

Each stored edge is popped once, so every input pair is used once. This also handles duplicate pairs correctly because duplicate edges are stored as separate list entries.

## Correctness Intuition

1. **No edge is reused:** Every traversal removes an edge with `pop()`. Once removed, that edge cannot be taken again.
2. **No reachable edge is skipped:** At each vertex, the `while` loop (recursive version) or stack loop (iterative version) continues while an outgoing edge remains.
3. **The path is assembled in the right order:** A vertex is added only after all its outgoing edges have been consumed. This postorder collection, followed by reversal, is the construction used by Hierholzer's algorithm to join the explored parts into one Eulerian path.
4. **The result contains every pair:** The graph starts with one entry for every input pair, and every entry is consumed exactly once. The resulting vertex path therefore has `len(pairs) + 1` vertices and produces exactly `len(pairs)` consecutive pairs.

The problem guarantees that a valid arrangement exists, so the directed graph has the required Eulerian-path structure.

## Complexity Analysis

Let `E` be the number of input pairs.

| Operation | Time |
|---|---:|
| Build adjacency list and degree counts | `O(E)` |
| Find the starting vertex | `O(E)` |
| Consume every edge during DFS | `O(E)` |
| Reverse the path and build the result | `O(E)` |
| **Total** | **`O(E)`** |

**Time Complexity: `O(E)`** — every edge is inserted once, removed once, and processed a constant number of times.

**Space Complexity: `O(E)`** — the adjacency list, path, and DFS stack/call stack can each contain up to `O(E)` entries.

## Which Version Should Be Used?

Both solutions use the same algorithm and have the same `O(E)` time complexity.

- **Recursive DFS:** Easier to read when learning the postorder idea. However, a long traversal can exceed Python's recursion limit.
- **Iterative DFS:** Uses an explicit stack and avoids recursion-depth errors. This is the safer choice for a large input in Python.

The iterative version is therefore the more practical submission choice, while the recursive version is useful for understanding the DFS logic.

## Final Takeaway

This problem is not solved by marking vertices as visited or by taking one greedy path and stopping. It requires using every directed edge exactly once.

The main idea is **Hierholzer's algorithm**:

- Find the correct starting vertex using in-degree and out-degree.
- Consume outgoing edges using DFS.
- Add a vertex only after all its outgoing edges are exhausted.
- Reverse the postorder path.
- Convert consecutive vertices back into the required pairs.

The recursive and iterative implementations are two ways of performing the same traversal.
