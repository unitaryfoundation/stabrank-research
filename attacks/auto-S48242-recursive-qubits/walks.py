"""A first-moment bound for random lifts of the port graph.
The largest integer in the final comparison occupies under one MiB.
"""
from cycles import RAW, TURN, counts, certify, require
from itertools import product

# Port order A_left, B_left, A_right, B_right per pair.
# Consecutive entries are paired. Subdivide the first seven edges.
MATCH=(
    29, 71, 25, 67, 65, 69, 53, 55, 45, 47, 27, 35, 19, 31,
    13, 4, 74, 0, 63, 72, 2, 61, 38, 36, 14, 22, 48, 57, 52, 51,
    66, 43, 7, 34, 41, 64, 18, 73, 42, 6, 58, 21, 11, 24, 70, 5,
    30, 3, 60, 20, 1, 28, 40, 15, 8, 56, 37, 62, 39, 12, 26, 59,
    49, 46, 44, 17, 68, 75, 16, 50, 33, 54, 32, 9, 10, 23,
)
T=(( 0,30, 9,18),
   (48, 0,18,36),
   ( 9,18, 0,30),
   (18,36,48, 0))

def check_walks():
    certify()
    # A local transition goes from incoming i to outgoing j.
    # The unused port 0 carries a shift of 1, with left digit - right digit = 1.
    def visit(i):
        return TURN[2,1] if i%2==0 else TURN[1,2]
    ordinary=counts(RAW,RAW)
    require(ordinary==189,"unmarked")
    for i,j in product(range(4),repeat=2):
        if i==j:
            val=0
        elif i//2==j//2:
            val=counts(visit(i),RAW) if i<2 else counts(RAW,visit(i))
        else:
            val=len(TURN[0,1+i%2])*len(TURN[1+j%2,0])
        require(val==T[i][j],("one visit",i,j,val))
    margins=[]
    for i,k in product((0,1),(2,3)):
        j,l=i^1,k^1
        actual=ordinary*counts(visit(i),visit(k))
        bound=T[i][j]*T[k][l]+T[i][l]*T[k][j]
        require(actual<=bound,("two visits",i,k))
        margins.append(bound-actual)
    print("Two-visit margins",margins)
    require(sorted(MATCH)==list(range(76)),"template")
    # K = T/63 followed by the matching, with an additional factor
    # 3/8 on each subdivided edge. Enclose K^4096 1 from above by
    # rounding upward at every step, in units of one millionth.
    mate={x:MATCH[h^1] for h,x in enumerate(MATCH)}
    w=[10**6]*76
    for _ in range(4096):
        y=[(3 if j in MATCH[:14] else 8)*w[mate[j]] for j in range(76)]
        nxt=[]
        for base in range(0,76,4):
            for row in T:
                size=sum(t*y[base+j] for j,t in enumerate(row))
                nxt.append((size+503)//504)
        w=nxt
    print("Maximum after 4096 steps",max(w))
    require(max(w)==711087<10**6,"walk bound")
    require(ordinary==21*9 and 12*19+8*7==284,"unmarked term")
    # (19 log_2(21) + 21) / 284 < 367796 / 10^6.
    require(367796*284*62500==6528379*10**6,"threshold")
    require((21**19*2**21)**62500 < 2**6528379,"face exponent")
    print("Face bound PASS")

if __name__=="__main__":
    check_walks()
