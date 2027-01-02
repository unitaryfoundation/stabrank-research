"""Check the rank transfer and the five-input incidence calculation.

The proof for arbitrary complex isomorphisms is in TRANSFER.md.
"""
from random import Random

from verify_fibers import rank, check, compress, mixed


def up(a,d):
    return (a+d-1)//d


def accounting():
    cases = exceptional = 0
    # q and w are the two complementary ranks at a pair S.
    # z and u are the ranks at a triple T containing S and its complement.
    # v is the rank at the complement of the single new site.
    for q in range(3,9):
        for w in range(5,17):
            if q<8 and w<16 and min(q-6,w-12)<0:
                continue
            balance = q+w-16
            surplus = max(balance,0)
            if balance<0:
                check(q==8 and w<8, "deficit type")
            for z in range(5,17):
                for u in range(3,9):
                    if u<8 and z<16 and min(u-6,z-12)<0:
                        continue
                    debt = max(0,16-u-z)
                    for a in range(1,min(q,z)+1):
                        if 3*a<q+z:
                            continue
                        for v in range(9,32):
                            if v<16-4*(z-a)+up(q-a,4):
                                continue
                            if (q,z,a)==(8,7,5):
                                valid=False
                                for ell in range(1,17):
                                    if 2*ell+up(16-ell,2)>v:
                                        continue
                                    if ell==1 and w<15:
                                        continue
                                    valid=True
                                if not valid:
                                    continue
                                exceptional+=1
                            check(2*debt<=2*surplus+v-9, "incidence")
                            cases+=1
    check(2+16+5*(4+9)+10*16==3**5, "baseline")
    print(cases,"integer tuples,",exceptional,"with the tight pencil")


def contract(n,b,entries,S,i,weight):
    # The two rows of the i-th input have weights 1, weight.
    d=1<<n
    c=d//b
    l=1<<S.bit_count()
    M=[[0]*(d//(2*l)*c) for _ in range(l*b)]
    R=(d-1)^S^i
    for z,j,k,w in entries:
        a=l*j+compress(z,S)
        h=d//(2*l)*k+compress(z,R)
        M[a][h]+=w*(weight if i&z else 1)
    return rank(M)


def generic(n,b,e,S,i,q,z):
    # Attaining min(q,z) proves maximality. Otherwise use one more
    # evaluation point than the highest possible degree of a minor.
    best=0
    cap=min(q,z)
    for a in range(1,cap+2):
        best=max(best,contract(n,b,e,S,i,a))
        if best==cap:
            break
    return best


def example(n,b,e):
    d=1<<n
    r=mixed(n,b,e)
    if n<5 or b==2:
        check(sum(r)>=3**n, "mixed sum")
    sites=[1<<i for i in range(n)]
    a={}
    for S in range(d):
        for i in sites:
            if S&i:
                continue
            q,z=r[S],r[S+i]
            g=generic(n,b,e,S,i,q,z)
            check(3*g>=q+z, "pencil")
            a[S,i]=g
    count=0
    for (S,i),g in a.items():
        q,z=r[S],r[S+i]
        J=(d-1)^S^i
        while J:
            t=1<<J.bit_count()
            R=S+J
            check(r[R+i]-a[R,i]<=(z-g)*t,"kernel upper")
            check((r[R]-a[R,i])*t>=q-g,"image upper")
            count+=1
            J=(J-1)&((d-1)^S^i)
        if n==5 and b==2 and (q,z,g)==(8,7,5) and S.bit_count()==2:
            check(r[d-1-i]>10 or r[d-1-S]>=15,"tight alternative")
    return count,r,a


def sampled():
    random=Random(48162)
    total=0
    # Include both ordinary placements and invertible sparse integer maps.
    ns=0
    for n,b in [(3,2),(4,4),(5,2),(5,4)]:
        d=1<<n
        for j in range(24):
            p=list(range(d))
            if j>0:
                random.shuffle(p)
            M=[{p[i]:1} for i in range(d)]
            if j%2:
                for _ in range(2*d):
                    s,t=random.sample(range(d),2)
                    for u,w in M[t].items():
                        M[s][u]=M[s].get(u,0)+w
            e=[(z,j%b,j//b,value) for j,line in enumerate(M)
               for z,value in line.items()]
            count,r,a=example(n,b,e)
            total+=count
            ns+=1
    print(ns,"maps,",total,"extensions")
    # Build a tight (q,z,a)=(8,7,5) example directly. Two free copies
    # and three independent pairs of evaluation images fill eight slots.
    f=[[0]*7 for _ in range(8)]
    g=[[0]*7 for _ in range(8)]
    for j in range(2):
        f[j][2*j]=g[j][2*j+1]=1
    for j in range(3):
        f[2+2*j][4+j]=g[3+2*j][4+j]=1
    check(rank(f+g)==7 and rank([x+y for x,y in zip(f,g)])==8,"support")
    for v in range(-5,6):
        check(rank([[x+v*y for x,y in zip(F,G)] for F,G in zip(f,g)])==5,
              "attaining pencil")


if __name__=="__main__":
    accounting()
    sampled()
    print("PASS")
