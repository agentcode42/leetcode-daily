# 1203. Sort Items by Groups Respecting Dependencies

**Difficulty:** Hard  
**Topics:** Graph, Topological Sort, BFS, Kahn's Algorithm  
**Problem:** [LeetCode 1203](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/)

## 1. Problem Summary

We are given:

- `n`: the number of items, numbered from `0` to `n - 1`.
- `m`: the number of existing groups, numbered from `0` to `m - 1`.
- `group[i]`: the group containing item `i`. A value of `-1` means that item does not belong to an existing group.
- `beforeItems[i]`: a list of items that must appear before item `i` in the final ordering.

We need to return an ordering that satisfies **both** conditions:

1. All items belonging to the same group must appear next to each other. A group cannot be split into separate parts by items from another group.
2. Every dependency in `beforeItems` must be respected. If item `a` appears in `beforeItems[b]`, then `a` must appear before `b`.

There may be multiple valid answers. We can return any one of them. If no valid ordering exists, return an empty list.

The difficulty is that we must satisfy item dependencies while also keeping each group together.

### Constraints to keep in mind

- `1 <= m <= n <= 3 * 10^4`
- `group` and `beforeItems` both have length `n`.
- Each group value is either `-1` or an ID from `0` through `m - 1`.
- An item cannot depend on itself.
- A `beforeItems[i]` list does not contain duplicate items.
- A group is allowed to contain no items.

---

## 2. Why One Topological Sort Is Not Enough

A normal topological sort of all items can satisfy every dependency, but it does not guarantee that items from the same group remain next to each other.

For example, imagine:

- Group A contains items `0` and `1`.
- Group B contains items `2` and `3`.
- Item `0` must come before item `2`.
- Item `3` must come before item `1`.

The dependencies are:

```text
0 (A) -> 2 (B)
3 (B) -> 1 (A)
```

If we put all of Group A first, the second dependency is violated. If we put all of Group B first, the first dependency is violated.

We cannot solve this by splitting either group. Therefore, we need to reason about the order of groups as well as the order of items inside each group.

The key idea is to build **two separate dependency graphs**:

- A **group graph**, which determines the order of groups.
- An **item graph**, which determines the order of items inside each group.

We topologically sort the group graph first. Then we topologically sort the items of each group and append those items in the group order.

---

## 3. Step One: Give Every Ungrouped Item Its Own Group

An item with `group[i] == -1` does not belong to any existing group.

For this problem, each such item must behave like a group containing exactly one item. We must not put all `-1` items into one shared group, because they are not required to stay together.

We assign a new, unique group ID to every ungrouped item:

```python
for i in range(n):
    if group[i] == -1:
        group[i] = m
        m += 1
```

For example:

```python
group = [2, 0, -1, 3, 0]
```

becomes:

```python
group = [2, 0, 5, 3, 0]
```

Item `2` receives group `5`. If another item had `-1`, it would receive group `6`, and so on.

After this step, every item belongs to exactly one group. The updated `m` is now the total number of group IDs, including the newly created single-item groups.

---

## 4. Step Two: Collect the Items of Each Group

We create a dictionary where the key is a group ID and the value is a list of the items in that group:

```python
groups = defaultdict(list)

for i in range(n):
    groups[group[i]].append(i)
```

For the example:

```python
group = [2, 0, 5, 3, 0]
```

we get:

```python
groups = {
    0: [1, 4],
    2: [0],
    3: [3],
    5: [2]
}
```

Groups `1` and `4` have no items. This is allowed: the problem explicitly allows groups to be empty. We will include all group IDs in the group-level topological sort, but skip empty groups when building the final answer.

---

## 5. Step Three: Build Two Graphs and Two Indegree Arrays

We create these structures:

```python
group_graph = defaultdict(set)
item_graph = defaultdict(list)

group_indegree = [0] * m
item_indegree = [0] * n
```

### What is an edge?

`beforeItems[i]` lists the items that must appear before item `i`.

Therefore, for every `before` in `beforeItems[i]`, the directed edge must point from the prerequisite to the dependent item:

```text
before -> i
```

This direction is important. The edge must point from the item that has to come first to the item that depends on it.

### What does indegree mean?

The indegree of a node is the number of incoming edges to that node. Here, it represents the number of prerequisites that have not yet been processed.

A node with indegree `0` has no remaining prerequisites, so it is safe to add to the topological ordering.

