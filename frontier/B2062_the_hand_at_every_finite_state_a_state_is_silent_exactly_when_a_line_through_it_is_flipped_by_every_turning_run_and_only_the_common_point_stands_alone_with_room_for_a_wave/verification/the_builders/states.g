# for every group of order N: the states (generating pairs up to automorphisms, with a faithful irreducible character), their orbits under
# a->ab ; b->ba ; a<->b (each keeps l = aba^-1b^-1 or inverts it), and for each orbit the automorphisms the closed runs induce, with their orientation
SetInfoLevel(InfoWarning,0);
DoGroup:=function(N,id)
 local G,el,n,A,Al,irr,cc,pairs,idx,reps,key,a,b,i,j,al,al2,T,fa,mov,seen,orb,q,s,st,c,m,qq,r,be,gens,sg,l,w,H,odd,cls,rho,out,pos,cp,chiof,first,x,W,D,states,k,nst,ker;
 G:=SmallGroup(N,id); if IsAbelian(G) or Length(MinimalGeneratingSet(G))>2 then return; fi;
 G:=Image(IsomorphismPermGroup(G)); el:=AsSSortedList(G); irr:=Irr(G); fa:=Filtered([1..Length(irr)],i->Size(KernelOfCharacter(irr[i]))=1);
 if fa=[] then return; fi; cc:=ConjugacyClasses(G);
 # W not 0 for some state? l is a commutator
 A:=AutomorphismGroup(G); Al:=AsList(A); T:=NewDictionary([1,1],true); reps:=[];
 Al:=List(Al,x->PermList(List(el,g->Position(el,Image(x,g)))));
 pos:=function(g) return PositionSorted(el,g); end;
 for i in [1..N] do for j in [1..N] do if not KnowsDictionary(T,[i,j]) then
   if Size(Subgroup(G,[el[i],el[j]]))=N then Add(reps,[i,j]); for x in Al do AddDictionary(T,[i^x,j^x],[Length(reps),x]); od; fi; fi; od; od;
 cp:=List(el,g->PositionProperty(cc,c->g in c));
 chiof:=function(c,x) return Position(irr,Character(G,List([1..Length(cc)],k->irr[c][cp[pos(Representative(cc[k]))^x]]))); end;
 mov:=[function(q) return [pos(el[q[1]]*el[q[2]]),q[2]]; end, function(q) return [q[1],pos(el[q[2]]*el[q[1]])]; end, function(q) return [q[2],q[1]]; end];
 seen:=NewDictionary([1,1],true);
 for i in [1..Length(reps)] do for c in fa do if not KnowsDictionary(seen,[i,c]) then
   orb:=[[i,c]]; q:=[reps[i]]; al:=[()]; sg:=[1]; AddDictionary(seen,[i,c],1); gens:=[]; k:=1;
   while k<=Length(orb) do for m in [1..3] do
     qq:=mov[m](q[k]); r:=LookupDictionary(T,qq); st:=[r[1],chiof(c,r[2])]; s:=sg[k]; if m=3 then s:=-s; fi;
     x:=LookupDictionary(seen,st);
     if x=fail then Add(orb,st); Add(q,qq); Add(al,r[2]); Add(sg,s); AddDictionary(seen,st,Length(orb));
     else be:=al[x]^-1*r[2]; if s*sg[x]=-1 then be:=be*(N+1,N+2); fi; AddSet(gens,be); fi; od; k:=k+1; od;
   l:=el[q[1][1]]*el[q[1][2]]*el[q[1][1]]^-1*el[q[1][2]]^-1; w:=0;
   m:=Order(l); if m mod 2=0 then w:=Sum([0..m-1],k->irr[c][cp[pos(l^k)]]*(-1)^k)/m; fi;
   Print("O ",N," ",id," ",irr[c][1]," ",w," ",Length(orb)," ",m);
   if w=0 then Print("\n"); else
    H:=Group(gens,()); odd:=Filtered(ConjugacyClasses(H),x->(N+1)^Representative(x)=N+2);
    rho:=IrreducibleRepresentationsDixon(G,irr[c]); W:=function(g) return List(Image(rho,g),r->List(r,z->z)); end;
    Print(" ",Size(H)," ",Length(odd),"\n");
    D:=function(g) Print("M ",ReplacedString(String(W(g))," ",""),"\n"); end;
    if odd<>[] then D(el[q[1][1]]); D(el[q[1][2]]); fi;
    for x in odd do be:=Representative(x); Print("X ",Size(x),"\n"); D(el[q[1][1]^be]); D(el[q[1][2]^be]); od; fi;
 fi; od; od; end;
for id in [1..NumberSmallGroups(N)] do DoGroup(N,id); od; QUIT;
