# [3964. Minimum Lights to Illuminate a Road](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/)

## Problem Overview

We are given an array `lights` representing lights placed along a road.

Each position can contain:
- `0`: No light.
- A positive integer `v`: A light that illuminates positions from `i - v` to `i + v`, including its own position.

The illumination range is restricted to the boundaries of the road.

The task is to find the minimum number of additional lights required to illuminate all positions that are currently dark.

Each additional light can illuminate at most three consecutive positions.

---

## 1. Brute Force Approach (TLE)

### Intuition

My first approach was to simulate the illumination of every existing light.

I created a separate `road` array of size `n`, initially filled with zeros.

Then, I iterated through every position in `lights`:

1. If the position contains no light (`v == 0`), skip it.
2. Otherwise, calculate the left and right boundaries of its illumination range.
3. Iterate through every position in that range and mark it as illuminated (`1`).

After marking all existing illumination ranges, I iterate through the `road` array and count consecutive dark positions.

Whenever I encounter an illuminated position, I calculate how many additional lights are needed for the preceding dark segment.

Since each additional light covers at most three consecutive positions, a dark segment of length `count` requires:

`(count + 2) // 3`

I also process the remaining dark segment after the loop.

### Python Code

```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        road = [0] * n

        for i, v in enumerate(lights):
            if v == 0:
                continue

            for j in range(max(0, i-v), min(n-1, i+v)+1):
                road[j] = 1

        res = 0
        count = 0

        for i in road:
            if i == 0:
                count += 1
            else:
                res += (count + 2) // 3
                count = 0

        res += (count + 2) // 3

        return res
```

### Complexity Analysis

- **Time Complexity: O(n²)**

  In the worst case, every existing light can illuminate a large portion of the road. We iterate through each illumination range individually.

- **Space Complexity: O(n)**

  We maintain an additional `road` array of size `n`.

This approach works logically but results in TLE because of the repeated updates to the road array.

---

## 2. Optimized Approach (Difference Array + Prefix Sum)

### Intuition

The bottleneck in the brute force solution is that we update every position in an illumination range individually.

Instead of marking every position, we can record only where an illumination range starts and where it ends.

This is where a **Difference Array** becomes useful.

### Understanding the Difference Array

Suppose a light illuminates positions from index `2` to index `5`.

Instead of updating all six? No, we only need to record two changes:

- At index `2`, illumination starts: `diff[2] += 1`
- At index `6`, illumination ends: `diff[6] -= 1`

We use `r + 1` because the right boundary itself must remain illuminated.

For every existing light, we calculate its valid illumination range:

```python
l = max(0, i-v)
r = min(n-1, i+v)

diff[l] += 1
diff[r+1] -= 1
```

We don't need to visit every position inside the range.

Each light now requires only two updates, regardless of how large its illumination range is.

### Recovering the Coverage Using Prefix Sum

After processing all the lights, we calculate the prefix sum of the difference array.

The running prefix sum tells us how many existing lights illuminate the current position.

- If `prefix == 0`, no existing light illuminates this position.
- If `prefix > 0`, at least one existing light illuminates this position.

We don't even need another array to store the coverage. We can calculate it while traversing the road.

### Counting Additional Lights

We use the same counting logic from the brute force solution.

Maintain `count` to track consecutive dark positions.

- If the current position is dark, increment `count`.
- If the current position is illuminated, calculate the number of additional lights required for the preceding dark segment.

The formula is:

```python
(count + 2) // 3
```

This is equivalent to taking the ceiling of `count / 3`.

For example:

| Consecutive dark positions | Additional lights |
|---:|---:|
| 1 | 1 |
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 2 |
| 6 | 2 |
| 7 | 3 |

Finally, we process the remaining dark segment after the loop.

### Python Solution

```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v == 0:
                continue

            l = max(0, i-v)
            r = min(n-1, i+v)

            diff[l] += 1
            diff[r+1] -= 1

        res = 0
        count = 0
        prefix = 0

        for i in range(n):
            prefix += diff[i]

            if prefix == 0:
                count += 1
            else:
                res += (count+2) // 3
                count = 0

        res += (count+2) // 3

        return res
```

### Complexity Analysis

- **Time Complexity: O(n)**

  1. Iterate through the input and record illumination boundaries: O(n).
  2. Calculate prefix sums and count dark segments: O(n).

  Each position is processed a constant number of times.

- **Space Complexity: O(n)**

  We use a difference array of size `n + 1`.

---

## 3. C Solution

The same difference array and prefix sum technique can be implemented in C.

```c
int minLights(int* lights, int lightsSize) {
    int n = lightsSize;
    int* diff = calloc(n+1, sizeof(int));

    for (int i = 0; i < n; i++) {
        int v = lights[i];

        if (v == 0) continue;

        int l = (0 > i-v) ? 0 : i-v;
        int r = (n-1 < i+v) ? n-1 : i+v;

        diff[l]++;
        diff[r+1]--;
    }

    int res = 0, count = 0, prefix = 0;

    for (int i = 0; i < n; i++) {
        prefix += diff[i];

        if (prefix == 0) {
            count++;
        } else {
            res += (count+2)/3;
            count = 0;
        }
    }

    res += (count+2)/3;

    free(diff);

    return res;
}
```

### C Implementation Notes

- `calloc(n+1, sizeof(int))` allocates the difference array and initializes all elements to zero.
- `diff[l]++` records the beginning of an illumination range.
- `diff[r+1]--` records the end of the range.
- `prefix` maintains the number of active illumination ranges.
- `free(diff)` releases the dynamically allocated memory.

---

## 4. What I Learned

This problem was a good example of how an apparently straightforward simulation can become inefficient.

My initial approach directly simulated every illumination range by visiting each position individually. Although the logic was correct, overlapping ranges caused repeated updates.

The important optimization was recognizing that I didn't need to know every individual update. I only needed to know where each range started and ended.

**Key concepts learned:**

1. **Difference Array:** Efficiently handles multiple range updates without visiting every element in each range.
2. **Prefix Sum:** Reconstructs the actual coverage at each position from the recorded boundary changes.
3. **Greedy Counting:** A consecutive dark segment of length `k` requires `(k + 2) // 3` additional lights.

### Final Complexity Comparison

| Approach | Time Complexity | Space Complexity |
|---|---|---|
| Brute Force | O(n²) | O(n) |
| Difference Array + Prefix Sum | O(n) | O(n) |

The main takeaway: When repeatedly updating ranges, consider whether a difference array can replace individual element updates.