We need two indegree arrays because the two graphs contain different kinds of nodes:

- `group_indegree[g]` counts incoming dependencies for group `g`.
- `item_indegree[i]` counts incoming dependencies for item `i`.

### Convert each item dependency into the correct graph edge

We examine every item and every prerequisite:

```python
for i in range(n):
    for before in beforeItems[i]:
        if group[before] == group[i]:
            # Both items belong to the same group.
            item_graph[before].append(i)
            item_indegree[i] += 1
        else:
            # The items belong to different groups.
            g1 = group[before]
            g2 = group[i]

            if g2 not in group_graph[g1]:
                group_graph[g1].add(g2)
                group_indegree[g2] += 1
```

There are two cases.

#### Case A: Both items belong to the same group

Suppose item `4` must come before item `1`, and both are in group `0`.

We add this edge to the item graph:

```text
4 -> 1
```

We also increase `item_indegree[1]` by one.

This dependency controls the order **inside** group `0`.

#### Case B: The items belong to different groups

Suppose item `2` belongs to group `5`, item `0` belongs to group `2`, and item `2` must come before item `0`.

Since the two items are in different groups, we add a dependency between their groups:

```text
Group 5 -> Group 2
```

We increase `group_indegree[2]` by one.

This means that the entire Group 5 block must be placed before the entire Group 2 block.

### Why use a set for `group_graph`?

Different item dependencies can produce the same group dependency.

For example:

```text
Item 2 in Group A -> Item 5 in Group B
Item 3 in Group A -> Item 6 in Group B
```

Both imply the same group-level edge:

```text
Group A -> Group B
```

We only want to add that group edge once. Otherwise, the group indegree would be increased more than once for the same edge, even though the adjacency set would contain only one copy. The `if g2 not in group_graph[g1]` check keeps the graph and indegree consistent.

We use a `list` for `item_graph` because each item dependency is an individual edge. The problem guarantees that `beforeItems[i]` does not contain duplicate items.

---

## 6. Step Four: Topologically Sort a Graph Using Kahn's Algorithm

We can use the same function for both graphs. The only difference is which graph, indegree array, and node collection we pass to it.

```python
def topo(graph, indegree, nodes):
    q = deque()
    result = []

    for node in nodes:
        if indegree[node] == 0:
            q.append(node)

    while q:
        node = q.popleft()
        result.append(node)

        for nei in graph[node]:
            indegree[nei] -= 1

            if indegree[nei] == 0:
                q.append(nei)

    if len(result) != len(nodes):
        return []

    return result
```

### How the function works

1. Add every node whose indegree is `0` to the queue. These nodes have no remaining prerequisites.
2. Remove a node from the front of the queue and add it to `result`.
3. Visit all its outgoing neighbors. Since the current node has now been processed, decrease each neighbor's indegree by one.
4. When a neighbor's indegree becomes `0`, add it to the queue. All of its prerequisites have now been processed.
5. Continue until the queue is empty.

### How does this detect a cycle?

A cycle means that the nodes in that cycle are waiting on one another. None of them can reach indegree `0`, so Kahn's algorithm cannot process all nodes.

At the end:

```python
if len(result) != len(nodes):
    return []
```

If fewer nodes were processed than the number of nodes supplied, the graph contains a cycle. There is no valid topological ordering.

For example:

```text
0 -> 1 -> 2 -> 0
```

Every node has an incoming edge from another node in the cycle. No node can enter the queue, so the result is incomplete.

---

## 7. Step Five: Sort the Groups First

Now we topologically sort the group graph:

```python
group_order = topo(group_graph, group_indegree, range(m))

if len(group_order) != m:
    return []
```

We pass `range(m)` because the group graph uses group IDs as its nodes.

This ordering tells us which group block must appear before another group block.

If the group graph contains a cycle, there is no way to keep groups together while satisfying all cross-group dependencies. We return an empty list immediately.

We include empty group IDs in this sort. Empty groups have no item dependencies and do not contribute any items to the final answer. They can safely be skipped later.

---

## 8. Step Six: Sort Items Inside Each Group

Once we know the group order, we process groups one at a time:

```python
answer = []

for g in group_order:
    if not groups[g]:
        continue

    items = topo(item_graph, item_indegree, groups[g])

    if len(items) != len(groups[g]):
        return []

    answer.extend(items)
```

For every group:

