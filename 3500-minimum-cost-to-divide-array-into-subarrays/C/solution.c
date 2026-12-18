long long minimumCost(int* nums, int numsSize, int* cost, int costSize, int k) {
    int n =numsSize;
    long long* s = calloc(n+1,sizeof(long long));
    long long* c = calloc(n+1,sizeof(long long));
    long long* f = calloc(n+1,sizeof(long long));
    for(int i=0;i<n;i++){
        s[i+1]=s[i]+nums[i];
        c[i+1]= c[i]+cost[i];
    }
    for (int i=1;i<=n;i++){
        f[i]=LLONG_MAX;
        for(int j=0;j<i;j++){
            long long val = f[j]+s[i]*(c[i]-c[j]) + 1LL *k*(c[n]-c[j]);
            if (val<f[i])f[i]=val;
        }
    }
    return f[n];
}