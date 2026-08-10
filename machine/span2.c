// span-2 diagonal pattern: M_1=0, diag = 0, e_1, e_2, e_1+e_2.
// mode 0: full sweep over (A_2,A_3,A_4).  Also reports whether every family
//         found satisfies the derived structure (A_2+A_3+A_4 = edge{1,2}, and
//         every edge of every A_i meets {1,2}).
// mode 1: structured sweep, A_2,A_3 inside the double star at {1,2},
//         A_4 = A_2+A_3+edge{1,2}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N,E,ea[32],eb[32];
static int det_f2(const int*rows,int T){
    int idx[9],k=0; for(int v=0;v<N;v++) if((T>>v)&1) idx[k++]=v;
    unsigned r[9];
    for(int i=0;i<k;i++){unsigned x=0;
        for(int j=0;j<k;j++) x|=((rows[idx[i]]>>idx[j])&1u)<<j; r[i]=x;}
    for(int c=0;c<k;c++){int piv=-1;
        for(int i=c;i<k;i++) if((r[i]>>c)&1){piv=i;break;}
        if(piv<0) return 0;
        unsigned t=r[c];r[c]=r[piv];r[piv]=t;
        for(int i=0;i<k;i++) if(i!=c&&((r[i]>>c)&1)) r[i]^=r[c];}
    return 1;
}
static void mk(int*rows,unsigned m,int d){
    memset(rows,0,sizeof(int)*9);
    for(int e=0;e<E;e++) if((m>>e)&1){rows[ea[e]]|=1<<eb[e];rows[eb[e]]|=1<<ea[e];}
    for(int v=0;v<N;v++) if((d>>v)&1) rows[v]|=1<<v;
}
static int isfam(int*M1,int*M2,int*M3,int*M4){
    int full=(1<<N)-1;
    for(int T=0;T<=full;T++){
        int t=det_f2(M1,T)^det_f2(M2,T)^det_f2(M3,T)^det_f2(M4,T);
        if(t!=(T==full)) return 0;}
    return 1;
}
int main(int argc,char**argv){
    N=atoi(argv[1]); int mode=atoi(argv[2]);
    E=0; for(int a=0;a<N;a++) for(int b=a+1;b<N;b++){ea[E]=a;eb[E]=b;E++;}
    int e12=-1, ds[32], nds=0;
    for(int e=0;e<E;e++){
        if(ea[e]==0&&eb[e]==1) e12=e;
        if(ea[e]<=1) ds[nds++]=e;              // edge meets {0,1}
    }
    unsigned dsmask=0; for(int j=0;j<nds;j++) dsmask|=1u<<ds[j];
    int M1[9]={0},M2[9],M3[9],M4[9];
    long long found=0,tot=0,viol=0;
    if(mode==0){
        for(unsigned m2=0;m2<(1u<<E);m2++){ mk(M2,m2,1);
        for(unsigned m3=0;m3<(1u<<E);m3++){ mk(M3,m3,2);
        for(unsigned m4=0;m4<(1u<<E);m4++){ mk(M4,m4,3); tot++;
            if(isfam(M1,M2,M3,M4)){ found++;
                unsigned x=m2^m3^m4;
                if(x!=(1u<<e12) || ((m2|m3|m4)&~dsmask)) viol++;
            }}}}
        printf("n=%d FULL: %lld configs, span-2 4-families=%lld, "
               "violating derived structure=%lld\n",N,tot,found,viol);
    } else {
        for(unsigned s2=0;s2<(1u<<nds);s2++){
            unsigned m2=0; for(int j=0;j<nds;j++) if((s2>>j)&1) m2|=1u<<ds[j];
            mk(M2,m2,1);
            for(unsigned s3=0;s3<(1u<<nds);s3++){
                unsigned m3=0; for(int j=0;j<nds;j++) if((s3>>j)&1) m3|=1u<<ds[j];
                mk(M3,m3,2); mk(M4,m2^m3^(1u<<e12),3); tot++;
                if(isfam(M1,M2,M3,M4)) found++;
            }}
        printf("n=%d structured: %lld configs, span-2 4-families=%lld\n",N,tot,found);
    }
    return 0;
}
