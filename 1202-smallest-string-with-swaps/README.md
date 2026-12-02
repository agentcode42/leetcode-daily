# 1202. Smallest String With Swaps

[LeetCode 1202 - Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/)

## 1. Problem Summary

We are given:

- A string `s`.
- A list of pairs, where each pair `[a, b]` means that we are allowed to swap the characters at indices `a` and `b`.

We can perform these swaps as many times as we want, in any order.

Our task is to return the lexicographically smallest string that can be obtained.

The important detail is that swaps can be performed repeatedly.

For example, suppose we have:

```python
s = "dcab"
pairs = [[0, 3], [1, 2]]
```

We can swap the characters at indices `0` and `3`:

```text
d c a b
^     ^
b c a d
```

Then swap indices `1` and `2`:

```text
b c a d
  ^ ^
b a c d
```

The resulting string is:

```text
"bacd"
```

However, the interesting part is that we do not need to simulate all possible swaps.

Instead, we can identify groups of indices that can exchange characters with one another, sort the characters inside each group, and put them back in the correct positions.

To do this efficiently, we use **Disjoint Set Union (DSU), also known as Union-Find**.

---

## 2. Understanding the Main Intuition

Consider this example:

```python
s = "dcab"
pairs = [[0, 3], [3, 2], [1, 2]]
```

The allowed swaps are:

- Index 0 can swap with index 3.
- Index 3 can swap with index 2.
- Index 1 can swap with index 2.

Notice something important.

Even though index `0` cannot directly swap with index `1`, they can exchange characters through a sequence of allowed swaps:

```text
0 <-> 3 <-> 2 <-> 1
```

Therefore, all four indices belong to the same connected group.

Because we can perform multiple swaps, every character in this group can eventually move to every position in the group.

This gives us the central observation:

**If two indices belong to the same connected component, we can rearrange their characters in any order.**

We do not need to know the exact sequence of swaps.

We only need to know which indices belong to the same group.

That is exactly what Union-Find helps us discover.

---

## 3. Step One: Initializing the Disjoint Set

```python
n = len(s)
parent = list(range(n))
```

Initially, every index belongs to its own individual group.

For example, if:

```python
s = "dcab"
```

We have four indices:

```text
Index:   0   1   2   3
Char:    d   c   a   b
```

Our initial parent array is:

```python
parent = [0, 1, 2, 3]
```

This means:

```text
0 -> 0
1 -> 1
2 -> 2
3 -> 3
```

Every index is its own parent, which means every index is initially the root of its own group.

Whenever we connect two groups, we update their parent relationships.

---

## 4. Step Two: The Find Operation

```python
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
```

The purpose of `find(x)` is to identify the root of the group containing index `x`.

Why do we need the root?

Because every group is represented by one root. If two indices have the same root, they belong to the same connected component.

Let's understand each part.

### 4.1 Finding the root

```python
while parent[x] != x:
```

If an index is its own parent, it is the root.

For example:

```text
0 -> 2
1 -> 2
2 -> 2
3 -> 3
```

Here:

- `find(0)` returns `2`.
- `find(1)` returns `2`.
- `find(2)` returns `2`.
- `find(3)` returns `3`.

Indices `0`, `1`, and `2` belong to the same group because they all lead to root `2`.

### 4.2 Path halving

This is the particularly interesting part:

```python
parent[x] = parent[parent[x]]
x = parent[x]
```

We are not simply moving upwards through the parent chain.

We are also shortening that chain while searching.

Consider this structure:

```text
0 -> 1 -> 2 -> 3
          |
          3 is the root
```

If we call:

```python
find(0)
```

Initially:

```text
parent[0] = 1
parent[1] = 2
parent[2] = 3
parent[3] = 3
```

The first iteration performs:

```python
parent[0] = parent[parent[0]]
```

This is equivalent to:

```python
parent[0] = parent[1]
```

Therefore:

```text
0 -> 2 -> 3
```

Then:

```python
x = parent[x]
```

