/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** findFarmland(int** land, int landSize, int* landColSize, int* returnSize, int** returnColumnSizes) {
    int row = landSize,col= landColSize[0];
    int** res= malloc(row*col*sizeof(int*));
    for(int i=0;i<row*col;i++){
        res[i]=malloc(4*sizeof(int));
    } 
    int count = 0;
    for (int i=0;i<row;i++){
        for (int j =0;j<col;j++){
            if(land[i][j]==0)continue;
            int r1=i,r2=i;
            int c1=j,c2=j;
            for(int r=r1;r<row;r++){
                if (land[r][c1])r2=r;
                else break;
            }
            for (int c=c1;c<col;c++){
                if(land[r2][c])c2=c;
                else break;
            }
            res[count][0]=r1;
            res[count][1]=c1;
            res[count][2]=r2;
            res[count][3]=c2;
            count+=1;
            for (int r=r1;r<=r2;r++){
                for (int c=c1;c<=c2;c++)land[r][c]=0;
            }
        }
    }
    *returnSize = count;
    *returnColumnSizes = malloc(count*sizeof(int));
    for(int i=0;i<count;i++){
        (*returnColumnSizes)[i]=4;
    }
    return res;
}




# we use extra space to store the result, which is more efficient than allocating memory for each row separately. This reduces the number of malloc calls and improves performance.

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** findFarmland(int** land, int landSize, int* landColSize, int* returnSize, int** returnColumnSizes) {
    int row = landSize,col = landColSize[0];
    int** res = malloc(row*col*sizeof(int*));
    int* data = malloc(row*col*4*sizeof(int));
    for (int i=0;i<row*col;i++){
        res[i]=data + i*4;
    }
    int count = 0;
    for(int i=0;i<row;i++){
        for(int j =0;j<col;j++){
            if(land[i][j]==0)continue;
            int r1=i,r2=i;
            int c1=j,c2=j;
            for(int r=r1;r<row;r++){
                if (land[r][c1])r2=r;
                else break;
            }
            for (int c=c1;c<col;c++){
                if (land[r2][c])c2=c;
                else break;
            }
            res[count][0]=r1;
            res[count][1]=c1;
            res[count][2]=r2;
            res[count][3]=c2;
            count++;

            for (int r=r1;r<=r2;r++){
                for(int c=c1;c<=c2;c++)land[r][c]=0;
            }

        }
    }
    *returnSize = count;
    *returnColumnSizes= malloc(count*sizeof(int));
    for(int i=0;i<count;i++){
        (*returnColumnSizes)[i]=4;
    }
    return res;
}











































