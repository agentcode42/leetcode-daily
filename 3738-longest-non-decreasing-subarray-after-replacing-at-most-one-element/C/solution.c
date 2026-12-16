int longestSubarray(int* nums, int numsSize) {
    int n = numsSize;
    if (n==1)return 1;
    int* prefix = malloc(n*sizeof(int));
    int* suffix = malloc(n*sizeof(int));
    for (int i=0;i<n;i++){
        prefix[i]=1;
        suffix[i]=1;
    }
    int res = 1;
    for(int i=1;i<n;i++){
        if (nums[i]>=nums[i-1]){
            prefix[i]=prefix[i-1]+1;
        }
        res = (res<prefix[i])?prefix[i]:res;
    }
    for(int i=n-2;i>=0;i--){
        if (nums[i]<=nums[i+1]){
            suffix[i]=suffix[i+1]+1;
        }
    }
    res = (suffix[1]+1>res)?suffix[1]+1:res;
    res = (prefix[n-2]+1>res)?prefix[n-2]+1:res;
    for(int i=1;i<n-1;i++){
        if(nums[i-1]<=nums[i+1]){
            int curr  = prefix[i-1]+suffix[i+1]+1;
            res = (res<curr)?curr:res;
        }
        else{
            res = (res<prefix[i-1]+1)?prefix[i-1]+1:res;
            res = (res<suffix[i+1]+1)?suffix[i+1]+1:res;
        }
    }
    return res;
}







































