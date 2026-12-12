bool canMakeSubsequence(char* s, char* t) {
    int n=strlen(s),m = strlen(t);
    if (n>m) return false;
    int a=0,b=0;
    for(int i=0;i<m;i++){
        char ch = t[i];
        int nb = (b<n && ch==s[b])? (b+1):b;
        b = (a+1>nb)?(a+1):nb;
        if (a<n && ch==s[a])a++;
    }
    return b>=n;
}