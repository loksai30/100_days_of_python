#include <stdio.h>
#include <string.h>
#define  max 100000
int function(char line[]){
    int len=0,i;
    for ( i=1;line[i]!='\n';i++){
        if(line[i]==line[i-1]){
            len=1;
        }
    }
    if(len==1) return len;
    else return i;
}
int main(){
   
    char line[max];
    int sum=0;
    while(1){
        fgets(line,max,stdin);
        sum+=function(line);
       // printf("%c%d",line[3],strncmp(line,"zzzzzzzzz\n\0",3));
        if(strcmp(line,"zzzzzzzzzzzz\n\0")==0){
            break;
        }
        // printf("%s",line);
    }
    printf("%d",sum-1);
}