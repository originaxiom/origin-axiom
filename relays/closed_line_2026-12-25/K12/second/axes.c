/* All group elements g with translation length <= L whose axis meets the Dirichlet domain D.
   Each element is met once: the tree rule is parent(g) = g s, s the pairing that brings the
   image of the centre nearest to the centre (g and its inverse are equally far, such exact ties
   are broken by the index of the pairing).
   For each: complex length (l, theta), sign bits, length of (axis meet D).
   Fact used: sum over conjugacy classes of l0(c) F(c) = sum over elements of F(g) len(axis(g) meet D). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
#define MF 100
int nf; C F[MF][4]; int bits[MF],inv[MF]; double P[MF][4],W[MF][4],LI[MF][4][4];
double L,chmax; FILE*out; long nodes=0,hits=0; long hist[64]; 
typedef struct{C m[4]; double v[4]; int b;} Node;
static void record(const Node*g){
  C a=g->m[0],b=g->m[1],c=g->m[2],d=g->m[3];
  C t=a+d, r=csqrt(t*t-4.0), l1=(t+r)/2, l2=(t-r)/2;
  if(cabs(l1)<cabs(l2)){C x=l1;l1=l2;l2=x;}
  double len=2*log(cabs(l1)); if(len>L) return;
  double E[2][3]; C ev[2]={l1,l2};
  for(int k=0;k<2;k++){
    C x,y; 
    C x1=b,y1=ev[k]-a, x2=ev[k]-d,y2=c;
    if(cabs(x1)+cabs(y1)>cabs(x2)+cabs(y2)){x=x1;y=y1;} else {x=x2;y=y2;}
    double n=creal(x*conj(x)+y*conj(y)); C z=x*conj(y);
    E[k][0]=2*creal(z)/n; E[k][1]=-2*cimag(z)/n; E[k][2]=creal(x*conj(x)-y*conj(y))/n;
  }
  double s1=0,s2=1;
  for(int k=0;k<nf;k++){
    double p=P[k][3],q=P[k][3];
    for(int i=0;i<3;i++){p+=P[k][i]*E[0][i];q+=P[k][i]*E[1][i];}
    /* need p+s(q-p)<=0 */
    if(p>0&&q>0) return;
    if(p>0){double s=p/(p-q); if(s>s1)s1=s;}
    else if(q>0){double s=p/(p-q); if(s<s2)s2=s;}
    if(s1>=s2) return;
  }
  double rec[4]; rec[0]=len; rec[1]=2*carg(l1); rec[2]=0.5*log(s2*(1-s1)/(s1*(1-s2))); rec[3]=g->b;
  fwrite(rec,8,4,out); hits++;
}
int main(int ac,char**av){
  /* args: input text file, L, outer radius, output */
  FILE*f=fopen(av[1],"r"); L=atof(av[2]); double R=atof(av[3]); out=fopen(av[4],"wb");
  if(fscanf(f,"%d",&nf)!=1) return 1;
  for(int k=0;k<nf;k++){ double x[8];
    for(int i=0;i<8;i++) if(fscanf(f,"%lf",x+i)!=1) return 1;
    for(int i=0;i<4;i++) F[k][i]=x[2*i]+I*x[2*i+1];
    if(fscanf(f,"%d %d",bits+k,inv+k)!=2) return 1;
    for(int i=0;i<4;i++) if(fscanf(f,"%lf",&P[k][i])!=1) return 1;
    for(int i=0;i<4;i++) if(fscanf(f,"%lf",&W[k][i])!=1) return 1;
    for(int i=0;i<4;i++) for(int j=0;j<4;j++) if(fscanf(f,"%lf",&LI[k][i][j])!=1) return 1;
  }
  double c2=cosh(R)*cosh(R); chmax=c2*cosh(L)+(c2-1);
  long cap=1<<20,top=0; Node*st=malloc(cap*sizeof(Node));
  Node o={{1,0,0,1},{1,0,0,0},0}; st[top++]=o;
  while(top){
    Node g=st[--top]; nodes++;
    { double d=acosh(g.v[0]<1?1:g.v[0]); int h=(int)(d*4); if(h<64) hist[h]++; }
    if(nodes>1) record(&g);
    if(top+nf>=cap){cap*=2; st=realloc(st,cap*sizeof(Node));}
    for(int s=0;s<nf;s++){
      double u[4]; u[0]=0; for(int j=0;j<4;j++) u[0]+=LI[s][0][j]*g.v[j];
      if(u[0]>chmax||u[0]<=g.v[0]) continue;
      for(int i=1;i<4;i++){u[i]=0; for(int j=0;j<4;j++) u[i]+=LI[s][i][j]*g.v[j];}
      int ok=1, is=inv[s];
      double ref=u[0]*W[is][0]-u[1]*W[is][1]-u[2]*W[is][2]-u[3]*W[is][3];
      for(int k=0;k<nf&&ok;k++) if(k!=is){ double q=u[0]*W[k][0]-u[1]*W[k][1]-u[2]*W[k][2]-u[3]*W[k][3]; if(q<ref*(1-1e-10)||(q<ref*(1+1e-10)&&k<is)) ok=0; }
      if(!ok) continue;
      Node*h=&st[top++]; C*m=g.m,*n=F[s];
      h->m[0]=m[0]*n[0]+m[1]*n[2]; h->m[1]=m[0]*n[1]+m[1]*n[3];
      h->m[2]=m[2]*n[0]+m[3]*n[2]; h->m[3]=m[2]*n[1]+m[3]*n[3];
      for(int i=0;i<4;i++) h->v[i]=u[i];
      h->b=g.b^bits[s];
    }
  }
  fclose(out);
  printf("nodes %ld hits %ld\n",nodes,hits);
  long cum=0; for(int h=0;h<64;h++){cum+=hist[h]; if(hist[h]) printf("%.2f %ld\n",(h+1)*0.25,cum);}
  return 0;
}
