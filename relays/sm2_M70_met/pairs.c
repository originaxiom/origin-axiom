/* Two wandering ways on a grid of d directions, begun about sqrt(n) apart; w ways, k of them meeting. For each pair (or three ways, d = 3) the count of meetings N; output sums for prices on the same walks. gcc -O2 pairs.c -lm ; ./a.out d n samples seed */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static uint64_t s; static uint64_t rnd(){ s^=s<<13; s^=s>>7; s^=s<<17; return s*0x2545F4914F6CDD1DULL; }
int main(int c,char**v){ int d=atoi(v[1]),n=atoi(v[2]); long S=atol(v[3]); s=atoll(v[4])*0x9E3779B97F4A7C15ULL+88172645463325252ULL; for(int i=0;i<9;i++)rnd();
  int sz=1; while(sz<4*(n+1))sz*=2; uint64_t*K=calloc(sz,8); int*C=calloc(sz,4),*st=malloc(sz*4); int off=(int)lround(sqrt((double)n/d)); double k1=1-exp(-.1),m=0,a=0,b=0,g[20][3]; memset(g,0,sizeof g);
  for(long t=0;t<S;t++){ int x[6]={0}; int u=0; for(int i=0;i<=n;i++){ uint64_t q=1; for(int j=0;j<d;j++)q=q*8191+(uint64_t)(x[j]+4000); int h=(q*0x9E3779B97F4A7C15ULL>>40)&(sz-1); while(K[h]&&K[h]!=q)h=(h+1)&(sz-1); if(!K[h]){K[h]=q;st[u++]=h;} C[h]++; uint64_t r=rnd()>>33; int e=r%(2*d); x[e>>1]+=e&1?1:-1; }
    for(int j=0;j<d;j++)x[j]=off; if((off*d)&1)x[0]++; long N=0; for(int i=0;i<=n;i++){ uint64_t q=1; for(int j=0;j<d;j++)q=q*8191+(uint64_t)(x[j]+4000); int h=(q*0x9E3779B97F4A7C15ULL>>40)&(sz-1); while(K[h]&&K[h]!=q)h=(h+1)&(sz-1); if(K[h])N+=C[h]; uint64_t r=rnd()>>33; int e=r%(2*d); x[e>>1]+=e&1?1:-1; }
    for(int i=0;i<u;i++){K[st[i]]=0;C[st[i]]=0;} int B=t*20/S; g[B][0]+=N; g[B][1]+=1-exp(-.1*N); g[B][2]+=N>0; }
  (void)k1;(void)m;(void)a;(void)b; for(int i=0;i<20;i++)printf("%d %d %.17g %.17g %.17g\n",d,n,g[i][0]*20/S,g[i][1]*20/S,g[i][2]*20/S); }