1. If it has no items, skip it. An empty group is not a cycle.
2. Otherwise, run topological sort on the items in that group.
3. If not all its items can be processed, that group's item dependencies contain a cycle. Return an empty list.
4. Append the sorted items to the answer.

### Why pass `groups[g]` to `topo()`?

The `nodes` argument tells the function which nodes belong to the current topological-sort operation.

For the group graph, `nodes` is all group IDs.

For an item graph operation, `nodes` is only the items belonging to the current group. This ensures that each group's internal ordering is checked separately.

### Why can we reuse `item_indegree` for every group?

All edges in `item_graph` connect items from the same group. There are no item-graph edges between two different groups.

Therefore, sorting one group only decreases indegrees of items in that same group. It does not change the indegrees of items in other groups.

Each item belongs to exactly one group, and each group is processed once, so sharing the `item_indegree` array is safe.

### Why does appending preserve the group condition?

We append all sorted items of one group together before moving to the next group.

That means no other group's items can appear between two items from the current group. The items stay contiguous in the final answer.

---

## 9. Full Walkthrough Using the Test Case

Consider this input:

```python
n = 5
m = 5
group = [2, 0, -1, 3, 0]
beforeItems = [[2, 1, 3], [2, 4], [], [], []]
```

### Step A: Assign a group to item 2

Item `2` has group `-1`, so we give it the new group ID `5`:

```python
group = [2, 0, 5, 3, 0]
m = 6
```

### Step B: Collect items by group

```python
groups = {
    0: [1, 4],
    2: [0],
    3: [3],
    5: [2]
}
```

Groups `1` and `4` are empty.

### Step C: Translate the dependencies

Remember that `beforeItems[i]` contains prerequisites of item `i`.

For item `0`:

```python
beforeItems[0] = [2, 1, 3]
```

This gives:

- `2 -> 0`: group `5 -> 2` (different groups).
- `1 -> 0`: group `0 -> 2` (different groups).
- `3 -> 0`: group `3 -> 2` (different groups).

For item `1`:

```python
beforeItems[1] = [2, 4]
```

This gives:

- `2 -> 1`: group `5 -> 0` (different groups).
- `4 -> 1`: item `4 -> 1` (same group, group `0`).

So the group-level dependencies are:

```text
Group 5 -> Group 2
Group 0 -> Group 2
Group 3 -> Group 2
Group 5 -> Group 0
```

And the item-level dependency inside Group `0` is:

```text
Item 4 -> Item 1
```

### Step D: Sort the groups

One valid group order is:

```python
[1, 3, 4, 5, 0, 2]
```

Groups `1` and `4` are empty, so they add no items to the answer.

The non-empty groups are processed in this order:

```text
Group 3 -> Group 5 -> Group 0 -> Group 2
```

This satisfies all group-level dependencies:

- Group `5` comes before Group `0` and Group `2`.
- Group `0` comes before Group `2`.
- Group `3` comes before Group `2`.

### Step E: Sort items inside each group

- Group `3` contains `[3]`, so its order is `[3]`.
- Group `5` contains `[2]`, so its order is `[2]`.
- Group `0` contains `[1, 4]`, but `4` must come before `1`, so its order is `[4, 1]`.
- Group `2` contains `[0]`, so its order is `[0]`.

Append these blocks:

```text
[3] + [2] + [4, 1] + [0]
```

Final result:

```python
[3, 2, 4, 1, 0]
```

This satisfies both requirements: each group's items stay together, and every prerequisite appears before the item that depends on it.

---

## 10. Complete Python Solution

