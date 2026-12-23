long long appealSum(char* s) {
    int n = strlen(s);
    long long res = 0;
    int last[26];
    for(int i=0;i<26;i++)last[i]=-1;

    for(int i=0;i<n;i++){
        int c = s[i]-'a';
        res+=(long long)(i-last[c])*(n-i);
        last[c]=i;
    }
    return res;
}