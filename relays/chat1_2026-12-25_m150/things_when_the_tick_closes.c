/* Todd-Coxeter (HLT with lookahead by full scans) : cosets of <a> in <a,b | b = a a b' > a, a^k>. Usage: tc k limit */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int *T,*P,lim,n; static long live;
#define E(x,c) T[4L*(x)+(c)]
static int f(int x){while(P[x]!=x){P[x]=P[P[x]];x=P[x];}return x;}
static int *Q;static long qh,qt;
static void join(int a,int b){a=f(a);b=f(b);if(a==b)return;if(a>b){int t=a;a=b;b=t;}P[b]=a;live--;Q[qt++]=b;}
static void run(){while(qh<qt){int y=Q[qh++];for(int c=0;c<4;c++){int z=E(y,c);if(z<0)continue;E(y,c)=-1;if(E(z,c^1)==y)E(z,c^1)=-1;
 int x=f(y);z=f(z);if(E(x,c)>=0)join(E(x,c),z);else{E(x,c)=z;}
 x=f(x);z=f(z);if(E(z,c^1)>=0)join(E(z,c^1),x);else E(z,c^1)=x;}}qh=qt=0;}
static int def(int x,int c){if(n>=lim)return -1;int y=n++;P[y]=y;for(int k=0;k<4;k++)E(y,k)=-1;E(x,c)=y;E(y,c^1)=x;live++;return y;}
static int scan(int s,const int*w,int L,int fill){for(;;){int x=f(s),i=0,j=L-1,y=x;
 while(i<=j&&E(x,w[i])>=0){x=f(E(x,w[i]));i++;}if(i>j){if(x!=y){join(x,y);run();}return 1;}
 while(j>=i&&E(y,w[j]^1)>=0){y=f(E(y,w[j]^1));j--;}
 if(j<i){join(x,y);run();return 1;}if(i==j){E(x,w[i])=y;E(y,w[i]^1)=x;return 1;}
 if(!fill)return 1;if(def(x,w[i])<0)return 0;}}
int main(int c,char**v){int k=atoi(v[1]);lim=atoi(v[2]);T=malloc(16L*lim);P=malloc(4L*lim);Q=malloc(4L*lim+64);
 int r1[]={0,0,3,0,2,1,1,3},r2[64];for(int i=0;i<k;i++)r2[i]=0;int r3[64];for(int i=0;i<k;i++)r3[i]=2;int s[]={0};
 /* a=0 A=1 b=2 B=3 ; a a B a b A A = b */
 n=1;P[0]=0;live=1;for(int i=0;i<4;i++)E(0,i)=-1;scan(0,s,1,1);
 for(int i=0;i<n;i++){if(P[i]!=i)continue;if(!scan(i,r1,8,1)||(P[i]==i&&!scan(i,r2,k,1))||(P[i]==i&&!scan(i,r3,k,1))){
   for(int q=0;q<n;q++)if(P[q]==q){scan(q,r1,8,0);if(P[q]==q)scan(q,r2,k,0);if(P[q]==q)scan(q,r3,k,0);}printf("k=%d did not close below %d (alive %ld)\n",k,lim,live);return 1;}
   if(P[i]==i)for(int c=0;c<4;c++)if(E(i,c)<0)def(i,c);}
 long al=0;for(int i=0;i<n;i++)if(P[i]==i)al++;printf("k=%d closes: %ld things (%d cosets used)\n",k,al,n);return 0;}