Moves `x` from `0` to `2`.

On the next iteration, `2` points directly to `3`, which is the root.

The function returns `3`.

The resulting structure is:

```text
0 -> 2 -> 3
    1 ----> 2
    2 ----> 3
    3 ----> 3
```

The important idea is that **path halving reduces the depth of the tree while finding the root**.

Future searches become faster because fewer parent relationships need to be traversed.

This technique is called path halving, a variation of path compression.

---

## 5. Step Three: Union Operations

Now we process every allowed pair.

```python
for a, b in pairs:
    pa, pb = find(a), find(b)
    if pa != pb:
        parent[pb] = pa
```

The purpose of this loop is to connect indices that belong to the same component.

We first find the roots of both indices:

```python
pa, pb = find(a), find(b)
```

There are two possibilities.

**Case 1: Both indices already have the same root.**

```python
if pa == pb:
```

They already belong to the same group.

There is nothing to do.

**Case 2: The roots are different.**

```python
if pa != pb:
    parent[pb] = pa
```

We connect the two groups by making the root of the second group point to the root of the first group.

This combines them into one group.

### Example of building a connected component

Suppose:

```python
pairs = [[0, 3], [3, 2], [1, 2]]
```

Initially:

```python
parent = [0, 1, 2, 3]
```

**First pair: `[0, 3]`**

We calculate:

```python
pa = find(0)  # 0
pb = find(3)  # 3
```

Different roots, so:

```python
parent[3] = 0
```

Now:

```text
0 <- 3
1
2
```

The parent array becomes:

```python
[0, 1, 2, 0]
```

Indices `0` and `3` now belong to the same group.

**Second pair: `[3, 2]`**

We calculate:

```python
pa = find(3)  # 0
pb = find(2)  # 2
```

Notice that `find(3)` returns `0`, not `3`, because index `3` already belongs to the group represented by root `0`.

We connect the roots:

```python
parent[2] = 0
```

Now:

```text
0 <- 3
|
2

1
```

The parent array becomes:

```python
[0, 1, 0, 0]
```

**Third pair: `[1, 2]`**

We calculate:

```python
pa = find(1)  # 1
pb = find(2)  # 0
```

Again, the roots are different.

We connect them:

```python
parent[0] = 1
```

The structure now looks like:

```text
1
|
0
| \
2  3
```

All four indices now belong to the same group.

The parent array is:

```python
[1, 1, 1, 0]
```

Notice that we do not need to update every index whenever two groups are combined.

We only connect their roots.

The `find` operation handles the rest by following the parent relationships.

**Important:** Our union operation always attaches `pb` to `pa`. We are not using union by rank or union by size here. The path-halving logic still helps keep the trees shallow, but adding union by size would provide the standard inverse-Ackermann DSU complexity guarantee.

---

## 6. Step Four: Collecting All Connected Groups

After processing all pairs, we have established which indices belong together.

However, the parent array does not directly give us a convenient list of all the indices in each group.

For example:

```python
parent = [1, 1, 1, 0]
```

We need to convert this into something like:

```python
{
    1: [0, 1, 2, 3]
}
```

We accomplish this with:

```python
groups = defaultdict(list)

for i in range(n):
    groups[find(i)].append(i)
```

Let's break this down.

### 6.1 Why use defaultdict(list)?

```python
groups = defaultdict(list)
```

We want a dictionary where:

- The key represents a group's root.
- The value contains all indices belonging to that group.

`defaultdict(list)` automatically creates an empty list when a key does not exist.

This means we can append directly without checking whether the key is already present.

### 6.2 Why call find(i) again?

```python
groups[find(i)].append(i)
```

We iterate through every index.

For each index, we find its root and use that root as the dictionary key.

For example:

```python
find(0) = 1
find(1) = 1
find(2) = 1
find(3) = 1
```

Therefore:

```python
groups = {
    1: [0, 1, 2, 3]
}
```

This is the important transition.

