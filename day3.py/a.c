#include <stdio.h>
#define  max 100000
int main(){
    int len=0,i;
    char line[10000];
    fgets(line,max,stdin);
    for ( i=1;line[i]!='\n';i++){
        if(line[i]==line[i-1]){
            len=1;
        }
    }
    if(len==1) printf("%d len",len);
    else printf("%d len",i);
}