```python
from collections import defaultdict, deque

class Solution:
    def sortItems(
        self,
        n: int,
        m: int,
        group: list[int],
        beforeItems: list[list[int]]
    ) -> list[int]:

        # 1. Give every ungrouped item its own unique group.
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 2. Collect items belonging to each group.
        groups = defaultdict(list)
        for i in range(n):
            groups[group[i]].append(i)

        # 3. Create the group graph and item graph.
        group_graph = defaultdict(set)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        # 4. Build both graphs from the item dependencies.
        for i in range(n):
            for before in beforeItems[i]:
                if group[before] == group[i]:
                    # Same group: preserve the item-level dependency.
                    item_graph[before].append(i)
                    item_indegree[i] += 1
                else:
                    # Different groups: create a dependency between groups.
                    g1 = group[before]
                    g2 = group[i]

                    # Count each group-to-group edge only once.
                    if g2 not in group_graph[g1]:
                        group_graph[g1].add(g2)
                        group_indegree[g2] += 1

        # 5. Reusable Kahn's algorithm for topological sorting.
        def topo(graph, indegree, nodes):
            q = deque()
            result = []

            # Start with nodes that have no remaining prerequisites.
            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            while q:
                node = q.popleft()
                result.append(node)

                # Processing this node removes one prerequisite
                # from each of its outgoing neighbors.
                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            # If some nodes could not be processed, a cycle exists.
            if len(result) != len(nodes):
                return []

            return result

        # 6. Topologically sort all groups.
        group_order = topo(group_graph, group_indegree, range(m))

        if len(group_order) != m:
            return []

        # 7. Sort the items inside each group, then append each group
        #    as one consecutive block.
        answer = []

        for g in group_order:
            # Empty groups are valid; they simply contribute no items.
            if not groups[g]:
                continue

            items = topo(item_graph, item_indegree, groups[g])

            # A shorter result means an item-level cycle was found.
            if len(items) != len(groups[g]):
                return []

            answer.extend(items)

        return answer
```

---

## 11. Complexity Analysis

Let:

- `n` be the number of items.
- `m` be the original number of groups.
- `E` be the total number of item dependency relationships, meaning the sum of the lengths of all lists in `beforeItems`.
- `m'` be the number of groups after assigning a unique group to each ungrouped item.

### Time Complexity: `O(n + m' + E)`

- Assigning unique groups: `O(n)`.
- Building the `groups` dictionary: `O(n)`.
- Building both graphs: `O(n + E)`.
- Topologically sorting the group graph: `O(m' + E)` in the worst case.
- Topologically sorting all item groups combined: `O(n + E)`.

Every node and edge is processed only a constant number of times. Since the number of created groups is at most `m + n`, and the problem has `m <= n`, this is linear in the input size:

**Overall time: `O(n + m + E)`, commonly simplified to `O(n + E)` under the given constraints.**

### Space Complexity: `O(n + m' + E)`

We store:

- The group-to-items dictionary: `O(n)`.
- The group graph and its indegree array: `O(m' + E)`.
- The item graph and its indegree array: `O(n + E)`.
- The queue and topological-order results: at most `O(n + m')`.

**Overall space: `O(n + m' + E)`.**

---

## 12. Important Details and Common Mistakes

### Mistake 1: Putting all `-1` items into one group

Wrong: all ungrouped items would then be forced to stay together.

Correct: each ungrouped item receives its own unique group ID.

### Mistake 2: Reversing the dependency direction

If item `a` is in `beforeItems[b]`, the edge must be `a -> b`, not `b -> a`.

### Mistake 3: Building only an item graph

A global item ordering can split a group apart. We also need the group graph to enforce group-level ordering.

### Mistake 4: Building only a group graph

Knowing the order of groups does not tell us the correct order of items inside each group. Same-group dependencies must be retained in the item graph.

### Mistake 5: Counting the same group edge more than once

Several item dependencies can imply the same group dependency. The set and membership check ensure that the group indegree is incremented only once per unique group edge.

### Mistake 6: Treating an empty group as a cycle

An empty group produces an empty item ordering, which is valid. Skip it before checking whether the item-level topological sort found a cycle.

### Mistake 7: Forgetting that topological sort changes indegree

The `topo()` function decreases the indegree array passed to it. This is safe here because:

- The group graph is sorted only once.
- Each item belongs to exactly one group.
- Item-graph edges never connect different groups.
- Each group's items are sorted only once.

### Mistake 8: Checking only whether the result is truthy

A result list can be empty for more than one reason. Comparing the number of processed nodes with the number of input nodes makes cycle detection explicit:

```python
if len(result) != len(nodes):
    return []
```

---

## 13. Final Takeaway

This problem is not just a normal topological sort. It is a **topological sort at two different levels**.

1. The group graph answers: **Which group must come before which other group?**
2. The item graph answers: **In what order must the items inside one group appear?**

First, sort the groups. Then sort the items inside each group. Finally, concatenate each group's sorted items in group order.

A cycle in either graph makes a valid answer impossible.

The central insight is to convert every dependency into either an item-to-item edge (when both items share a group) or a group-to-group edge (when they belong to different groups). This lets us satisfy both the dependency requirement and the requirement that each group stays together.
