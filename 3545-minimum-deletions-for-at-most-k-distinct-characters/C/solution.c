int cmpr(const void* a,const void* b){
    return (*(int*)a) - (*(int*)b);
}
int minDeletion(char* s, int k) {
    int count[26] = {0};
    for(int i=0;s[i]!='\0';i++){
        count[s[i]-'a']++;
    }
    qsort(count,26,sizeof(int),cmpr);
    int sum = 0;
    for (int i=0;i<26-k;i++){
        sum+=count[i];
    }
    return sum;
}