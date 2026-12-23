# [2262. Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string/)

## Problem Overview

The appeal of a string is the number of distinct characters present in it.

Given a string `s`, calculate the sum of the appeals of **all possible non-empty substrings** of `s`.

For example:

```text
s = "abbca"
```

Some substrings and their appeals:

| Substring | Distinct characters | Appeal |
|---|---|---:|
| "a" | a | 1 |
| "ab" | a, b | 2 |
| "abb" | a, b | 2 |
| "abbc" | a, b, c | 3 |
| "abbca" | a, b, c | 3 |
| "bb" | b | 1 |
| "bc" | b, c | 2 |

The answer is the sum of the appeals of every non-empty substring.

## 1. Intuition

A straightforward brute-force solution would be:

1. Generate every possible substring.
2. Find the number of distinct characters in each substring using a set.
3. Add that number to the answer.

However, there are O(n²) substrings, and constructing a set for each substring can take O(n) time.

This gives an O(n³) solution.

We need to avoid repeatedly calculating the distinct characters of every substring.

The important observation is:

**Instead of calculating the appeal of every substring, we can calculate how much each character contributes to the total appeal.**

Every distinct character contributes exactly `1` to the appeal of a substring.

Therefore, we can count how many substrings each character contributes to and add those contributions together.

## 2. Key Observation: Previous Occurrence

Consider:

```text
s = "abbca"
```

Suppose we are processing the character at index `i`.

Let `last[c]` represent the most recent index where character `c` appeared before the current position.

If the character has never appeared before, its previous index is `-1`.

For example:

| Index | Character | Previous occurrence |
|---:|:---:|---:|
| 0 | a | -1 |
| 1 | b | -1 |
| 2 | b | 1 |
| 3 | c | -1 |
| 4 | a | 0 |

Now consider the character at index `i` and its previous occurrence `p`.

We want to count the substrings in which the current occurrence is the **first occurrence of that character within the substring**.

There are two independent choices.

### Choosing the starting position

The substring must include index `i`.

However, it must not include the previous occurrence of the same character at index `p`.

Therefore, its starting position must be greater than `p` and no greater than `i`.

Possible starting positions:

```text
p + 1, p + 2, ..., i
```

The number of choices is:

```text
i - p
```

### Choosing the ending position

The substring must include index `i`.

Its ending position can be any index from `i` to `n - 1`.

Possible ending positions:

```text
i, i + 1, ..., n - 1
```

The number of choices is:

```text
n - i
```

### Total contribution

Every combination of a valid starting position and ending position creates one substring where the current occurrence is the first occurrence of that character.

Each such substring gets a contribution of `1` from this character.

Therefore:

```text
contribution = (i - p) * (n - i)
```

This is the central formula behind the solution.

## 3. Why Does This Count Every Contribution Exactly Once?

Consider a particular substring.

Suppose it contains the character `b` multiple times.

For example:

```text
"abbcb"
```

Only the first `b` contributes to the appeal calculation for this substring.

When we process that first `b`:

- The substring starts after the previous occurrence of `b` outside the substring.
- The substring ends at or after this occurrence.
- Therefore, this substring is counted as one of the valid substrings for this occurrence.

The later occurrences of `b` cannot count this same substring because its starting position is not greater than their previous occurrence of `b`.

Thus, every distinct character in every substring contributes exactly once.

This allows us to calculate the answer by adding the contribution of every character occurrence.

## 4. Connection to the Dynamic Programming Explanation

There is another way to understand the same formula.

Group all substrings according to their ending index.

Let:

```text
dp[i] = sum of appeals of all substrings ending at index i
```

Consider what happens when we move from index `i - 1` to index `i`.

Every substring ending at `i` is either:

1. The single-character substring `s[i]`.
2. A substring ending at `i - 1`, extended by appending `s[i]`.

Appending the new character increases the appeal only if that character was not already present in the substring.

Let `p` be the previous occurrence of `s[i]`.

The substrings ending at `i - 1` that do not contain the current character must start after `p`.

Their starting positions are:

```text
p + 1, p + 2, ..., i - 1
```

There are:

```text
i - p - 1
```

such substrings.

Each gains one additional distinct character.

The single-character substring contributes another `1`.

Therefore:

```text
dp[i] = dp[i - 1] + (i - p - 1) + 1

dp[i] = dp[i - 1] + (i - p)
```

If the character has never appeared before, `p = -1`, and the same formula works.

We also know that:

```text
answer = dp[0] + dp[1] + ... + dp[n - 1]
```

Since each `dp[i]` accumulates the contributions from the current and previous positions, we can rearrange the sum:

```text
dp[i] = sum of (j - last[j]) for j = 0 to i
```

Consequently:

