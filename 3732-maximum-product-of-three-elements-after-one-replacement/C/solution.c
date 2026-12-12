long long maxProduct(int* nums, int numsSize) {
    long long mx1=0,mx2 = 0;
    for(int i=0;i<numsSize;i++){
        int x = abs(nums[i]);
        if (x>mx1){
            mx2 = mx1;
            mx1 = x;
        }
        else if (x>mx2) mx2=x;
    }

    return (long long)(mx1*mx2 * 100000);
}