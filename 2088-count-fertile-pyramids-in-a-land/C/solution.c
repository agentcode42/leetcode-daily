int countPyramids(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n= gridColSize[0];
    int** dp = (int**)malloc(m*sizeof(int*));
    for(int i=0;i<m;i++){
        dp[i] = (int*)malloc(n *sizeof(int));
    }
    int res = 0;

    for (int i=0;i<m;i++){
        for (int j=0;j<n;j++){
            if (grid[i][j]==0)dp[i][j]=-1;
            else if (i==0 || j==0||j==n-1)dp[i][j]=0;
            else{
                int minVal = dp[i-1][j-1];
                if (dp[i-1][j]<minVal) minVal=dp[i-1][j];
                if (dp[i-1][j+1]<minVal) minVal=dp[i-1][j+1];
                dp[i][j]=minVal+1;
                res+=dp[i][j];
            }
        }
    }
    for (int i=m-1;i>=0;i--){
        for (int j=0;j<n;j++){
            if (grid[i][j]==0)dp[i][j]=-1;
            else if (i==m-1 || j==0||j==n-1)dp[i][j]=0;
            else{

                int minVal = dp[i+1][j-1];
                if (dp[i+1][j]<minVal) minVal=dp[i+1][j];
                if (dp[i+1][j+1]<minVal) minVal=dp[i+1][j+1];
                dp[i][j]=minVal+1;
                res+=dp[i][j];
            }
        }
    }
    return res;
}