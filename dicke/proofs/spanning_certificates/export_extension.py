"""Audit and publish private note/data for the best reconstructed m=9..14 lists.

Only exactly verified certificate files are considered. The independent
audit is bound to the SHA256 of each certificate; no original author's
missing vector list is presumed to have been recovered.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import sympy as sp
from audit import independent_check
from verify import verify, decode_rational

ROOT = Path(__file__).resolve().parent


def best_certificates():
    best = {}
    for path in ROOT.glob('certificate_m*_r*_real.json'):
        match = re.fullmatch(r'certificate_m(\d+)_r(\d+)_real.json',path.name)
        n,r = map(int,match.groups())
        if 9 <= n <= 14 and (n not in best or r < best[n][0]):
            best[n] = (r,path)
    return [(n,r,p) for n,(r,p) in sorted(best.items())]


def vector_tables(n,obj):
    lines = [r'\subsection{'+str(n)+r' qubits: profile $('+', '.join(map(str,obj['profile']))+r')$}']
    for begin in range(0,len(obj['terms']),24):
        lines += [r'\begin{center}\small',r'\begin{tabular}{@{}rccccc@{}}\toprule',
                  r'$j$ & modes & parity equations & $p$ & $q$ & $e$\\\midrule']
        for j,t in enumerate(obj['terms'][begin:begin+24],begin+1):
            assert t['freeze'] == [-1]*len(obj['profile'])
            assert all(a%2 == 0 for a in t['linear'])
            modes = ''.join('F' if m=='free' else 'T' for m in t['modes'])
            equations = ','.join(str(mask)+':'+str(rhs) for mask,rhs in t['parity_equations']) or '--'
            p = ''.join(str(a//2) for a in t['linear'])
            q = ''.join(map(str,t['quadratic']))
            e = ''.join(str(a) for _,_,a in t['cross'])
            lines.append(f'{j} & {modes} & {equations} & {p} & {q} & {e} '+r'\\')
        lines += [r'\bottomrule\end{tabular}',r'\end{center}']
    return '\n'.join(lines)


def main():
    certs = best_certificates()
    objects,records = {},[]
    for n,r,path in certs:
        payload = path.read_bytes()
        sha = hashlib.sha256(payload).hexdigest()
        obj = json.loads(payload)
        verify(obj)
        ap = ROOT/f'audit_m{n}_r{r}.json'
        cached = json.loads(ap.read_text()) if ap.exists() else {}
        if cached.get('certificate_sha256') != sha:
            cached = independent_check(obj)
            cached['certificate_sha256'] = sha
            ap.write_text(json.dumps(cached,indent=2)+'\n')
        assert cached['independent_exact_reconstruction'] and cached['full_sympy_identity']
        objects[n] = obj
        coeff_name = f'coefficients_m{n}_r{r}.csv'
        with (ROOT/coeff_name).open('w',newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['vector']+[f'k={k}' for k in range(n+1)])
            for j,row in enumerate(obj['coefficients'],1):
                coeffs = [decode_rational(z) for z in row]
                assert all(c.is_Rational for c in coeffs)
                writer.writerow([j]+list(map(str,coeffs)))
        records.append(dict(n=n,rank_upper_bound=r,certificate=path.name,
                            coefficient_matrix=coeff_name,certificate_sha256=sha,
                            independently_verified=True))
        print(json.dumps(records[-1]),flush=True)
    # Compare logarithmic rates by exact integer powers, not floating point.
    bm,br,_ = certs[0]
    for n,r,_ in certs[1:]:
        if r**bm < br**n:
            bm,br = n,r
    beta = sp.log(br,2)/bm
    gamma = -sp.log(sp.Integer(br)**sp.Rational(1,bm)-1,2)
    beta_decimal,gamma_decimal = str(sp.N(beta,16)),str(sp.N(gamma,16))
    sizes = ', '.join(f'S({n})\\leq {r}' for n,r,_ in certs)
    rows = '\n'.join(f'{n} & $('+', '.join(map(str,objects[n]['profile']))+f')$ & {r} & {dict(zip(range(7,15),[13,15,18,24,36,45,54,86]))[n]} '+r'\\' for n,r,_ in certs)
    files = '\n'.join(r'\item \texttt{'+p.name.replace('_',r'\_')+r'}; coefficient matrix '+r'\texttt{'+f'coefficients_m{n}_r{r}.csv'.replace('_',r'\_')+r'}.' for n,r,p in certs)
    note = r'''\input{preamble}
\title{Further exact spanning certificates\\
Reconstructing the reported bounds through fourteen qubits}
\date{September 30, 2026. Private note for discussion; not for circulation.}
\begin{document}\maketitle
\noindent
This note extends Note~2b by independently reconstructing further
block-symmetric spanning sets from the profiles reported in the private
draft.  The original vector lists were not available.  Every bound below
has an explicit new vector list, exact spanning coefficients, and an
independent exact check.  No optimality or priority is claimed.

\section{Statement}
\begin{theorem}
The certified upper bounds in the following table hold.
Each bound is witnessed by that many linearly independent real
stabilizer vectors, with rational spanning coefficients.
\end{theorem}
\begin{center}
\begin{tabular}{@{}rccc@{}}\toprule
$m$ & block profile & certified size here & reported size in draft\\\midrule
@@ROWS@@
\bottomrule\end{tabular}
\end{center}
Together with $S(7)\leq12$ and $S(8)\leq15$ from Note~2b, this makes
the listed upper bounds independent of the arrival of the original lists.
No assertion $S(m)=r$ follows from a spanning set of size $r$.

\begin{corollary}
\[
 \csym\leq \beta=\frac{\log_2 @@BR@@}{@@BM@@}
       =@@BETA@@\ldots.
\]
Every symmetric $n$-qubit vector has stabilizer rank
$O(@@BR@@^{n/@@BM@@})$, uniformly in the vector, and the upper bound is
$@@BR@@^{n/@@BM@@}$ when $@@BM@@\mid n$.  In particular this applies
to every Dicke layer and every single-qubit tensor power.
Moreover, in the normalization of Note~6d,
\[
 c_k^*\leq 2^{-\gamma k+O(\log k)},\qquad
 \gamma=-\log_2(@@BR@@^{1/@@BM@@}-1)=@@GAMMA@@\ldots.
\]
\end{corollary}
\begin{proof}
Note~2 gives $\csym=\inf_m m^{-1}\log_2 S(m)$ and submultiplicativity
of $S$.  Insert the best certified size above.  For general $n$, split
$n=@@BM@@q+r$ with $0\leq r<@@BM@@$ and absorb the finite factor
$S(r)$ in the constant.  Note~6d gives
$c_k^*\leq S(s)/\binom{s}{k}$.  Taking $s$ divisible by $@@BM@@$ and
optimizing $s/k$ gives $\gamma=-\log_2(2^\beta-1)$ exactly as in
Note~2b.  Rounding to a permitted $s$ costs $O(\log k)$ in the exponent.
\end{proof}

\section{Certificates and verification}
The vectors use the free and tied block conventions of Note~2b.
For a free block $z_j$ is its Hamming weight; for a tied block all bits
are required to be equal and $z_j$ is their common bit.  The amplitudes
on the affine support are
\[
 (-1)^{\sum_jp_jz_j+\sum_jq_j\binom{z_j}{2}
                    +\sum_{j<l}e_{jl}z_jz_l}.
\]
The parity-equation entry $a:b$ means
$\sum_{j:\,a_{j-1}=1}z_j\equiv b\pmod2$, where
$a=\sum_j a_{j-1}2^{j-1}$.  All displayed $p,q,e$ are bit strings;
the order in $e$ is $(1,2),(1,3),(2,3)$ for three blocks.
These formulas are affine supports with quadratic phases, hence
stabilizer vectors by Note~0.  The tables below give all parameters.

Let $A_m$ have these vectors as columns, in their listed order, and
$D_m=(\delta_{m,0},\ldots,\delta_{m,m})$.  The exact identities are
$A_m C_m=D_m$.  The full rational matrices $C_m$ are delivered both
inside the certificate JSON files and as CSV files with rows indexed
by the listed vectors and columns $k=0,\ldots,m$.
The files are in \texttt{proofs/spanning\_certificates/}:
\begin{itemize}
@@FILES@@
\end{itemize}

The exact verifier checks each support and its entire quadratic phase,
then checks every coordinate of every identity after clearing rational
denominators.  A second check reconstructs the vectors through the
pre-existing challenge verifier and checks the identities by symbolic
arithmetic.  Identical physical rows may be grouped only after checking
that their target Hamming weights agree, so every physical coordinate is
covered.  Exact elimination verifies column independence.  The audit
records bind each verdict to the SHA256 of its certificate file.

Numerical search selected the candidate lists; no numerical tolerance
is used to accept a certificate.  The proof of each upper bound is the
displayed affine/quadratic construction together with its supplied
exact matrix identity.  The data also permit direct reproduction with
\texttt{verify.py} from Note~2b.

\section{Explicit vector lists}
@@TABLES@@

\section{What it is for, and what is open}
These certificates strengthen the paper's constructive results and the
large-weight upper bounds for the layer constants.  They do not prove
positivity of any $c_k^*$ with $k\geq2$, a lower bound for a Dicke layer,
or a smaller-rank hypergraph tile.  The tile project is separate and
remains unresolved.  The original author's lists remain distinct
artifacts and are not claimed to have been recovered or audited here.
\end{document}
'''
    replacements = dict(SIZES=r'\['+sizes+r'\]',ROWS=rows,BR=str(br),BM=str(bm),
                        BETA=beta_decimal,GAMMA=gamma_decimal,FILES=files,
                        TABLES='\n'.join(vector_tables(n,objects[n]) for n,_,_ in certs))
    for key,val in replacements.items():
        note = note.replace('@@'+key+'@@',val)
    output = ROOT.parents[1]/'notes'/'series'/'02c_spanning_extension.tex'
    output.write_text(note)
    summary = dict(certificates=records,best_m=bm,best_size=br,
                   exponent_exact=f'log_2({br})/{bm}',
                   layer_decay_exact=f'-log_2({br}^(1/{bm})-1)',
                   note=str(output),paper_modified=False)
    (ROOT/'extension_results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__ == '__main__':
    main()
