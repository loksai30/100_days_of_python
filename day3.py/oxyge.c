#include <stdio.h>

int main(){
    //a is oxygen per second
    //s=sealent
    int a[100000],sealedtotal=0,v1,v2,s[100000],ratio[100000],totalsealents=100000,remaining,totalleaks,store,leaksblocked=0;
    printf("total no.of leaks");
    scanf("%d",&totalleaks);
    for(int i=0;i<totalleaks;i++){
        scanf("%d",&a[i]);
        scanf("%d",&s[i]);
        ratio[i]=a[i]/s[i];
    }
    for(int i=0;i<totalleaks-1;i++){
        for(int j=i+1;j<totalleaks;j++){
            if(ratio[i]<ratio[j]){
                store=ratio[i];
                ratio[i]=ratio[j];
                ratio[j]=ratio[i];

                v1=a[i];
                a[i]=a[j];
                a[j]=a[i];

                v2=s[i];
                s[i]=s[j];
                s[j]=s[i];
            }
        }
    }

for (int i=0;sealedtotal<=1000000;i++){
    sealedtotal+=s[i];
    if(sealedtotal<=100000){
        leaksblocked+=a[i];
    }
    else{
        sealedtotal-=s[i];
        remaining=1000000-sealedtotal;
        leaksblocked+=(a[i]*remaining)/s[i];
        break;
    }
}
printf("leaks blocked: %d",leaksblocked);

}