We have converted the Union-Find structure into actual lists of connected indices.

There could be multiple independent groups, for example:

```python
{
    0: [0, 3],
    1: [1, 2],
    4: [4, 5]
}
```

Each group can be rearranged independently.

There is no way for characters to move between separate groups because no chain of allowed swaps connects them.

---

## 7. Step Five: Sorting Characters Inside Each Group

Now we know which indices can exchange characters.

The next step is to arrange their characters in the best possible order.

First:

```python
chars = list(s)
```

We convert the string into a mutable list.

Strings in Python are immutable, so converting to a list allows us to replace individual characters.

Now consider this part:

```python
for idxs in groups.values():
    letters = sorted(chars[i] for i in idxs)
```

This is one of the most important pieces of the solution.

Let's break it down.

### 7.1 Getting the characters belonging to a group

```python
(chars[i] for i in idxs)
```

This is a generator expression.

It iterates through the indices belonging to the current group and retrieves the character at each position.

For example:

```python
s = "dcab"
idxs = [0, 3]
```

The expression:

```python
chars[i] for i in idxs
```

produces:

```text
d, b
```

We are not sorting the entire string.

We are only collecting the characters that can actually be exchanged with each other.

### 7.2 Why sort these characters?

```python
letters = sorted(chars[i] for i in idxs)
```

Since all characters in a connected component can be rearranged freely, the smallest possible arrangement is obtained by sorting them in ascending order.

For the example above:

```python
letters = ['b', 'd']
```

Consider why this works.

Suppose the positions in a group are:

```text
Index:  0   3
Char:   d   b
```

We want the lexicographically smallest possible arrangement.

The earliest available position should receive the smallest available character.

Therefore:

```text
Index:  0   3
Char:   b   d
```

This is exactly what sorting gives us.

### 7.3 Why does sorting the characters guarantee the smallest result?

Lexicographical comparison starts at the first character.

When comparing two strings, the first position where they differ determines which string is smaller.

Therefore, to minimize a string, we should place the smallest available character at the earliest position where we have control.

Inside each connected group, we have complete freedom to rearrange the characters.

So the optimal arrangement is:

1. Find all characters available in the group.
2. Sort them in ascending order.
3. Assign the smallest character to the smallest index.
4. Continue in that order.

This greedy arrangement is optimal because choosing a larger character at an earlier position when a smaller one is available would make the resulting string lexicographically worse.

---

## 8. Step Six: Putting Sorted Characters Back Into Their Positions

The final part is:

```python
for i, ch in zip(idxs, letters):
    chars[i] = ch
```

We have two lists:

```python
idxs = [0, 3]
letters = ['b', 'd']
```

`zip()` pairs corresponding elements:

```python
(0, 'b')
(3, 'd')
```

We then assign:

```python
chars[0] = 'b'
chars[3] = 'd'
```

The important detail is that `idxs` is already in ascending order.

Why?

Because we created the groups using:

```python
for i in range(n):
    groups[find(i)].append(i)
```

We iterate from index `0` to `n - 1`, so indices are appended in ascending order.

Therefore, when we sort the characters and zip them with the indices, the smallest character automatically goes to the smallest index.

We don't need to sort the indices separately.

This is a useful little detail in the solution.

---

## 9. Complete Walkthrough

Let's put everything together with:

```python
s = "dcab"
pairs = [[0, 3], [1, 2]]
```

### Initial state

```text
Index:  0   1   2   3
Char:   d   c   a   b

parent = [0, 1, 2, 3]
```

### Step 1: Process the pairs

For `[0, 3]`:

```python
parent[3] = 0
```

For `[1, 2]`:

```python
parent[2] = 1
```

We now have:

```python
parent = [0, 1, 1, 0]
```

There are two independent groups:

```text
Group 0: indices [0, 3]
Group 1: indices [1, 2]
```

### Step 2: Build the groups dictionary

After running:

```python
for i in range(n):
    groups[find(i)].append(i)
```

We get:

