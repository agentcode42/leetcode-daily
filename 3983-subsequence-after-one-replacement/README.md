# [3983. Subsequence After One Replacement](https://leetcode.com/problems/subsequence-after-one-replacement/)

## Problem Summary

We are given two strings, `s` and `t`.

We need to determine whether we can make `s` a subsequence of `t` by replacing **at most one character in `s`** with another lowercase English letter.

We can skip characters in `t`, but we cannot skip characters in `s`. The relative order of characters must remain unchanged.

The goal is to return `True` if we can achieve this, otherwise `False`.

## Intuition

Initially, the straightforward approach is to try every possible replacement position and every possible replacement character, then check whether the modified string is a subsequence of `t`.

However, this is unnecessarily expensive.

Instead, we can process `t` from left to right while maintaining two pointers representing two different matching states.

We don't need to actually modify `s`. We only need to track how many characters of `s` we can match.

### Two matching states

We maintain two variables:

- `a`: The number of characters matched from the beginning of `s` without using any replacement.
- `b`: The maximum number of characters matched from the beginning of `s` when we are allowed to use one replacement.

Initially:

```python
a = 0
b = 0
```

Both states start with zero matched characters.

The difference between these two states is important:

- `a` represents a normal subsequence match.
- `b` represents a subsequence match that may have already used our one replacement.

## Approach: One-Pass Greedy DP

We traverse every character of `t` from left to right.

For each character `c`, we consider two possibilities for extending our `b` state.

### 1. Continue matching normally after using the replacement

If the next unmatched character in `s` is equal to the current character `c` in `t`, we can extend our existing `b` match.

```python
b + 1 if b < n and c == s[b] else b
```

This means:

- If `c == s[b]`, we successfully match another character.
- Otherwise, we keep the previous matching length.

We store this possible result in `nb`.

### 2. Use the replacement now

We can also use the current character of `t` to match the next unmatched character of `s` by replacing that character.

Since `a` represents the number of characters already matched normally, the next character is `s[a]`.

We can use the current character `c` as its replacement.

Therefore, our new matching length becomes:

```python
a + 1
```

We take the maximum of both possibilities:

```python
b = max(a + 1, nb)
```

This is the central idea of the solution.

We don't need to know which character we replaced. We only need to know that we have successfully matched one additional character using our replacement allowance.

### 3. Update the normal matching state

After calculating `b`, we update `a`:

```python
if a < n and c == s[a]:
    a += 1
```

If the current character matches the next expected character in `s`, we extend the normal subsequence.

**Why update `a` after updating `b`?**

Because the current character of `t` must not be used twice.

When calculating `a + 1`, we are considering using the current character as our replacement.

If we updated `a` first, we could accidentally use the same character to extend both states.

Keeping the update order ensures that each character of `t` is consumed at most once in our matching process.

## Python Solution

```python
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        a = 0
        b = 0

        for c in t:
            b = max(
                a + 1 ,
                b + 1 if b < n and c == s[b] else b
            )

            if a < n and c == s[a]:
                a += 1

        return b >= n
```

## C Solution

```c
bool canMakeSubsequence(char* s, char* t) {
    int n = strlen(s), m = strlen(t);
    if (n > m) return false;
    int a = 0, b = 0;

    for (int i = 0; i < m; i++) {
        char ch = t[i];
        int nb = (b < n && ch == s[b]) ? (b + 1) : b;
        b = (a < n && a + 1 > nb) ? (a + 1) : nb;
        if (a < n && ch == s[a])a++;
    }
    return b >= n;
}
```

Note: The original implementations also work because returning `b >= n` remains correct even if `b` becomes `n + 1`. The added bounds checks keep the intended matching-state invariant clean.

## Dry Run

Consider:

```python
s = "abc"
t = "axc"
```

We need to replace `b` with `x`.

Initially:

```python
a = 0
b = 0
```

| Current character | `a` before | `nb` | `a + 1` | New `b` | New `a` |
|---|---:|---:|---:|---:|---:|
| a | 0 | 1 | 1 | 1 | 1 |
| x | 1 | 1 | 2 | 2 | 1 |
| c | 1 | 3 | 2 | 3 | 1 |

Let's understand each iteration.

**Iteration 1: `c = 'a'`**

- `s[0] == 'a'`, so we can match normally.
- `b` also becomes 1.
- We update `a` to 1.

**Iteration 2: `c = 'x'`**

- Our normal matching state cannot match `s[1]`, which is `b`.
- However, we can use `x` as a replacement for `b`.
- Therefore, `b` becomes `a + 1 = 2`.
- `a` remains 1 because `x != s[1]`.

**Iteration 3: `c = 'c'`**

- Our `b` state has already used its replacement.
- Now `s[2] == 'c'`, so we can extend the match.
- `b` becomes 3.

Finally:

```python
b = 3
n = 3
```

Since `b >= n`, we return `True`.

The resulting subsequence is:

```text
s: a b c
   | | |
t: a x c
```

We replaced `b` with `x`, and successfully matched the entire string.

## Why Does This Work?

The algorithm maintains two possible matching states:

1. A normal matching state that never uses a replacement.
2. A matching state that is allowed to use one replacement.

For every character in `t`, we either:

- Extend the existing matching state by finding its next expected character.
- Use the current character as our one replacement, extending the normal matching state.

We always keep the maximum achievable matching length.

Because we process `t` from left to right, the relative ordering of matched characters is preserved.

Once `b` reaches the length of `s`, we have successfully matched every character, with at most one replacement.

## Complexity Analysis

Let:

- `n` = length of `s`
- `m` = length of `t`

**Time Complexity: O(m)**

We traverse `t` exactly once.

Each iteration performs a constant number of comparisons and updates.

**Space Complexity: O(1)**

We only maintain a few integer variables and do not create any additional arrays, strings, or data structures.

## Key Takeaway

Instead of trying every replacement, we maintain two matching states simultaneously.

`a` tracks how far we can get without changing anything, while `b` tracks how far we can get with at most one replacement.

The transition:

```python
b = max(a + 1, nb)
```

is the core of the solution.

It lets us decide whether to spend our replacement now or continue with a match that may have already used it.

This turns an approach involving multiple subsequence checks into a single linear traversal of `t`.