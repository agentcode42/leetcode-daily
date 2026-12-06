char* resultingString(char* s) {
    int n = strlen(s);
    char* stack = (char*)malloc((n+1)*sizeof(char));
    int top = 0;
    for (int i=0;i<n;i++){
        char c = s[i];
        if (top>0){
            int d = abs(stack[top-1]-c);
            if (d==1 || d==25){
                top--;
                continue;
            }
            
        }
        stack[top++]=c;
    }
    stack[top]='\0';
    return stack;

}