```text
answer = sum over all i of:

         (i - last[i]) * (n - i)
```

Why multiply by `n - i`?

The increase introduced at position `i` contributes to the appeal sums of every ending group from `i` through `n - 1`.

There are exactly `n - i` such groups.

This gives us the same contribution formula derived earlier, without explicitly maintaining the DP array.

## 5. Python Solution

```python
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        res = 0
        last = [-1] * 26

        for i in range(n):
            c = ord(s[i]) - ord('a')

            res += (i - last[c]) * (n - i)

            last[c] = i

        return res
```

### Code Explanation

**1. Initialize the previous occurrence array**

```python
last = [-1] * 26
```

The problem contains lowercase English letters, so we need an array of size 26.

Every entry represents the most recent occurrence of one character.

Initially, every character has a previous occurrence of `-1`.

**2. Convert the character into an array index**

```python
c = ord(s[i]) - ord('a')
```

This maps lowercase letters to indices:

```text
a -> 0
b -> 1
c -> 2
...
z -> 25
```

**3. Calculate the contribution**

```python
res += (i - last[c]) * (n - i)
```

- `i - last[c]` gives the number of valid starting positions.
- `n - i` gives the number of valid ending positions.
- Their product gives the number of substrings receiving a contribution from this occurrence.

**4. Update the previous occurrence**

```python
last[c] = i
```

After processing the current character, its most recent occurrence becomes the current index.

This is important because future occurrences must use the latest previous position.

## 6. C Solution

```c
long long appealSum(char* s) {
    int n = strlen(s);
    long long res = 0;

    int last[26];

    for (int i = 0; i < 26; i++)
        last[i] = -1;

    for (int i = 0; i < n; i++) {
        int c = s[i] - 'a';

        res += (long long)(i - last[c]) * (n - i);

        last[c] = i;
    }

    return res;
}
```

### C Code Explanation

The logic is identical to the Python implementation.

**Character indexing:**

```c
int c = s[i] - 'a';
```

In C, characters are represented by integer character codes. Subtracting `'a'` gives the corresponding array index.

**Why use `long long`?**

The answer can be much larger than the range of a normal 32-bit integer.

Even though the indices and individual factors fit in an `int`, their product and the accumulated answer can overflow.

Therefore:

```c
(long long)(i - last[c]) * (n - i)
```

The cast ensures that multiplication is performed using `long long`.

## 7. Dry Run

Consider:

```text
s = "abbca"
n = 5
```

Initially:

```text
last = [-1, -1, -1, ..., -1]
res = 0
```

We calculate the contribution of each position.

| i | Character | Previous index (p) | i - p | n - i | Contribution |
|---:|:---:|---:|---:|---:|---:|
| 0 | a | -1 | 1 | 5 | 5 |
| 1 | b | -1 | 2 | 4 | 8 |
| 2 | b | 1 | 1 | 3 | 3 |
| 3 | c | -1 | 4 | 2 | 8 |
| 4 | a | 0 | 4 | 1 | 4 |

Adding all contributions:

```text
res = 5 + 8 + 3 + 8 + 4

res = 28
```

The answer is:

```text
28
```

We can also verify this using the DP interpretation.

| Index | Character | Previous index | Increase (i - p) | dp[i] |
|---:|:---:|---:|---:|---:|
| 0 | a | -1 | 1 | 1 |
| 1 | b | -1 | 2 | 3 |
| 2 | b | 1 | 1 | 4 |
| 3 | c | -1 | 4 | 8 |
| 4 | a | 0 | 4 | 12 |

Adding the appeal sums of all ending groups:

```text
answer = 1 + 3 + 4 + 8 + 12

answer = 28
```

Both interpretations produce the same result.

## 8. Complexity Analysis

Let `n` be the length of the input string.

| Operation | Complexity |
|---|---|
| Initialize the `last` array | O(26) |
| Traverse the string | O(n) |
| Calculate each contribution | O(1) |
| Update the previous occurrence | O(1) |

**Time Complexity: O(n)**

We traverse the string exactly once. Each iteration performs a constant amount of work.

**Space Complexity: O(1)**

We maintain an array of 26 elements, regardless of the input string length.

## 9. Key Takeaways

- Instead of generating every substring, count how many substrings each character occurrence contributes to.
- The previous occurrence determines the valid starting positions.
- The current index determines the valid ending positions.
- Every distinct character in every substring is counted exactly once through its first occurrence within that substring.
- The contribution of an occurrence at index `i` is:

```text
(i - last[c]) * (n - i)
```

- Maintaining the most recent occurrence of each character allows the solution to run in O(n) time and O(1) auxiliary space.

The main optimization is recognizing that we do not need to calculate the appeal of each substring individually. We can count the contribution of each character across all substrings directly.