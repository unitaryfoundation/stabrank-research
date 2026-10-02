import numpy as np, itertools
w=np.exp(2j*np.pi/3); xi=np.exp(2j*np.pi/9)
def Phi(n):
    return np.array([w**(((sum(x)-sum(x)%3)//3)%3) for x in itertools.product(range(3),repeat=n)])/3**(n/2)
def T(n):
    return np.array([xi**sum(x) for x in itertools.product(range(3),repeat=n)])/3**(n/2)
def K(m):  # sum-zero slice of T^m, as state on m qutrits
    return np.array([xi**sum(x) if sum(x)%3==0 else 0 for x in itertools.product(range(3),repeat=m)])
if __name__=="__main__":
    # check recursion: T^{n+b} ∝ <beta|_{x_n,y_1} T^n ⊗ K_{b+2}
    n,b=2,2
    A=np.kron(T(n),K(b+2)).reshape([3]*(n+b+2))
    beta=np.zeros((3,3),complex)
    for y in range(3): beta[(-y)%3,y]=xi**(-(((-y)%3)+y))
    R=np.tensordot(A,beta,axes=([n-1,n],[0,1])).reshape(-1)
    t=T(n+b); print('recursion overlap',abs(np.vdot(R,t))/np.linalg.norm(R))
    print('beta phases (cube roots?)',np.round(np.angle(beta[beta!=0])/(2*np.pi/3),6))
    # carry polynomial check: c = e_3-like?
    for nn in (2,3):
        print(nn,[((sum(x)-sum(x)%3)//3)%3 for x in itertools.product(range(3),repeat=nn)])
