/* Pieces of space by chance: n tetrahedra, faces glued two and two by chance. Kept: in one piece, no edge glued to itself turned round, one corner whose link is a torus (the wall), all others with a sphere (nothing) or a projective plane (a special point) for a link.
   pieces n seconds seed ; prints n and for each face its partner and the way it is glued, and the kind of each corner */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static unsigned long long z; static unsigned rnd(unsigned k){z^=z<<13;z^=z>>7;z^=z<<17;return (unsigned)((z>>11)%k);}
static int par[512],sg[512]; static int find(int x,int*s){int q=0;while(par[x]!=x){q^=sg[x];x=par[x];}*s=q;return x;}
static int join(int x,int y,int s){int a,b;int p=find(x,&a),q=find(y,&b);if(p==q)return (a^b)==s;par[p]=q;sg[p]=a^b^s;return 1;}
static const int EV[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}; static int EI[4][4];
int main(int c,char**v){int n=atoi(v[1]);double T=atof(v[2]);z=88172645463325252ull^(strtoull(v[3],0,10)*2654435761ull+977ull*n);for(int i=0;i<30;i++)rnd(2);for(int i=0;i<6;i++){EI[EV[i][0]][EV[i][1]]=i;EI[EV[i][1]][EV[i][0]]=i;}
 clock_t t0=clock();long tried=0,kept=0;int F=4*n,mate[64],g[64][4];
 while((tried&1023)||(double)(clock()-t0)/CLOCKS_PER_SEC<T){tried++;int o[64];for(int i=0;i<F;i++)o[i]=i;for(int i=F-1;i>0;i--){int j=rnd(i+1),x=o[i];o[i]=o[j];o[j]=x;}
  for(int i=0;i<F;i+=2){int p=o[i],q=o[i+1],fp=p&3,fq=q&3,a[3],b[3],k=0;for(int x=0;x<4;x++)if(x!=fp)a[k++]=x;k=0;for(int x=0;x<4;x++)if(x!=fq)b[k++]=x;for(int x=2;x>0;x--){int y=rnd(x+1),w=b[x];b[x]=b[y];b[y]=w;}
   mate[p]=q;mate[q]=p;g[p][fp]=fq;g[q][fq]=fp;for(int x=0;x<3;x++){g[p][a[x]]=b[x];g[q][b[x]]=a[x];}}
  int good=1;for(int i=0;i<6*n;i++){par[i]=i;sg[i]=0;}
  for(int p=0;p<F&&good;p++){int q=mate[p];if(q<p)continue;int f=p&3,t=p>>2,u=q>>2;for(int i=0;i<6&&good;i++){int a=EV[i][0],b=EV[i][1];if(a==f||b==f)continue;int A=g[p][a],B=g[p][b];good=join(6*t+i,6*u+EI[A][B],A>B);}}
  if(!good)continue; int root[384],rs[384];for(int i=0;i<6*n;i++)root[i]=find(i,&rs[i]);
  for(int i=0;i<4*n+n;i++){par[256+i-0]=256+i;sg[256+i]=0;}
  for(int p=0;p<F;p++){int q=mate[p],f=p&3,t=p>>2,u=q>>2;for(int a=0;a<4;a++)if(a!=f)join(256+4*t+a,256+4*u+g[p][a],0);join(256+4*n+t,256+4*n+u,0);}
  int s,r0=find(256+4*n,&s);for(int t=1;t<n;t++)if(find(256+4*n+t,&s)!=r0)good=0; if(!good)continue;
  int chi2[256];memset(chi2,0,sizeof chi2);char isv[256];memset(isv,0,sizeof isv);for(int i=0;i<4*n;i++){int r=find(256+i,&s)-256;isv[r]=1;chi2[r]-=1;}
  for(int i=0;i<6*n;i++)if(root[i]==i){int t=i/6;for(int k=0;k<2;k++)chi2[find(256+4*t+EV[i%6][k],&s)-256]+=2;}
  int nt=0;for(int i=0;i<4*n;i++)if(isv[i]){if(chi2[i]==0)nt++;else if(chi2[i]!=2&&chi2[i]!=4)good=0;}
  if(!good||nt!=1)continue; kept++;printf("%d",n);for(int p=0;p<F;p++)printf(" %d:%d%d%d%d",mate[p],g[p][0],g[p][1],g[p][2],g[p][3]);for(int i=0;i<4*n;i++)printf(" %d",chi2[find(256+i,&s)-256]/2);printf("\n");}
 fprintf(stderr,"n %d: tried %ld, kept %ld\n",n,tried,kept);return 0;}
