#include <stdio.h>
#include <string.h>
static int E4[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static int E3[3][2]={{0,1},{0,2},{1,2}};
static int rest[16384][4]; static int lifts[512][32];
static int t3id(int d,int l,int c){return d|(l<<3)|(c<<6);}
int main(void){
  for(int id=0;id<16384;id++){int dd=id&15,ll=(id>>4)&15,cc=(id>>8)&63;
    for(int j=0;j<4;j++){int keep[3],n=0;
      for(int v=0;v<4;v++) if(v!=j) keep[n++]=v;
      int d3=0,l3=0,c3=0;
      for(int v=0;v<3;v++){d3|=((dd>>keep[v])&1)<<v; l3|=((ll>>keep[v])&1)<<v;}
      for(int e=0;e<3;e++){int x=keep[E3[e][0]],y=keep[E3[e][1]];
        int lo=x<y?x:y,hi=x<y?y:x,idx=-1;
        for(int q=0;q<6;q++) if(E4[q][0]==lo&&E4[q][1]==hi) idx=q;
        c3|=((cc>>idx)&1)<<e;}
      rest[id][j]=t3id(d3,l3,c3);}}
  for(int r=0;r<512;r++){int d3=r&7,l3=(r>>3)&7,c3=(r>>6)&7,n=0;
    for(int dj=0;dj<2;dj++)for(int lj=0;lj<2;lj++)for(int st=0;st<8;st++){
      int dd=dj|(d3<<1), ll=lj|(l3<<1), cc=0, map3[3]={3,4,5};
      for(int e=0;e<3;e++) cc|=((c3>>e)&1)<<map3[e];
      cc|=(st&1)<<0; cc|=((st>>1)&1)<<1; cc|=((st>>2)&1)<<2;
      lifts[r][n++]=dd|(ll<<4)|(cc<<8);}}
  int bad=0,dup=0;
  for(int r=0;r<512;r++){
    for(int t=0;t<32;t++) if(rest[lifts[r][t]][0]!=r) bad++;
    for(int t=0;t<32;t++)for(int u=t+1;u<32;u++) if(lifts[r][t]==lifts[r][u]) dup++;
  }
  printf("round-trip failures: %d (of 16384)\n", bad);
  printf("duplicate lifts: %d\n", dup);
  // every n=4 term must be the lift of its own coord-0 restriction
  int miss=0;
  for(int id=0;id<16384;id++){int r=rest[id][0],ok=0;
    for(int t=0;t<32;t++) if(lifts[r][t]==id) ok=1;
    if(!ok) miss++;}
  printf("n=4 terms not covered by lifts of their restriction: %d\n", miss);
  return 0;
}
