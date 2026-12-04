# LeetCode 3884 — First Matching Character From Both Ends

# 3884. First Matching Character From Both Ends

**LeetCode Problem:** [3884. First Matching Character From Both Ends](https://leetcode.com/problems/first-matching-character-from-both-ends/)

## Problem Summary

Given a string `s`, we need to find the first index `i` (starting from the left) where the character at index `i` matches the character at the corresponding position from the right.

In other words, we compare:

- `s[0]` with `s[n-1]`
- `s[1]` with `s[n-2]`
- `s[2]` with `s[n-3]`
- And so on.

Return the first matching index. If no matching pair is found, return `-1`.

## Intuition

We don't need to reverse the string or create another data structure.

The matching positions are symmetrical around the center of the string.

For every index `i` from the beginning, its corresponding position from the end is:

`n - 1 - i`

Therefore, we can solve the problem using a single loop.

The important observation is that we only need to check half of the string.

Once we reach the middle, all remaining comparisons would simply repeat the same pairs in reverse order.

## Approach: Two-Pointer Symmetric Comparison

1. Calculate the length of the string, `n`.
2. Iterate from index `0` to `n//2`, inclusive.
3. For every index `i`, compare `s[i]` with `s[n-1-i]`.
4. If both characters match, immediately return `i`.
5. If the loop finishes without finding a match, return `-1`.

We use `n//2 + 1` as the loop boundary because the middle character of an odd-length string must also be checked against itself.

## Python Solution

```python
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n//2+1):
            if s[i] == s[n-1-i]:
                return i

        return -1
```

## C Solution

```c
int firstMatchingIndex(char* s) {
    int n = strlen(s);

    for (int i = 0; i < (n/2)+1; i++) {
        if (s[i] == s[n-1-i])
            return i;
    }

    return -1;
}
```

## Simulated Execution

Consider:

```python
s = "abca"
```

String positions:

| Index | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Character | a | b | c | a |

**Iteration 1: i = 0**

- Left character: `s[0] = 'a'`
- Right character: `s[3] = 'a'`
- Comparison: `'a' == 'a'`
- Match found!

We immediately return `0`.

There is no need to check any further positions.

### Another Example: No Match

```python
s = "abcd"
```

| i | Left | Right | Match? |
|---|---|---|---|
| 0 | a | d | No |
| 1 | b | c | No |
| 2 | c | b | No |

No matching pair is found, so we return `-1`.

### Odd-Length String

```python
s = "abc"
```

| i | Left | Right | Match? |
|---|---|---|---|
| 0 | a | c | No |
| 1 | b | b | Yes |

The middle character matches itself. Therefore, we return `1`.

## Why Do We Iterate Only Half the String?

Consider a string of length 6:

`a b c d e f`

The comparisons are:

- `s[0]` with `s[5]`
- `s[1]` with `s[4]`
- `s[2]` with `s[3]`

If we continued:

- `s[3]` with `s[2]`
- `s[4]` with `s[1]`
- `s[5]` with `s[0]`

These comparisons are simply repetitions of the earlier comparisons.

Since we need the first matching index from the left, checking beyond the middle cannot produce a better answer.

For odd-length strings, we include the middle index because it compares the character with itself.

## Complexity Analysis

Let `n` be the length of the string.

**Time Complexity: O(n)**

We check at most approximately half of the string, giving `O(n/2)` comparisons.

Dropping the constant factor:

`O(n)`

The function may terminate earlier if a match is found.

**Space Complexity: O(1)**

We only use a few variables and do not create any additional data structures or strings.

## Final Takeaway

This problem is a straightforward application of symmetric index comparison.

The key observation is:

`right_index = n - 1 - i`

By using this relationship, we can compare characters from both ends without reversing the string or using extra space.

The solution is simple, efficient, and works for both even-length and odd-length strings.