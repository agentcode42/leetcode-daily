/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* arrayChange(int* nums, int numsSize, int** operations, int operationsSize, int* operationsColSize, int* returnSize) {
    int index[1000001] = {-1};
    for (int i=0;i<numsSize;i++)index[nums[i]]=i;

    for (int i=0;i<operationsSize;i++){
        int x = operations[i][0];
        int y = operations[i][1];
        int idx = index[x];
        nums[idx]=y;
        index[x]=-1;
        index[y]=idx;
    }
    *returnSize = numsSize;
    return nums;
}