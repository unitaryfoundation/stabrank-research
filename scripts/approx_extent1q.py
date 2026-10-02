"""xi of a single-qubit state via LP with a polygonal relaxation of |c| (tight as K grows)."""
import numpy as np, itertools
from scipy.optimize import linprog

sq = 1/np.sqrt(2)
STAB = [np.array([1,0]), np.array([0,1]),
        np.array([sq,sq]), np.array([sq,-sq]),
        np.array([sq,1j*sq]), np.array([sq,-1j*sq])]
S = np.array(STAB).T          # 2 x 6

def xi(psi, K=720):
    m = len(STAB)
    th = 2*np.pi*np.arange(K)/K
    # vars: x = (Re c, Im c, t)  length 3m ; min sum t  s.t. cos(th)Re c + sin(th) Im c <= t
    nv = 3*m
    c = np.zeros(nv); c[2*m:] = 1.0
    A, b = [], []
    for k in range(m):
        for a in th:
            row = np.zeros(nv); row[k] = np.cos(a); row[m+k] = np.sin(a); row[2*m+k] = -1
            A.append(row); b.append(0.0)
    Aeq, beq = [], []
    for comp in range(2):
        rr = np.zeros(nv); ri = np.zeros(nv)
        for k in range(m):
            rr[k] = S[comp,k].real;  rr[m+k] = -S[comp,k].imag
            ri[k] = S[comp,k].imag;  ri[m+k] =  S[comp,k].real
        Aeq.append(rr); beq.append(psi[comp].real)
        Aeq.append(ri); beq.append(psi[comp].imag)
    r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=np.array(beq),
                bounds=[(None,None)]*nv, method="highs")
    return r.fun**2

T = np.array([1, np.exp(1j*np.pi/4)])/np.sqrt(2)
print("xi(T)      =", round(xi(T),6), "   sqrt2 =", round(np.sqrt(2),6))
V = np.array([1, (1+1j*np.sqrt(2))/np.sqrt(3)*0+0])  # placeholder
# maximise xi over the Bloch sphere by random search
rng = np.random.default_rng(0); best=(0,None)
for _ in range(400):
    a = rng.normal(size=4); v = (a[0]+1j*a[1], a[2]+1j*a[3]); v = np.array(v); v/=np.linalg.norm(v)
    x = xi(v, K=180)
    if x > best[0]: best = (x, v)
print("max xi over 400 random 1-qubit states =", round(best[0],6))
