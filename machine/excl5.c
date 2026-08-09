// frank_3(F_4) >= 6 attempt: exclude 5-term decompositions of F_4 over
// the true 16384-term dictionary, by restriction against the n=3
// censuses. Valid restriction multisets: the 5-term census members,
// and 4-term census members with one element doubled (single merger;
// double mergers leave <=3 terms, impossible as frank_3(F_3)=4).
// Anchor on coordinate 0; prune with presence and pair co-occurrence.
// Usage: excl5 <shard> <nshards>   (reads c5census.txt, t4census.txt)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <complex.h>
#include <math.h>

#define N3 512
#define NA 5
static uint64_t *valid; static long long nvalid;
static uint8_t present[N3];
static uint64_t pairok[N3][N3/64];

static int cmp64(const void *a, const void *b){
    uint64_t x=*(const uint64_t*)a, y=*(const uint64_t*)b;
    return x<y?-1:x>y?1:0;
}
static uint64_t packm(int *v){          // v sorted, 5 ids of 9 bits
    uint64_t k=0; for(int i=0;i<5;i++) k=(k<<9)|(uint64_t)v[i]; return k;
}
static void sort5(int *a){
    for(int i=1;i<5;i++){int x=a[i],j=i-1;while(j>=0&&a[j]>x){a[j+1]=a[j];j--;}a[j+1]=x;}
}
static int inval(uint64_t k){
    long long lo=0,hi=nvalid-1;
    while(lo<=hi){long long m=(lo+hi)/2; if(valid[m]==k)return 1;
        if(valid[m]<k)lo=m+1; else hi=m-1;}
    return 0;
}

