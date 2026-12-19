bool isPrefixString(char* s, char** words, int wordsSize) {
    int n = strlen(s);
    int i = 0;
    for(int w = 0;w<wordsSize;w++){
        for (int c= 0;words[w][c]!='\0';c++){
            if(i<n && words[w][c]==s[i])i++;
            else return false;
        }
        if(i==n)return true;
    }
    return false;
}