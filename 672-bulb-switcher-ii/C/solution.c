int flipLights(int n, int presses) {
    if (n>3) n = 3;
    int m = presses;
    if (n==1){
        if (m==0)return 1;
        else if (m==1)return 2;
        else if (m==2)return 2;
        return 2;
    }
    else if (n==2){
        if (m==0)return 1;
        else if (m==1)return 3;
        else if (m==2)return 4;
        return 4;
    }
    else{
        if (m==0)return 1;
        else if (m==1)return 4;
        else if (m==2)return 7;
        return 8;
    }

}