// n=4 term encoding: id = d(4) | lin(4)<<4 | cross(6)<<8   (14 bits)
static int E4[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static int E3[3][2]={{0,1},{0,2},{1,2}};
static int rest[16384][4];              // restriction ids
static int lifts[N3][32];               // lifts at coordinate 0

static int t3id(int d,int l,int c){ return d*64 + l*8 + c; }

int main(int argc,char**argv){
    int shard=atoi(argv[1]), nsh=atoi(argv[2]);
    // load censuses
    FILE*f=fopen("c5census.txt","r");
    long long cap=400000; valid=malloc(cap*sizeof(uint64_t)); nvalid=0;
    int a,b,c,d,e; char line[256];
    while(fgets(line,sizeof line,f)){
        if(sscanf(line,"HIT (%d, %d, %d, %d, %d)",&a,&b,&c,&d,&e)==5){
            int v[5]={a,b,c,d,e}; sort5(v);
            if(nvalid==cap){cap*=2; valid=realloc(valid,cap*sizeof(uint64_t));}
            valid[nvalid++]=packm(v);
        }
    }
    fclose(f);
    f=fopen("t4census.txt","r");
    while(fgets(line,sizeof line,f)){
        if(sscanf(line,"(%d, %d, %d, %d)",&a,&b,&c,&d)==4){
            int base[4]={a,b,c,d};
            for(int i=0;i<4;i++){
                int v[5]={base[0],base[1],base[2],base[3],base[i]};
                sort5(v);
                if(nvalid==cap){cap*=2; valid=realloc(valid,cap*sizeof(uint64_t));}
                valid[nvalid++]=packm(v);
            }
        }
    }
    fclose(f);
    qsort(valid,nvalid,sizeof(uint64_t),cmp64);
    long long w=0; for(long long i=0;i<nvalid;i++) if(i==0||valid[i]!=valid[i-1]) valid[w++]=valid[i];
    nvalid=w;
    fprintf(stderr,"valid multisets: %lld\n",nvalid);
    // presence and pair tables
    for(long long i=0;i<nvalid;i++){
        uint64_t k=valid[i]; int v[5];
        for(int j=4;j>=0;j--){v[j]=k&511;k>>=9;}
        for(int x=0;x<5;x++){present[v[x]]=1;
            for(int y=0;y<5;y++) pairok[v[x]][v[y]>>6]|=1ull<<(v[y]&63);}
    }
    // restriction table for all n=4 terms
    for(int id=0;id<16384;id++){
        int dd=id&15, ll=(id>>4)&15, cc=(id>>8)&63;
        for(int j=0;j<4;j++){
            int keep[3],n=0; for(int v2=0;v2<4;v2++) if(v2!=j) keep[n++]=v2;
            int d3=0,l3=0,c3=0;
            for(int v2=0;v2<3;v2++){
                d3|=((dd>>keep[v2])&1)<<v2; l3|=((ll>>keep[v2])&1)<<v2;
            }
            for(int ee=0;ee<3;ee++){
                int x=keep[E3[ee][0]],y=keep[E3[ee][1]];
                int lo=x<y?x:y, hi=x<y?y:x, idx=-1;
                for(int q=0;q<6;q++) if(E4[q][0]==lo&&E4[q][1]==hi) idx=q;
                c3|=((cc>>idx)&1)<<ee;
            }
            rest[id][j]=t3id(d3,l3,c3);
        }
    }
    // lifts at coordinate 0
    for(int r=0;r<N3;r++){
        int d3=r/64,l3=(r/8)%8,c3=r%8,n=0;
        for(int dj=0;dj<2;dj++)for(int lj=0;lj<2;lj++)for(int st=0;st<8;st++){
            int dd=(dj)|(((d3)&7)<<1), ll=(lj)|(((l3)&7)<<1), cc=0;
            // cross: edges among {1,2,3} come from c3; edges (0,*) from st
            int map3[3]={3,4,5};      // (1,2),(1,3),(2,3)
            for(int ee=0;ee<3;ee++) cc|=((c3>>ee)&1)<<map3[ee];
            cc|=(st&1)<<0; cc|=((st>>1)&1)<<1; cc|=((st>>2)&1)<<2;
            lifts[r][n++]=dd|(ll<<4)|(cc<<8);
        }
    }
    // SELF-VALIDATION: sample census entries must have residual ~0 under
    // this program's own dictionary indexing. Catches encoding mismatch.
    {
        double complex V[N3][8];
        int Ed[3][2]={{0,1},{0,2},{1,2}};
        for(int t=0;t<N3;t++){int d=t/64,l=(t/8)%8,c=t%8;
            for(int z=0;z<8;z++){int zb[3]={z&1,(z>>1)&1,(z>>2)&1};
                int de=0,ex=0;
                for(int v=0;v<3;v++){de+=((d>>v)&1)*zb[v]; ex+=((l>>v)&1)*zb[v];}
                for(int e=0;e<3;e++) ex+=((c>>e)&1)*zb[Ed[e][0]]*zb[Ed[e][1]];
                double complex ip=cpow(I,de);
                V[t][z]=ip*((ex&1)?-1.0:1.0);}}
        double complex Fv[8];
        for(int z=0;z<8;z++){int zb[3]={z&1,(z>>1)&1,(z>>2)&1};
            Fv[z]=cexp(I*M_PI*(zb[0]+zb[1]+zb[2])/4.0);}
        int checked=0,failed=0;
        for(long long i=0;i<nvalid && checked<50;i+=nvalid/50+1){
            uint64_t kk=valid[i]; int v5[5];
            for(int j=4;j>=0;j--){v5[j]=kk&511;kk>>=9;}
            // Gram-Schmidt residual of Fv on span{V[v5[.]]}
            double complex r[8]; for(int z=0;z<8;z++) r[z]=Fv[z];
            double complex B[5][8]; int nb=0;
            for(int s2=0;s2<5;s2++){
                double complex q[8]; for(int z=0;z<8;z++) q[z]=V[v5[s2]][z];
                for(int t2=0;t2<nb;t2++){double complex ip2=0;
                    for(int z=0;z<8;z++) ip2+=conj(B[t2][z])*q[z];
                    for(int z=0;z<8;z++) q[z]-=ip2*B[t2][z];}
                double nn=0; for(int z=0;z<8;z++) nn+=creal(q[z]*conj(q[z]));
                if(nn<1e-12) continue;
                nn=sqrt(nn); for(int z=0;z<8;z++) B[nb][z]=q[z]/nn; nb++;}
            for(int t2=0;t2<nb;t2++){double complex ip2=0;
                for(int z=0;z<8;z++) ip2+=conj(B[t2][z])*r[z];
                for(int z=0;z<8;z++) r[z]-=ip2*B[t2][z];}
            double rn=0; for(int z=0;z<8;z++) rn+=creal(r[z]*conj(r[z]));
            checked++; if(rn>1e-12) failed++;
        }
        fprintf(stderr,"self-validation: %d census entries checked, %d FAILED\n",
                checked,failed);
        if(failed){fprintf(stderr,"ENCODING MISMATCH - aborting\n"); return 2;}
    }

    // sweep anchors
    long long surv=0, done=0;
    for(long long ai=0; ai<nvalid; ai++){
        if(ai%nsh!=shard) continue;
        uint64_t k=valid[ai]; int anc[5];
        for(int j=4;j>=0;j--){anc[j]=k&511;k>>=9;}
        done++;
        int ch[3]={1,2,3};
        int L[5][32];
        for(int s=0;s<5;s++) memcpy(L[s],lifts[anc[s]],sizeof L[s]);
        int r0[3][32],r1[3][32],r2[3][32],r3[3][32],r4[3][32];
        for(int j=0;j<3;j++)for(int t=0;t<32;t++){
            r0[j][t]=rest[L[0][t]][ch[j]]; r1[j][t]=rest[L[1][t]][ch[j]];
            r2[j][t]=rest[L[2][t]][ch[j]]; r3[j][t]=rest[L[3][t]][ch[j]];
            r4[j][t]=rest[L[4][t]][ch[j]];
        }
        for(int t0=0;t0<32;t0++){
            int ok0=1; for(int j=0;j<3&&ok0;j++) if(!present[r0[j][t0]]) ok0=0;
            if(!ok0) continue;
            for(int t1=0;t1<32;t1++){
                int ok1=1;
                for(int j=0;j<3&&ok1;j++){
                    int x=r1[j][t1]; if(!present[x]) ok1=0;
                    else if(!((pairok[r0[j][t0]][x>>6]>>(x&63))&1)) ok1=0;
                }
                if(!ok1) continue;
                for(int t2=0;t2<32;t2++){
                    int ok2=1;
                    for(int j=0;j<3&&ok2;j++){
                        int x=r2[j][t2];
                        if(!present[x]) ok2=0;
                        else if(!((pairok[r0[j][t0]][x>>6]>>(x&63))&1)) ok2=0;
                        else if(!((pairok[r1[j][t1]][x>>6]>>(x&63))&1)) ok2=0;
                    }
                    if(!ok2) continue;
                    for(int t3=0;t3<32;t3++){
                        int ok3=1;
                        for(int j=0;j<3&&ok3;j++){
                            int x=r3[j][t3];
                            if(!present[x]) ok3=0;
                            else if(!((pairok[r0[j][t0]][x>>6]>>(x&63))&1)) ok3=0;
                            else if(!((pairok[r1[j][t1]][x>>6]>>(x&63))&1)) ok3=0;
                            else if(!((pairok[r2[j][t2]][x>>6]>>(x&63))&1)) ok3=0;
                        }
                        if(!ok3) continue;
                        for(int t4=0;t4<32;t4++){
                            int good=1;
                            for(int j=0;j<3&&good;j++){
                                int v[5]={r0[j][t0],r1[j][t1],r2[j][t2],
                                          r3[j][t3],r4[j][t4]};
                                sort5(v);
                                if(!inval(packm(v))) good=0;
                            }
                            if(good){
                                surv++;
                                printf("SURV %d %d %d %d %d\n",
                                  L[0][t0],L[1][t1],L[2][t2],L[3][t3],L[4][t4]);
                            }
                        }
                    }
                }
            }
        }
        if(done%2000==0) fprintf(stderr,"shard %d: %lld anchors, %lld surv\n",
                                 shard,done,surv);
    }
    fprintf(stderr,"shard %d DONE: %lld anchors, %lld survivors\n",shard,done,surv);
    printf("DONE %lld %lld\n",done,surv);
    return 0;
}
