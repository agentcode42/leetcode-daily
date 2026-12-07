int minimumBuckets(char* hamsters) {
    int n = strlen(hamsters);
    int i=0;
    int res = 0;
    while (i<n){
        if (hamsters[i]=='H'){
            if ((i+1<n ) && (hamsters[i+1]=='.') ){
                res+=1;
                i+=2;
            }
            else if ((i>0)&& (hamsters[i-1]=='.')){
                res+=1;
            }
            else return -1;
        }
        i+=1;
    }
    return res;
}