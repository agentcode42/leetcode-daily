/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* toggleLightBulbs(int* bulbs, int bulbsSize, int* returnSize) {
    bool light[101]={false};
    for(int i=0;i<bulbsSize;i++){
        light[bulbs[i]]=!light[bulbs[i]];
    }
    int* res = malloc(101*sizeof(int));
    int count =0;
    for (int i=0;i<101;i++){
        if (light[i]) res[count++]=i;
    }
    *returnSize = count;
    return res;
}