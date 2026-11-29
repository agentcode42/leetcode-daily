# 2076. Process Restricted Friend Requests

[LeetCode Problem](https://leetcode.com/problems/process-restricted-friend-requests/)

## Problem Summary

We are given `n` people, a list of restricted pairs, and a sequence of friend requests.

A request between two people can be accepted only if merging their respective friend groups does not cause any restricted pair to become part of the same group.

Once two people become friends, their entire friend groups become connected. Therefore, we cannot check restrictions only between the two people making the request. We must consider everyone already belonging to their groups.

For every request, we return `True` if it can be accepted and `False` otherwise.

## Intuition

We need two things:

1. A way to track connected friend groups.
2. A fast way to check whether merging two groups violates any restriction.

For connectivity, we use **Disjoint Set Union (DSU)**.

For restriction checking, we use **bitmasks**.

We maintain two bitmasks for every DSU root:

- `friends[i]`: Represents everyone currently belonging to the group represented by root `i`.
- `banned[i]`: Represents everyone who is restricted with at least one member of that group.

Each person is represented by one bit.

For example, if a group contains people `{0, 2, 4}`, its membership mask has bits `0`, `2`, and `4` set.

We can check whether two sets have any common elements using a single bitwise AND operation.

```python
friends[u] & banned[v]
```

If the result is nonzero, at least one member of group `u` is restricted with someone in group `v`.

Therefore, merging these groups would violate a restriction.

## The Important Bitmask Invariant

Before understanding the request-processing logic, we need to establish exactly what our two bitmasks represent.

### 1. Friends invariant

For every DSU root `u`:

`friends[u]` contains the bit of every person belonging to that connected component.

Initially:

```python
friends = [1 << j for j in range(n)]
```

Every person starts in their own group, so each mask contains only its own bit.

Whenever two groups merge, we combine their membership masks:

```python
friends[u] |= friends[v]
```

This guarantees that the new root represents everyone from both groups.

### 2. Banned invariant

This is the more interesting part.

For every DSU root `u`:

`banned[u]` contains the bit of every person who is restricted with at least one member of group `u`.

In other words, if even one person in group `u` has a restriction against person `x`, then bit `x` must be set in `banned[u]`.

Notice that this is not simply a list of people directly restricted with the root itself. It represents the combined restrictions of the entire group.

### Why are restrictions stored in both directions?

Consider a restriction:

```python
[0, 2]
```

We initialize it as:

```python
banned[0] |= 1 << 2
banned[2] |= 1 << 0
```

This creates two directed entries:

- `0` has `2` in its banned mask.
- `2` has `0` in its banned mask.

Although the original restriction is an undirected relationship, we represent it using two directed bitmask entries.

This is important because we want to check restrictions from either group's perspective.

### Why is checking only one intersection sufficient?

Suppose we want to merge groups `u` and `v`.

We check:

```python
friends[u] & banned[v]
```

This asks:

**Does group `u` contain anyone who is restricted with a member of group `v`?**

Because every restriction is stored in both directions, any restriction crossing the two groups must appear in `banned[v]` for someone belonging to group `u`.

Therefore, if the intersection is nonzero, a restriction exists between the groups.

If it is zero, there are no restrictions crossing the groups.

We could also check the opposite direction:

```python
friends[v] & banned[u]
```

Both checks are equivalent in terms of detecting a conflict because restrictions are stored symmetrically.

We only need one of them.

### How does the banned invariant survive a merge?

Suppose groups `u` and `v` can safely merge.

Their combined group must contain everyone restricted with either of the original groups.

Therefore:

```python
banned[u] |= banned[v]
```

This combines both sets of restrictions.

Together with:

```python
friends[u] |= friends[v]
```

we preserve both invariants for the newly merged component.

The bitmasks of non-root nodes are no longer used. We always call `find()` before accessing them, ensuring we use the current root's masks.

## Approach

### 1. Initialize DSU

Initially, everyone belongs to their own group.

```python
parent = list(range(n))
```

We use path compression to find the representative of each group.

```python
def find(x):
    if parent[x] == x:
        return x
    parent[x] = find(parent[x])
    return parent[x]
```

### 2. Initialize bitmasks

```python
friends = [1 << j for j in range(n)]
banned = [0] * n
```

Next, process all restrictions:

```python
for x, y in restrictions:
    banned[x] |= 1 << y
    banned[y] |= 1 << x
```

Each restriction is stored in both directions.

### 3. Process friend requests

For every request `[u, v]`, first find their actual group representatives.

```python
u, v = find(u), find(v)
```

Now check whether merging them violates a restriction.

```python
ok = not (friends[u] & banned[v])
```

There are two possibilities.

**Case 1: Intersection is nonzero**

At least one person in group `u` is restricted with someone in group `v`.

We reject the request and do not modify DSU or either bitmask.

**Case 2: Intersection is zero**

No restriction crosses the two groups.

We can safely merge them:

```python
parent[v] = u
friends[u] |= friends[v]
banned[u] |= banned[v]
```

We perform three operations:

1. Make `u` the parent of `v`.
2. Combine the membership masks.
3. Combine the banned masks.

The new group now contains everyone from both previous groups, along with all their restrictions.

## Step-by-Step Simulation

Consider:

```python
n = 5

restrictions = [
    [0, 1],
    [2, 3]
]

requests = [
    [0, 2],
    [2, 4],
    [0, 3],
    [1, 4]
]
```

Initially:

| Person | Group members | Banned people |
|---|---|---|
| 0 | {0} | {1} |
| 1 | {1} | {0} |
| 2 | {2} | {3} |
| 3 | {3} | {2} |
| 4 | {4} | {} |

### Request 1: [0, 2]

We want to merge `{0}` and `{2}`.

- Members of group 0: `{0}`
- People banned by group 2: `{3}`

Their intersection is empty.

Accept the request.

The new group becomes:

- Members: `{0, 2}`
- Banned people: `{1, 3}`

### Request 2: [2, 4]

Person `2` now belongs to the group represented by root `0`.

We are merging `{0, 2}` with `{4}`.

- Members of the first group: `{0, 2}`
- People banned by the second group: `{}`

No intersection exists.

Accept the request.

The new group becomes:

- Members: `{0, 2, 4}`
- Banned people: `{1, 3}`

### Request 3: [0, 3]

We want to merge `{0, 2, 4}` with `{3}`.

- Members of the first group: `{0, 2, 4}`
- People banned by the second group: `{2}`

Their intersection is `{2}`.

Person `2` is restricted with person `3`.

Reject the request.

No DSU or bitmask updates are performed.

### Request 4: [1, 4]

Person `4` belongs to `{0, 2, 4}`.

We check:

- Members of group 1: `{1}`
- People banned by group `{0, 2, 4}`: `{1, 3}`

Their intersection is `{1}`.

Person `1` is restricted with person `0`, who belongs to the other group.

Reject the request.

### Final Result

```python
[True, True, False, False]
```

## Python Solution

```python
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] == x:
                return x
            parent[x] = find(parent[x])
            return parent[x]

        friends = [1 << j for j in range(n)]
        banned = [0] * n

        for x, y in restrictions:
            banned[x] |= 1 << y
            banned[y] |= 1 << x

        res = []

        for u, v in requests:
            u, v = find(u), find(v)

            ok = not (friends[u] & banned[v])

            if ok:
                parent[v] = u
                friends[u] |= friends[v]
                banned[u] |= banned[v]

            res.append(ok)

        return res
```

## Complexity Analysis

Let:

- `n` = number of people.
- `r` = number of restrictions.
- `q` = number of friend requests.

**Initialization:**

- DSU and bitmask initialization: `O(n)`.
- Processing restrictions: `O(r)` bitmask updates.

**Processing requests:**

Each request performs:

- Two DSU lookups.
- One bitmask intersection.
- If accepted, two bitmask unions.

DSU uses path compression. Since we do not use union-by-size or union-by-rank, we should not claim the standard inverse-Ackermann amortized bound.

Python integers are arbitrary precision, so bitwise operations are not strictly constant-time. Their cost depends on the number of machine words needed to represent the masks.

In this problem, the bitmasks are small enough to make these operations very efficient.

## Key Takeaway

The interesting part of this solution is how we maintain information about entire connected components.

- DSU handles connectivity.
- `friends` tracks everyone in a connected component.
- `banned` aggregates all restrictions associated with that component.

By storing restrictions in both directions, we can detect any conflict between two groups with a single bitwise intersection.

Instead of iterating through restrictions for every request, we maintain the information incrementally whenever groups merge.