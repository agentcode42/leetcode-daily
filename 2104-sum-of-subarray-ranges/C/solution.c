long long subArrayRanges(int* nums, int numsSize) {
    int n =numsSize;
    long long res = 0;
    int* stack = calloc(n+1,sizeof(int));
    int i =-1;
    for (int r=0;r<=n;r++){
        while (i!=-1 && ((r==n)|| (nums[stack[i]]<=nums[r]))){
            int mid = stack[i--];
            int l = (i!=-1)?stack[i]:-1;
            res+= (long long)nums[mid]*(mid-l)*(r-mid);
        }
        stack[++i]=r;
    }
    i=-1;
    for (int r=0;r<=n;r++){
        while (i!=-1 && ((r==n)|| (nums[stack[i]]>=nums[r]))){
            int mid = stack[i--];
            int l = (i!=-1)?stack[i]:-1;
            res-= (long long)nums[mid]*(mid-l)*(r-mid);
        }
        stack[++i]=r;
    }
    return res;
}