```python
groups = {
    0: [0, 3],
    1: [1, 2]
}
```

### Step 3: Sort the characters in each group

For group `[0, 3]`:

```python
chars[0] = 'd'
chars[3] = 'b'
```

Sorting:

```python
['d', 'b'] -> ['b', 'd']
```

For group `[1, 2]`:

```python
chars[1] = 'c'
chars[2] = 'a'
```

Sorting:

```python
['c', 'a'] -> ['a', 'c']
```

### Step 4: Assign sorted characters

Starting with:

```python
chars = ['d', 'c', 'a', 'b']
```

After processing group `[0, 3]`:

```python
chars = ['b', 'c', 'a', 'd']
```

After processing group `[1, 2]`:

```python
chars = ['b', 'a', 'c', 'd']
```

Finally:

```python
return "".join(chars)
```

Result:

```text
"bacd"
```

---

## 10. Complete Code

```python
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            pa, pb = find(a), find(b)
            if pa != pb:
                parent[pb] = pa

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        chars = list(s)
        for idxs in groups.values():
            letters = sorted(chars[i] for i in idxs)
            for i, ch in zip(idxs, letters):
                chars[i] = ch

        return "".join(chars)
```

---

## 11. Complexity Analysis

Let:

- `n` = length of the string.
- `m` = number of allowed swap pairs.
- `k` = size of an individual connected component.

### Building the parent array

```python
parent = list(range(n))
```

Time: `O(n)`  
Space: `O(n)`

### Processing the pairs

```python
for a, b in pairs:
    pa, pb = find(a), find(b)
```

We perform two find operations for every pair.

Path halving helps reduce the height of the trees and makes these operations efficient in practice.

Our implementation does not use union by rank or size, so we should not claim the formal inverse-Ackermann bound for the standard optimized DSU.

### Building the groups

```python
for i in range(n):
    groups[find(i)].append(i)
```

We visit every index once and collect it in its component.

There are `n` indices.

### Sorting the characters

For a component containing `k` indices, sorting takes:

```text
O(k log k)
```

If the component sizes are:

```text
k1, k2, k3, ..., kr
```

The total sorting cost is:

```text
O(k1 log k1 + k2 log k2 + ... + kr log kr)
```

In the worst case, all indices belong to one component, giving:

```text
O(n log n)
```

### Overall complexity

With this particular implementation, the time complexity can be expressed as:

```text
O(m * F + n * F + Σ(ki log ki))
```

where `F` represents the amortized cost of a find operation for this DSU implementation.

The sorting portion is at most `O(n log n)`.

Space complexity is `O(n)` for the parent array, groups, and character list.

---

## 12. Key Takeaways

There are several different ideas working together in this solution:

**1. Union-Find identifies connected components.**

We don't need to simulate swaps. We only need to identify which positions can eventually exchange characters.

**2. Find identifies the representative of a component.**

By following parent pointers, we can determine the root of any index. Path halving also shortens the paths during the search.

**3. Union connects entire groups through their roots.**

Instead of updating every member of a group, we only connect the roots. This is what makes DSU useful for connectivity problems.

**4. A dictionary converts DSU components into usable groups.**

Using `find(i)` as the key lets us collect every index belonging to the same component.

**5. Sorting gives the optimal arrangement inside each component.**

Since every position in a component can exchange characters with every other position through a sequence of swaps, we can simply sort its available characters.

**6. Zip assigns the sorted characters to the correct indices.**

Because the indices were collected in ascending order, the smallest character automatically goes to the earliest available position.

The overall strategy is:

```text
Allowed swaps
      |
      v
   Union-Find
      |
      v
Connected components
      |
      v
Collect indices in each group
      |
      v
Collect and sort their characters
      |
      v
Assign sorted characters to sorted indices
      |
      v
Smallest possible string
```

The most important lesson is that we do not always need to perform the operations described in a problem.

Sometimes, identifying which elements can interact with each other is enough to determine the optimal final arrangement.