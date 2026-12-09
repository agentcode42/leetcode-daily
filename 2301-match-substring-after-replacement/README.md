# 2301. Match Substring After Replacement

[LeetCode Problem](https://leetcode.com/problems/match-substring-after-replacement/)

## Problem Summary

Given two strings `s` and `sub`, along with a list of character mappings, determine whether `sub` can match any substring of `s` after applying the allowed character replacements.

Each mapping `[old, new]` means that a character `old` in `sub` can be replaced with `new` in `s`.

Important observations:

- A character can have multiple allowed replacements.
- A character can remain unchanged if it already matches.
- Each character comparison is independent.
- We only need to verify whether a valid substring exists; we do not actually need to perform replacements.

Return `True` if a valid match exists, otherwise return `False`.

## Approach 1: Python — Dictionary of Sets + Brute Force

### Intuition

We can avoid modifying either string by checking whether every character in a candidate substring is either:

1. Equal to the corresponding character in `sub`.
2. An allowed replacement according to the mappings.

We first build a dictionary where each character points to a set of its possible replacement characters.

### Step 1: Build the Mapping Dictionary

```python
adj = defaultdict(set)

for p in mappings:
    adj[p[0]].add(p[1])
```

For example, if we have:

```python
mappings = [
    ["e", "3"],
    ["t", "7"],
    ["t", "8"]
]
```

The dictionary stores:

- `e` → `{3}`
- `t` → `{7, 8}`

Using sets allows average O(1) membership checking.

### Step 2: Check Every Possible Starting Position

```python
for i in range(n-m+1):
```

A valid substring must have exactly the same length as `sub`.

Therefore, the number of possible starting positions is `n-m+1`.

### Step 3: Compare Characters

```python
for j in range(m):
    if s[i+j] != sub[j] and s[i+j] not in adj[sub[j]]:
        break
```

For each character:

- If both characters are equal, continue.
- If they differ, check whether the character in `s` is an allowed replacement.
- If neither condition is satisfied, the current candidate is invalid, so break.

### Step 4: Python For-Else

```python
else:
    return True
```

The `else` block executes only when the `for` loop completes without encountering a `break`.

This means all characters matched successfully.

### Python Solution

```python
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)

        adj = defaultdict(set)

        for p in mappings:
            adj[p[0]].add(p[1])

        for i in range(n-m+1):
            for j in range(m):
                if s[i+j] != sub[j] and s[i+j] not in adj[sub[j]]:
                    break
            else:
                return True

        return False
```

---

## Approach 2: C — 2D Boolean Adjacency Matrix + Brute Force

### Intuition

In Python, we used a dictionary of sets to store the allowed replacements.

However, in C, we can use a more direct approach.

The problem only allows ASCII characters consisting of:

- 26 lowercase letters
- 26 uppercase letters
- 10 digits

Therefore, we can use a 2D boolean array of size `128 × 128`.

```c
bool adj[128][128] = {false};
```

Each cell represents whether a replacement is allowed.

- First index: original character from `sub`.
- Second index: replacement character from `s`.

If `adj[a][b]` is true, character `a` can be replaced with character `b`.

### Step 1: Build the Adjacency Matrix

```c
for (int i = 0; i < mappingsSize; i++) {
    char* p = mappings[i];
    adj[p[0]][p[1]] = true;
}
```

This is equivalent to the Python operation:

```python
adj[p[0]].add(p[1])
```

The difference is that Python uses a dictionary and sets, whereas C directly marks the corresponding position in the matrix as `true`.

### Step 2: Check Every Possible Starting Position

```c
for (int i = 0; i < n-m+1; i++)
```

Just like Python, we examine every possible substring of length `m`.

It is important to use `n-m+1`, not `n-m+m`, because the latter simplifies to `n` and can cause out-of-bounds access.

### Step 3: Check Character Compatibility

```c
if (s[i+j] != sub[j]) {
    if (!adj[sub[j]][s[i+j]]) break;
}
```

This is equivalent to the Python condition.

If the characters are different, we check the adjacency matrix.

- If the matrix contains `true`, the replacement is allowed.
- If it contains `false`, the candidate substring is invalid.

We can also combine the two conditions:

```c
if (s[i+j] != sub[j] && !adj[sub[j]][s[i+j]]) {
    break;
}
```

### Step 4: Detect a Successful Match

```c
if (j == m-1) return true;
```

Unlike Python, C does not have the `for-else` construct.

Instead, we check whether the inner loop has reached its final iteration.

If it does, every character has passed the matching condition, so we return `true`.

### C Solution

```c
bool matchReplacement(char* s, char* sub, char** mappings, int mappingsSize, int* mappingsColSize) {
    int n = strlen(s);
    int m = strlen(sub);

    bool adj[128][128] = {false};

    for (int i = 0; i < mappingsSize; i++) {
        char* p = mappings[i];
        adj[p[0]][p[1]] = true;
    }

    for (int i = 0; i < n-m+1; i++) {
        for (int j = 0; j < m; j++) {
            if (s[i+j] != sub[j]) {
                if (!adj[sub[j]][s[i+j]]) break;
            }

            if (j == m-1) return true;
        }
    }

    return false;
}
```

Note: Direct character indexing is safe here because the problem's permitted characters have ASCII values below 128.

---

## Python vs C: Key Differences

| Feature | Python | C |
|---|---|---|
| Mapping storage | `defaultdict(set)` | `bool adj[128][128]` |
| Insert mapping | `adj[a].add(b)` | `adj[a][b] = true` |
| Check replacement | `b in adj[a]` | `adj[a][b]` |
| Successful loop detection | `for-else` | `j == m-1` |
| Lookup complexity | O(1) average | O(1) |

The most interesting part of this conversion is that we replaced a dynamic dictionary of sets with a fixed-size adjacency matrix.

Since the character set is small and known in advance, the matrix provides direct constant-time lookup without requiring a hash table.

## Complexity Analysis

Let:

- `n` = length of `s`
- `m` = length of `sub`
- `k` = number of mappings

### Time Complexity

**Python:**

- Building the dictionary: O(k)
- Checking candidate substrings: O((n-m+1) × m)

Overall:

`O(k + (n-m+1) × m)`

**C:**

- Initializing the fixed-size matrix: O(128 × 128)
- Building mappings: O(k)
- Checking candidate substrings: O((n-m+1) × m)

Since the matrix size is fixed, initialization takes O(1) with respect to input size.

Overall:

`O(k + (n-m+1) × m)`

### Space Complexity

**Python:** O(k) for the dictionary of replacement sets.

**C:** O(128 × 128) = O(1) for the fixed-size adjacency matrix.

## Key Takeaways

1. We do not need to perform actual replacements; checking character compatibility is sufficient.
2. A dictionary of sets is useful when one character can have multiple possible replacements.
3. When the character set is small and bounded, a 2D boolean matrix can replace a dictionary of sets.
4. An adjacency matrix provides direct O(1) lookup.
5. Python's `for-else` can be translated into C by checking whether the inner loop completed successfully.
6. Always calculate the valid starting positions carefully: `n-m+1`.

**Final Insight:** The Python and C solutions use exactly the same algorithm. The main difference is how we represent the replacement relationships. Python uses a dictionary of sets, while C uses a fixed-size boolean adjacency matrix.