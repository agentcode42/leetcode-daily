int minimumAverageDifference(int* nums, int numsSize) {
    long long total = 0;
    long long left = 0;
    long long min_avg = 0;
    int res = 0;

    for (int i = 0; i < numsSize; i++)total += nums[i];
    min_avg = total;

    for (int i = 0; i < numsSize; i++) {
        left += nums[i];

        int leftAvg = left / (i + 1);

        int rightAvg = (i == numsSize - 1)
            ? 0
            : (total - left) / (numsSize - i - 1);

        int diff = abs(leftAvg - rightAvg);

        if (diff < min_avg) {
            min_avg = diff;
            res = i;
        }
    }

    return res;
}