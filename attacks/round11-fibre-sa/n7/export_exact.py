"""Export one decomposition in exact form: each term as (support, Z_4 phase exponents), exact coefficients in Q(w).
usage: export_exact.py hits.npy index out.json"""
import sys, json, numpy as np, sympy as sp
from verify_exact import phases, count_stabilizers, exact_solve
H=np.load(sys.argv[1]); i=int(sys.argv[2]); terms=H[i]; r,D=terms.shape; n=int(np.log2(D))
ph=[phases(t) for t in terms]
assert all(count_stabilizers(a,n)==D for a in ph)
sol,M,rhs=exact_solve(ph,n); s=list(sol)[0]; assert not s.free_symbols and M*sp.Matrix(list(s))==rhs
out=dict(target=f"T^{n} (unnormalised: amplitude w^|x|, w=exp(i pi/4))",rank=r,
         convention="term amplitude at basis index x (qubit 0 = most significant bit) is i^e, e listed in 'phase_exponents' aligned with 'support'; coefficient c = sum_b coeff_w_basis[b] * w^b",
         terms=[dict(support=[int(x) for x in np.nonzero(a>=0)[0]],phase_exponents=[int(e) for e in a[a>=0]],
                     coeff_w_basis=[str(s[4*j+b]) for b in range(4)]) for j,a in enumerate(ph)])
json.dump(out,open(sys.argv[3],'w'))
print("wrote",sys.argv[3],"supports:",[len(t['support']) for t in out['terms']])
