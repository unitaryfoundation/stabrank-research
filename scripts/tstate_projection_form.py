import numpy as np, itertools
w=np.exp(1j*np.pi/4)
def T(n): return np.array([w**bin(x).count('1') for x in range(2**n)])
def weyl(a,b,n):
    # W_{(a,b)} psi (x) = i^{a.b} (-1)^{b.(x+a)} psi(x+a)
    M=np.zeros((2**n,2**n),complex)
    ab=bin(a&b).count('1')
    for x in range(2**n):
        M[x, x^a] = (1j)**ab * (-1)**(bin(b&(x^a^a^a)).count('1')) if False else 0
    for x in range(2**n):
        y=x^a
        M[x,y]=(1j)**ab*(-1)**(bin(b&(x)).count('1'))*0
    return M
def apply_weyl(psi,a,b,n):
    out=np.zeros(2**n,complex); ab=bin(a&b).count('1')
    for x in range(2**n):
        out[x]=(1j)**ab*(-1)**(bin(b&(x^a)).count('1'))*psi[x^a]
    return out
def prod_state(n,a,b,eps):
    # claim: Pi = 1/2 (T^n + mu * prod_p [(-1)^{b_p} w i^{-a_p}]^{x_p})
    absum=bin(a&b).count('1')
    mu=eps*(1j)**absum*(-1)**absum*w**bin(a).count('1')
    v=np.ones(2**n,complex)
    for x in range(2**n):
        val=1
        for p in range(n):
            if (x>>p)&1:
                val*= (-1)**((b>>p)&1) * w * (1j)**(-((a>>p)&1))
        v[x]=val
    return 0.5*(T(n)+mu*v)
n=4
ok=True
for a in range(1,2**n):
    for b in range(2**n):
        for eps in (1,-1):
            psi=T(n); lhs=0.5*(psi+eps*apply_weyl(psi,a,b,n))
            rhs=prod_state(n,a,b,eps)
            if np.abs(lhs-rhs).max()>1e-9: ok=False; print("FAIL",a,b,eps,np.abs(lhs-rhs).max())
print("product-form identity holds for all (a,b,eps), n=4:",ok)
