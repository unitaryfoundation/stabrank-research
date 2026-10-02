import itertools, cmath, math
from fractions import Fraction
def e(t): return cmath.exp(2j*math.pi*t)
# (1) Lucas: |x| mod 8 == e1 + 2 e2 + 4 e4 (each mod 2)
def esym(x,k): return sum(1 for c in itertools.combinations(range(len(x)),k) if all(x[i] for i in c))
n=7
ok1=all(sum(x)%8 == (esym(x,1)%2 + 2*(esym(x,2)%2) + 4*(esym(x,4)%2)) for x in itertools.product([0,1],repeat=n))
ok1b=all(esym(x,3)%2 == (esym(x,1)*esym(x,2))%2 for x in itertools.product([0,1],repeat=n))
print("Lucas |x| mod 8 = e1+2e2+4e4:",ok1," e3 = e1*e2 mod 2:",ok1b)
# (2) third derivative of P=|x|/8 equals |h1∘h2∘h3|/2 mod 1
n=4
def P(x): return Fraction(sum(x),8)
def add(x,y): return tuple((a+b)%2 for a,b in zip(x,y))
ok2=True
for x in itertools.product([0,1],repeat=n):
  for h1 in itertools.product([0,1],repeat=n):
    for h2 in itertools.product([0,1],repeat=n):
      for h3 in itertools.product([0,1],repeat=n):
        d=Fraction(0)
        for a in (0,1):
          for b in (0,1):
            for c in (0,1):
              y=x
              if a: y=add(y,h1)
              if b: y=add(y,h2)
              if c: y=add(y,h3)
              d+= (-1)**(3-a-b-c)*P(y)
        target=Fraction(sum(h1[i]*h2[i]*h3[i] for i in range(n)),2)
        if (d-target)%1!=0: ok2=False
print("d^3(|x|/8) == |h1.h2.h3|/2 mod 1:",ok2)
# (3) bias of diagonal trilinear form on F_2^n: E(-1)^{sum h1 h2 h3} = (3/4)^n
n=5
b=sum((-1)**(sum(h1[i]*h2[i]*h3[i] for i in range(n))) for h1 in itertools.product([0,1],repeat=n) for h2 in itertools.product([0,1],repeat=n) for h3 in itertools.product([0,1],repeat=n))/8**n
print("bias diag n=5:",b,(3/4)**5, " arank per coordinate log2(4/3)=",math.log2(4/3))
# (4) U^3 norm^8 of g=e(x/8) on F_2 (single qubit)
g=lambda x: e(Fraction(x,8))
s=0
for x in (0,1):
  for h in itertools.product([0,1],repeat=3):
    prod=1
    for w in itertools.product([0,1],repeat=3):
      y=(x+sum(wi*hi for wi,hi in zip(w,h)))%2
      v=g(y)
      prod*= v.conjugate() if sum(w)%2 else v
    s+=prod
print("||e(x/8)||_{U^3}^8 (n=1):",(s/16).real, " expected 3/4")
# (5) U^2 norm^4 of e(x/8) single qubit (to compare with stabilizer/quadratic phases)
s=0
for x in (0,1):
  for h in itertools.product([0,1],repeat=2):
    prod=1
    for w in itertools.product([0,1],repeat=2):
      y=(x+sum(wi*hi for wi,hi in zip(w,h)))%2
      v=g(y); prod*= v.conjugate() if sum(w)%2 else v
    s+=prod
print("||e(x/8)||_{U^2}^4 (n=1):",(s/8).real)
# (6) sym trilinear form T=sum_{i,j,k distinct} x_i y_j z_k mod 2: check identity with (Sx)(Sy)(Sz) - sum_i x_i y_i Sz - ... (mod 2)
n=5
ok6=True
for x in itertools.product([0,1],repeat=n):
  for y in itertools.product([0,1],repeat=n):
    for z in itertools.product([0,1],repeat=n):
      T=sum(x[i]*y[j]*z[k] for i in range(n) for j in range(n) for k in range(n) if len({i,j,k})==3)%2
      Sx,Sy,Sz=sum(x),sum(y),sum(z)
      R=(Sx*Sy*Sz - sum(x[i]*y[i] for i in range(n))*Sz - sum(x[i]*z[i] for i in range(n))*Sy - sum(y[i]*z[i] for i in range(n))*Sx)%2
      if T!=R: ok6=False
print("sym trilinear form of e3 has partition-rank<=4 identity mod 2:",ok6)
# (7) bias of d^3 e_3 over F_2^n for n=6 : E (-1)^{T}
n=6
cnt=0
for x in itertools.product([0,1],repeat=n):
  for y in itertools.product([0,1],repeat=n):
    for z in itertools.product([0,1],repeat=n):
      Sx,Sy,Sz=sum(x),sum(y),sum(z)
      R=(Sx*Sy*Sz - sum(x[i]*y[i] for i in range(n))*Sz - sum(x[i]*z[i] for i in range(n))*Sy - sum(y[i]*z[i] for i in range(n))*Sx)%2
      cnt+=(-1)**R
print("bias of d^3 e_3, n=6:",cnt/8**n)
# (8) rank_3(|x|/8) <= ceil(n/3): (x_a+x_b+x_c)/4 mod 1 determines the integer sum in {0,1,2,3}
print("triple sums /4 mod1 distinct:", len({Fraction(s,4)%1 for s in range(4)})==4)
