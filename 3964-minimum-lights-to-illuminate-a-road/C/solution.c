int minLights(int* lights, int lightsSize) {
    int n = lightsSize;
    int* diff = calloc(n+1,sizeof(int));
    for (int i=0;i<n;i++){
        int v = lights[i];
        if (v==0)continue;
        int l = (0>i-v)?0:i-v;
        int r = (n-1<i+v)?n-1:i+v;
        diff[l]++;
        diff[r+1]--;
    }
    int res =0,count=0,prefix=0;
    for (int i=0;i<n;i++){
        prefix+=diff[i];
        if (prefix==0)count++;
        else{
            res+=(count+2)/3;
            count=0;
        }
    }
    res+=(count+2)/3;
    return res;


}