// Pair-pattern 4-families: M_1 = 0, diag(M_2)=0, diag(M_3)=diag(M_4)=e_1.
// "full": sweep all (A_2,A_3,A_4).  "structured": only A_2 a star at vertex 1
// and A_4 = A_3 + A_2, the shape the derivation forces at even n.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int N, E, ea[32], eb[32];

static int det_f2(const int *rows, int T){
    int idx[8], k=0;
    for(int v=0; v<N; v++) if((T>>v)&1) idx[k++]=v;
    unsigned r[8];
    for(int i=0;i<k;i++){ unsigned x=0;
        for(int j=0;j<k;j++) x |= ((rows[idx[i]]>>idx[j])&1u)<<j;
        r[i]=x; }
    for(int c=0;c<k;c++){
        int piv=-1;
        for(int i=c;i<k;i++) if((r[i]>>c)&1){piv=i;break;}
        if(piv<0) return 0;
        unsigned t=r[c]; r[c]=r[piv]; r[piv]=t;
        for(int i=0;i<k;i++) if(i!=c && ((r[i]>>c)&1)) r[i]^=r[c];
    }
    return 1;
}
static void mk(int *rows, unsigned m, int d){
    memset(rows,0,sizeof(int)*8);
    for(int e=0;e<E;e++) if((m>>e)&1){ rows[ea[e]]|=1<<eb[e]; rows[eb[e]]|=1<<ea[e]; }
    for(int v=0;v<N;v++) if((d>>v)&1) rows[v]|=1<<v;
}
static int isfam(int *M1,int *M2,int *M3,int *M4){
    int full=(1<<N)-1;
    for(int T=0;T<=full;T++){
        int t = det_f2(M1,T)^det_f2(M2,T)^det_f2(M3,T)^det_f2(M4,T);
        if(t != (T==full)) return 0;
    }
    return 1;
}
int main(int argc,char**argv){
    N=atoi(argv[1]); int structured=atoi(argv[2]);
    E=0; for(int a=0;a<N;a++) for(int b=a+1;b<N;b++){ea[E]=a;eb[E]=b;E++;}
    int star[8], ns=0;
    for(int e=0;e<E;e++) if(ea[e]==0) star[ns++]=e;
    int M1[8]={0},M2[8],M3[8],M4[8];
    long long found=0, tot=0;
    if(structured){
        for(unsigned ss=0; ss<(1u<<ns); ss++){
            unsigned m2=0;
            for(int j=0;j<ns;j++) if((ss>>j)&1) m2|=1u<<star[j];
            mk(M2,m2,0);
            for(unsigned m3=0; m3<(1u<<E); m3++){
                mk(M3,m3,1); mk(M4,m3^m2,1); tot++;
                if(isfam(M1,M2,M3,M4)){ found++;
                    if(found<4) printf("  FOUND m2=%u m3=%u\n",m2,m3); }
            }
        }
    } else {
        for(unsigned m2=0;m2<(1u<<E);m2++){ mk(M2,m2,0);
            for(unsigned m3=0;m3<(1u<<E);m3++){ mk(M3,m3,1);
                for(unsigned m4=0;m4<(1u<<E);m4++){ mk(M4,m4,1); tot++;
                    if(isfam(M1,M2,M3,M4)){ found++;
                        if(found<4) printf("  FOUND m2=%u m3=%u m4=%u\n",m2,m3,m4); }
                }}}
    }
    printf("n=%d %s: %lld configs, pair-pattern 4-families = %lld\n",
           N, structured?"structured":"FULL", tot, found);
    return 0;
}
