int longestArithmetic(int* nums, int numsSize) {
    int n = numsSize;
    int res = 1;
    int (*prefix)[2] =  malloc(sizeof(int[2])*n);
    int (*suffix)[2] =  malloc(sizeof(int[2])*n);
    prefix[0][0]=1;
    prefix[0][1]=0;
    suffix[n-1][0]=1;
    suffix[n-1][1]=0;
    for (int i=1;i<n;i++){
        int diff = nums[i]-nums[i-1];
        if (prefix[i-1][1]==diff){
            prefix[i][0]= prefix[i-1][0]+1;
            prefix[i][1]=diff;
        }
        else{
            prefix[i][0]= 2;
            prefix[i][1]=diff;
        }
        res = (res<prefix[i][0])?prefix[i][0]:res;
    }
    if(res==n)return res;
    res+=1;
    for (int i=n-2;i>=0;i--){
        int diff = nums[i+1]-nums[i];
        if (suffix[i+1][1]==diff){
            suffix[i][0]= suffix[i+1][0]+1;
            suffix[i][1]=diff;
        }
        else{
            suffix[i][0]= 2;
            suffix[i][1]=diff;
        }
    }
    for(int i=1;i<n-1;i++){
        int d = nums[i+1]-nums[i-1];
        if(d%2!=0)continue;
        int diff = d/2;

        if(prefix[i-1][1]==diff){
            res = (res<(prefix[i-1][0]+2))?(prefix[i-1][0]+2):res;
        }
        if(suffix[i+1][1]==diff){
            res = (res<suffix[i+1][0]+2)?suffix[i+1][0]+2:res;
        }
        if(prefix[i-1][1]==diff && suffix[i+1][1]==diff){
            int curr = prefix[i-1][0]+suffix[i+1][0]+1;
            res = (res<curr)?curr:res;
        }
    }
    return res;

}





















