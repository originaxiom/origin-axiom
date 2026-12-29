/* Pieces of space by chance, second way. pieces.c hardly ever makes special points. Here each tetrahedron has corners 0 to 3, and faces are glued like to like, so that no edge is ever turned round (graphs with four colours; known: Pezzana, Ferri, Gagliardi).
   A walk by exchanging two gluings of one colour, drawn to one torus (the wall), at least four projective planes (special points) and spheres (nothing). gems n seconds seed [points] ; the same lines as pieces.c; points: at least so many, or with a minus just so many */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
static unsigned long long z; static unsigned rnd(unsigned k){z^=z<<13;z^=z>>7;z^=z<<17;return (unsigned)((z>>11)%k);}
static int n,m[4][64],chi[4][64]; static int tori,planes,odd,want=4;
static double energy(void){double e=0;tori=planes=odd=0;static int st[64],col[64],seen[64];
 for(int c=0;c<4;c++){for(int i=0;i<n;i++)col[i]=-1;for(int s=0;s<n;s++)if(col[s]<0){int k=0,bip=1,V=0;st[k++]=s;col[s]=0;for(int h=0;h<k;h++)for(int d=0;d<4;d++)if(d!=c){int y=m[d][st[h]];if(col[y]<0){col[y]=1-col[st[h]];st[k++]=y;}else if(col[y]==col[st[h]])bip=0;}
   for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)if(a!=c&&b!=c){for(int h=0;h<k;h++)seen[st[h]]=0;for(int h=0;h<k;h++)if(!seen[st[h]]){V++;int x=st[h];do{seen[x]=1;x=m[a][x];seen[x]=1;x=m[b][x];}while(x!=st[h]);}}
   int X=V-k/2;for(int h=0;h<k;h++)chi[c][st[h]]=X; if(X==0&&bip)tori++;else if(X==0){e+=2;odd++;}else if(X==1)planes++;else if(X<0){e+=1-X;odd++;}}}
 e+=2*abs(tori-1);if(want<0)e+=abs(planes+want);else if(planes<want)e+=want-planes;return e;}
int main(int c,char**v){n=atoi(v[1]);if(c>4)want=atoi(v[4]);double T=atof(v[2]);z=88172645463325252ull^(strtoull(v[3],0,10)*2654435761ull+977ull*n);for(int i=0;i<30;i++)rnd(2);
 for(int d=0;d<4;d++){int o[64];for(int i=0;i<n;i++)o[i]=i;for(int i=n-1;i>0;i--){int j=rnd(i+1),x=o[i];o[i]=o[j];o[j]=x;}for(int i=0;i<n;i+=2){m[d][o[i]]=o[i+1];m[d][o[i+1]]=o[i];}}
 clock_t t0=clock();long k=0,kept=0,last=-100;double e=energy();
 for(;;k++){if(!(k&4095)&&(double)(clock()-t0)/CLOCKS_PER_SEC>T)break;double temp=.35+.45*(1+sin(k*2e-5));int d=rnd(4),a=rnd(n),b=rnd(n),x=m[d][a],y=m[d][b];if(a==b||x==b)continue;m[d][a]=b;m[d][b]=a;m[d][x]=y;m[d][y]=x;double f=energy();
  if(f<=e||rnd(1000000)<1e6*exp((e-f)/temp))e=f;else{m[d][a]=x;m[d][x]=a;m[d][b]=y;m[d][y]=b;continue;}
  if(e==0&&k-last>40){int st[64],in[64]={0},q=0;st[q++]=0;in[0]=1;for(int h=0;h<q;h++)for(int g=0;g<4;g++)if(!in[m[g][st[h]]]){in[m[g][st[h]]]=1;st[q++]=m[g][st[h]];}if(q<n)continue;last=k;kept++;energy();printf("%d",n);for(int t=0;t<n;t++)for(int g=0;g<4;g++)printf(" %d:0123",4*m[g][t]+g);for(int t=0;t<n;t++)for(int g=0;g<4;g++)printf(" %d",chi[g][t]);printf("\n");}}
 fprintf(stderr,"gems n %d: steps %ld, kept %ld\n",n,k,kept);return 0;}
