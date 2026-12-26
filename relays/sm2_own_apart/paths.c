/* Closed ways as turns l and r across three edges x + y + z = 0 of an ideal triangle (the folded surface; three edges, each folded on itself).
   A way is counted from each start of a run of l; weight 1/(number of such starts, all rounds). Histogram of lengths. mode 0: the folded surface, ways that come back to their edge, by class:
   the torus with one hole = an even number of edges; the sphere with four holes = each edge crossed with the same parity. mode 1: words of l and r with no edges, kept if trivial modulo 2 (three holes). */
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define NB 4000
static double sh[3], T, marg; static int mode, st; static double *H; static long cnt;
static void put(int k, double tr, int m, int n){ (void)n; double l = 2*acosh(tr/2); int b = (int)(l*200); if(b<NB){ H[k*NB+b] += 1.0/m; H[(k+3)*NB+b] += l/m; } /* and the lengths themselves, so that a bin stands at its own mean */ }
static void go(double a,double b,double c,double d,int e,int par,int m,int s2){ /* at the start of a run of l */
  double A=a,B=b,C=c,D=d; int e1=e,p1=par;
  for(int i=1;;i++){ /* cross the edge e1, then turn l */
    double g=exp(sh[e1]/2); double x=A*g,y=B/g,z=C*g,w=D/g; A=x; B=x+y; C=z; D=z+w; p1^=1<<e1; e1=mode?0:(e1+1)%3; 
    double P=A,Q=B,R=C,S=D; int e2=e1,p2=p1; int any=0;
    for(int j=1;;j++){ g=exp(sh[e2]/2); x=P*g;y=Q/g;z=R*g;w=S/g; P=x+y; Q=y; R=z+w; S=w; p2^=1<<e2; e2=mode?0:(e2+2)%3;
      if(P+S>T*marg) break; any=1;
      int s=s2; /* s: element of GL2(F2) as 4 bits */
      if(mode){ int aa=s>>3&1,bb=s>>2&1,cc=s>>1&1,dd=s&1; if(i&1){bb^=aa;dd^=cc;} if(j&1){aa^=bb;cc^=dd;} s=aa<<3|bb<<2|cc<<1|dd; }
      if(P+S<=T){ if(mode){ if(s==9) {put(2,P+S,m,0);cnt++;} } else if(e2==st){ int o=__builtin_popcount(p2); if(!(o&1)) {put(0,P+S,m,0);cnt++;} if(p2==0||p2==7) put(1,P+S,m,0);} }
      go(P,Q,R,S,e2,p2,m+1,s); }
    if(!any && i>1 && A+B+C+D>T*marg) break; }
}
long run(double x,double y,double z,double T_,double marg_,int mode_,double*h){ sh[0]=x;sh[1]=y;sh[2]=z;T=T_;marg=marg_;mode=mode_;H=h;cnt=0; for(st=0;st<(mode?1:3);st++) go(1,0,0,1,st,0,1,9); return cnt; }
