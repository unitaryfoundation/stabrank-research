"""Rigorous re-check: work in Q(sqrt2, i) explicitly, no exp() forms."""
import sympy as sp
from itertools import product
E4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; P4=list(product([0,1],repeat=4))
S=[8,253,5436,5484,9816,9981]
r2=sp.sqrt(2)
w8=(1+sp.I)/r2                       # omega_8 in radical form
def sym(t,z):
    d=t&15;l=(t>>4)&15;c=(t>>8)&63
    de=sum(((d>>v)&1)*z[v] for v in range(4))%4
    ex=(sum(((l>>v)&1)*z[v] for v in range(4))+
        sum(((c>>k)&1)*z[a]*z[b] for k,(a,b) in enumerate(E4)))%2
    return (sp.I**de)*((-1)**ex)
c=[sp.Rational(1,4)+r2/4+sp.I*(sp.Rational(1,4)+r2/4),
   -r2/4+sp.Rational(1,4)+sp.I*(-sp.Rational(1,4)+r2/4),
   -r2*sp.I/4, -r2*sp.I/4,
   sp.Rational(1,4)-sp.I/4, sp.Rational(1,4)+sp.I/4]
bad=[]
for z in P4:
    lhs=sp.expand(sum(c[j]*sym(S[j],z) for j in range(6)))
    rhs=sp.expand(w8**sum(z))
    d=sp.radsimp(sp.expand(lhs-rhs))
    d=sp.simplify(sp.nsimplify(d))
    if d!=0: bad.append((z,sp.N(d,30)))
print("exact identity holds at all 16 points:", len(bad)==0)
for z,d in bad: print("   mismatch at",z,"->",d)
print("all coefficients nonzero:", all(x!=0 for x in c))
print("50-digit numeric max deviation:",
      max(abs(complex(sp.N(sp.expand(sum(c[j]*sym(S[j],z) for j in range(6))-w8**sum(z)),50)))
          for z in P4))
