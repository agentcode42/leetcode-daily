bool matchReplacement(char* s, char* sub, char** mappings, int mappingsSize, int* mappingsColSize) {
    int n = strlen(s);
    int m = strlen(sub);
    bool adj[128][128] = {false};
    for (int i=0;i<mappingsSize;i++){
        char* p = mappings[i];
        adj[p[0]][p[1]]=true;
    }
    for (int i=0;i<n-m+m;i++){
        for (int j=0;j<m;j++){
            if (s[i+j]!=sub[j]){
                if (!adj[sub[j]][s[i+j]])break;
            }
            if(j==m-1) return true;
        }
    }
    return false;
}