"""Check the mixed flattening argument over F_2 and the path or cycle cell count.

Use from the repository root via scripts/run_capped.py. No dependencies.
"""
from itertools import combinations, product



def test(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def spaces(n):
    # All binary row spaces once, by reduced echelon matrices.
    for d in range(n+1):
        for P in combinations(range(n),d):
            cells = [(r, i) for r, j in enumerate(P) for i in range(j+1,n) if i not in P]
            for v in range(1 << len(cells)):
                rows = [1 << j for j in P]
                for i, (r, p) in enumerate(cells):
                    rows[r] |= ((v >> i)&1) << p
                yield rows


def switch(a):
    return ((a & 85) << 1) | ((a & 170) >> 1)


def check_pivots(n):
    N = 1 << n
    weights = [s.bit_count() for s in range(N)]
    labels = [sum(int(a>>(2*i)&3 != 0) << i for i in range(n)) for a in range(N*N)]
    table = [dict() for _ in range(2*n+1)]
    for choice in product(range(4), repeat=n):
        # The two bits of a digit indicate the X and Z pivots.
        p = sum(x << (2*i) for i,x in enumerate(choice))
        i = sum(int(x==3)<<j for j,x in enumerate(choice))
        z = labels[p]^i
        table[p.bit_count()].setdefault(weights[i],[]).append((p,i,z))
    count = comparisons = 0
    for rows in spaces(2*n):
        d = len(rows)
        pairs = [sum(((switch(x)&y).bit_count()&1)<<j for j,y in enumerate(rows))
                 for x in rows]
        h = rank(pairs)
        test(h%2==0,"symplectic rank")
        k = h//2
        for piv,i,z in table[d][k]:
            if rank(x & piv for x in rows) == d:
                break
        else:
            raise ArithmeticError(("no projection",rows))
        test(z & i==0 and weights[z]==d-h and weights[i]==k,"projection shape")
        j = (N-1)^i^z
        # Find all support counts independently by enumerating vectors.
        span = [0]
        for row in rows:
            span += [w^row for w in span]
        f = [0]*N
        for x in span:
            f[labels[x]] += 1
        for l in range(n):
            for s in range(N):
                if s>>l&1:
                    f[s] += f[s^(1<<l)]
        for s in range(N):
            # Set h_BC = g = 0. They multiply the two ranks equally.
            e = k+weights[s]-f[s].bit_length()+1
            test(e>=weights[i&~s]+weights[j&s],"support rank")
            comparisons += 1
        count += 1
    test(count==[1,5,67,2825,417199][n],"number of spaces")
    print(n, "qubits,",count,"spaces,",comparisons,"cuts")


def labels_and_cells(n):
    # Every pair of full rectangles in a product of 4-cycles.
    # Translation fixes the first centre. A common cell means there
    # are entries with the same row on s and same column elsewhere.
    Z = tuple(product(range(4),repeat=n))
    at = tuple(product(range(2), repeat=n))
    def rectangle(x,mask):
        return {a:(tuple((q-w*d)%4 for q,w,d in zip(x,a,mask)),
                   tuple((q+w*(1-d))%4 for q,w,d in zip(x,a,mask))) for a in at}
    def label(b,c):
        a=tuple((j-i)%4 for i,j in zip(b,c))
        test(max(a)<=1,"outside the support")
        return a
    def part(a,b,s):
        return tuple(i if v else j for i,j,v in zip(a,b,s))
    def cells(E,s):
        out={}
        for a,(b,c) in E.items():
            out.setdefault(part(b,c,s),[]).append(a)
        return out
    count=overlap=0
    X=(0,)*n
    tab={(x,I,s):cells(rectangle(x,I),s) for x in Z for I in at for s in at}
    for x,I,J,s in product(Z,at,at,at):
        A=tab[X,I,s]
        B=tab[x,J,s]
        test(len(A)==2**sum(i==j for i,j in zip(I,s)),"cell count")
        count += 1
        for cell in A.keys() & B.keys():
            E,D=rectangle(X,I),rectangle(x,J)
            # Search for two edges whose crossed labels respect each
            # atom of the orientation partition.
            for a,d in product(A[cell],B[cell]):
                b,c=E[a]
                bp,cp=D[d]
                f=label(b,cp)
                g=label(bp,c)
                good=True
                for h,k in product(range(2),repeat=2):
                    bits=[l for l in range(n) if (I[l],J[l])==(h,k)]
                    u=lambda w:tuple(w[l] for l in bits)
                    if sorted([u(a),u(d)])!=sorted([u(f),u(g)]):
                        good=False
                        break
                if good:
                    break
            test(good,"crossing witnesses")
            overlap+=1
    test(count == 32**n and overlap == 18**n, "cycle counts")
    print(n,"bits,",count,"full rectangle pairs and cuts,",overlap,"common cells")


if __name__=="__main__":
    for n in range(1,5):
        check_pivots(n)
    for n in range(1,4):
        labels_and_cells(n)
    print("PASS")
