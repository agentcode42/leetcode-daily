# [3545. Minimum Deletions for At Most K Distinct Characters](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/)

## Problem

Given a string `s` and an integer `k`, find the minimum number of characters that must be deleted so that the resulting string contains **at most `k` distinct characters**.

## Approach: Frequency Counting + Sorting

The key observation is that we don't need to worry about the positions of characters in the string. We only need to consider how frequently each distinct character appears.

To minimize deletions, we should keep the characters that occur most frequently and delete all occurrences of the less frequent characters.

### Steps

1. Count the frequency of every character in the string.
2. Sort the frequencies in descending order.
3. Keep the `k` most frequent characters.
4. Delete all occurrences of the remaining characters.

The answer is:

`Total characters - Sum of the k largest frequencies`

If the string contains fewer than `k` distinct characters, no deletion is necessary.

## Python Solution

```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        c = sorted(count.values(), reverse=True)
        return len(s) - sum(c[:k])
```

### Explanation

- `Counter(s)` counts the frequency of each character.
- `sorted(count.values(), reverse=True)` sorts the frequencies from highest to lowest.
- `sum(c[:k])` calculates how many characters we can keep by retaining the `k` most frequent characters.
- Subtracting this from `len(s)` gives the minimum number of deletions.

## C Solution

```c
int cmpr(const void* a, const void* b) {
    return (*(int*)a) - (*(int*)b);
}

int minDeletion(char* s, int k) {
    int count[26] = {0};

    for (int i = 0; s[i] != '\0'; i++) {
        count[s[i] - 'a']++;
    }

    qsort(count, 26, sizeof(int), cmpr);

    int sum = 0;

    for (int i = 0; i < 26 - k; i++) {
        sum += count[i];
    }

    return sum;
}
```

### Explanation

- Since the string contains lowercase English letters, we use a frequency array of size `26`.
- Count the occurrences of each character using `count[s[i] - 'a']`.
- Sort the frequency array in ascending order using `qsort()`.
- The least frequent `26 - k` character frequencies are added to `sum`.
- The resulting sum represents the minimum number of deletions.

**Why does the C solution sort in ascending order?**

Unlike the Python solution, which keeps the largest `k` frequencies, the C solution directly adds the smallest `26 - k` frequencies.

Both approaches achieve the same result.

## Complexity Analysis

Let `n` be the length of the string.

| Operation | Python | C |
|---|---|---|
| Frequency counting | O(n) | O(n) |
| Sorting | O(d log d) | O(26 log 26) |
| Calculating deletions | O(k) | O(26 - k) |

Here, `d` represents the number of distinct characters.

**Overall Complexity:**

- **Python:** O(n + d log d) time and O(d) auxiliary space.
- **C:** O(n) time and O(1) auxiliary space, since the frequency array always contains 26 elements.

## Key Takeaway

When the goal is to retain at most `k` distinct elements while minimizing the number of removed occurrences, keeping the most frequent elements is the optimal strategy.

Instead of trying different combinations of characters, frequency counting and sorting give us a straightforward solution.