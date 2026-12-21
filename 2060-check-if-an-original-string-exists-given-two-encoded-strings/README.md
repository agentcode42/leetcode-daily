# [2060. Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)

## Problem

Given two encoded strings `s1` and `s2`, determine whether there exists an original string that both encoded strings can represent.

The encoding allows consecutive digits to represent the number of characters that were replaced by those digits.

A sequence of digits can be interpreted in multiple ways. For example, `"123"` can represent:

- `1 + 2 + 3 = 6` unknown characters.
- `12 + 3 = 15` unknown characters.
- `1 + 23 = 24` unknown characters.
- `123` unknown characters.

The goal is to determine whether at least one valid interpretation of both strings can represent the same original string.

## Approach: DFS + Memoization

Instead of generating all possible original strings, we can compare the encoded strings directly using DFS.

We maintain three parameters:

- `i`: Current index in `s1`.
- `j`: Current index in `s2`.
- `diff`: Difference between the number of unmatched unknown characters introduced by both strings.

The meaning of `diff`:

- `diff > 0`: `s1` has more unmatched unknown characters.
- `diff < 0`: `s2` has more unmatched unknown characters.
- `diff == 0`: Both strings are aligned, so actual characters can be compared.

### 1. Processing numbers in s1

When we encounter a digit in `s1`, we try every possible interpretation using up to three consecutive digits.

We build the number incrementally:

```python
num = num * 10 + int(s1[k])
```

Each interpretation advances the index in `s1` and increases `diff` by the interpreted number.

### 2. Processing numbers in s2

We handle numbers in `s2` similarly.

The difference is that we subtract the interpreted number from `diff`, because these unknown characters are introduced by `s2`.

### 3. When diff is positive

If `diff > 0`, `s1` has unmatched unknown characters.

A letter encountered in `s2` can occupy one of those unknown positions.

We advance `j` and decrease `diff` by one.

### 4. When diff is negative

If `diff < 0`, `s2` has unmatched unknown characters.

A letter encountered in `s1` can occupy one of those positions.

We advance `i` and increase `diff` by one.

### 5. When diff is zero

Both strings are aligned.

If both current characters are letters, they must be equal. If they match, we advance both indices.

If they don't match, that path cannot produce a common original string.

### 6. Base Case

When both strings are completely processed, we return `True` only if `diff` is zero.

This ensures that both strings represent the same number of characters.

## Python Solution

```python
from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        @cache
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
```

## Complexity Analysis

Let `n` and `m` be the lengths of `s1` and `s2`.

- **Time Complexity:** \(O(n \cdot m \cdot D)\), where `D` is the number of possible difference values explored. Each state is evaluated at most once due to memoization, and each state has a constant number of transitions (at most three interpretations for a digit sequence).
- **Space Complexity:** \(O(n \cdot m \cdot D)\) for the memoization cache and recursion stack.

## Key Takeaways

- We don't need to construct the original strings to compare encoded strings.
- A difference variable can track unmatched unknown characters between two strings.
- Consecutive digits must be explored using all valid groupings of up to three digits.
- DFS explores the possible interpretations, while memoization avoids repeatedly evaluating the same state.
- When the difference is zero, actual letters must match; otherwise, letters can fill unmatched unknown positions.

**Main insight:** Instead of generating every possible decoded string, track the difference in unknown character counts and compare actual characters only when both strings are aligned.