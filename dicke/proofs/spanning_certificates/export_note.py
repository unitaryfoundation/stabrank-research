"""Render the checked certificate data into the private result-note format."""
import json
from pathlib import Path
import sympy as sp
from verify import verify, decode_rational

ROOT = Path(__file__).resolve().parent


def table(obj):
    rows = []
    for j, t in enumerate(obj['terms'], 1):
        assert all(a % 2 == 0 for a in t['linear'])
        assert t['freeze'] == [-1, -1]
        mode = ''.join('F' if m == 'free' else 'T' for m in t['modes'])
        equations = []
        for mask, rhs in t['parity_equations']:
            lhs = '+'.join(f'z_{a+1}' for a in range(2) if mask >> a & 1)
            equations.append(lhs + r'\equiv ' + str(rhs))
        cond = r',\ '.join(equations) if equations else r'\text{none}'
        p = ''.join(str(a//2) for a in t['linear'])
        q = ''.join(map(str, t['quadratic']))
        e = t['cross'][0][2]
        rows.append(f'{j} & {mode} & ${cond}$ & {p} & {q} & {e} '+r'\\')
    return '\n'.join(rows)


def matrix(obj):
    rows = []
    for row in obj['coefficients']:
        entries = [8*decode_rational(c) for c in row]
        assert all(z.is_Integer for z in entries)
        rows.append(' & '.join(map(str, entries))+r'\\')
    return '\n'.join(rows)


def main():
    a = json.loads((ROOT/'certificate_m7_r12_real.json').read_text())
    b = json.loads((ROOT/'certificate_m8_r15_real.json').read_text())
    for obj in (a, b):
        verify(obj)
    text = r'''\input{preamble}
\title{Exact spanning certificates on seven and eight qubits\\
$S(7)\leq 12$, $S(8)\leq 15$, and their asymptotic consequences}
\date{September 30, 2026. Private note for discussion; not for circulation.}
\begin{document}
\maketitle

\noindent
This note gives explicit, independently reconstructed spanning sets for
the symmetric subspaces on seven and eight qubits.  The block profiles
are $(5,2)$ and $(5,3)$.  They certify the bounds requested from the
private draft, improving its seven-qubit size from $13$ to $12$ and
reproducing its eight-qubit size $15$.  These are new vector lists, not
the original author's missing lists.  Both certificates use real
stabilizer vectors and rational coefficients.  No optimality is claimed.

\section{Statement}

Notation is that of Notes~0 and~2: $\delta_{m,k}=\sum_{|x|=k}\ket{x}$,
$\Sym_m=\Span\{\delta_{m,k}:0\leq k\leq m\}$, and $S(m)$ is the least
number of stabilizer states whose span contains $\Sym_m$.  All vectors
below are unnormalized; this does not affect their rays or $S(m)$.

\begin{theorem}\label{thm:certificates}
There are $12$ linearly independent real stabilizer vectors on seven
qubits whose span contains $\Sym_7$, and $15$ linearly independent real
stabilizer vectors on eight qubits whose span contains $\Sym_8$.
In particular $S(7)\leq 12$ and $S(8)\leq 15$.
\end{theorem}

\begin{corollary}\label{cor:exponent}
The symmetric spanning exponent satisfies
\[
 \csym\leq \beta:=\frac{\log_2 15}{8}<\frac12,
 \qquad \beta=0.4883613244\ldots.
\]
For every $n$, every symmetric $n$-qubit vector has stabilizer rank
$O(15^{n/8})$.  This includes every Dicke layer and every single-qubit
tensor power, with a constant independent of the layer and the state.
For $8\mid n$ the upper bound is exactly $15^{n/8}$.
\end{corollary}

\begin{corollary}\label{cor:layers}
In the normalization of Note~6d,
\[
 c_k^*\leq\min_{\substack{s\geq k\\8\mid s}}
       \frac{15^{s/8}}{\binom{s}{k}}
       =2^{-\gamma_8 k+O(\log k)},
 \qquad
 \gamma_8=-\log_2(15^{1/8}-1)=1.3116833625\ldots.
\]
Here the asymptotic expression describes the displayed minimum, and
does not assert equality for $c_k^*$.  It improves the coefficient
$1.2716\ldots$ obtained in Note~6d from $S(6)=8$.
\end{corollary}

\section{Explicit stabilizer vectors and spanning identities}

Split the coordinates into consecutive blocks $B_1,B_2$ of the indicated
sizes.  Let $w_j=|x_{B_j}|$.  A mode $F$ imposes no block restriction and
sets $z_j=w_j$.  A mode $T$ requires all bits of the block to be equal
and sets $z_j$ to their common value, either $0$ or $1$.  The additional
congruences in the tables are modulo $2$.  Outside these restrictions
the vector is zero; on the support its amplitude is
\begin{equation}\label{eq:vector}
 s(x)=(-1)^{p_1z_1+p_2z_2+q_1\binom{z_1}{2}
                  +q_2\binom{z_2}{2}+e z_1z_2}.
\end{equation}
The entries $p_1p_2$ and $q_1q_2$ in the tables are pairs of bits.
For example, mode $TT$ with $z_1+z_2\equiv0$ and zero phase is the
unnormalized GHZ vector $\ket{0^m}+\ket{1^m}$.

All these supports are affine: a tied block is defined by equations
$x_a=x_b$, and each parity constraint is linear in the physical bits.
For a free block $z_j\bmod2$ is a linear function and
$\binom{z_j}{2}\bmod2=\sum_{a<b\in B_j}x_ax_b$ is quadratic.
For a tied block $z_j$ is one physical bit and $\binom{z_j}{2}=0$.
Thus every phase in~\eqref{eq:vector} is quadratic on an affine support,
so each table entry is a stabilizer vector by Note~0's canonical form.
The supports allowing tied blocks include GHZ-type states in addition
to the freely varying and frozen blocks of the draft's phase formula.

\subsection{Seven qubits, blocks $(5,2)$}
Let $s_1,\ldots,s_{12}$ be the following vectors.
\begin{center}\small
\begin{tabular}{@{}rccccc@{}}\toprule
$j$ & modes & constraints & $p_1p_2$ & $q_1q_2$ & $e$\\\midrule
@@TABLE7@@
\bottomrule\end{tabular}
\end{center}
Set $A_7=(s_1\ \cdots\ s_{12})$, a $128\times12$ matrix, and
$D_7=(\delta_{7,0}\ \cdots\ \delta_{7,7})$.  The complete spanning
identity is $A_7C_7=D_7$, where
\[
8C_7=\begin{pmatrix}
@@MATRIX7@@
\end{pmatrix}.
\]

\subsection{Eight qubits, blocks $(5,3)$}
Let $t_1,\ldots,t_{15}$ be the following vectors.
\begin{center}\small
\begin{tabular}{@{}rccccc@{}}\toprule
$j$ & modes & constraints & $p_1p_2$ & $q_1q_2$ & $e$\\\midrule
@@TABLE8@@
\bottomrule\end{tabular}
\end{center}
Set $A_8=(t_1\ \cdots\ t_{15})$, a $256\times15$ matrix, and
$D_8=(\delta_{8,0}\ \cdots\ \delta_{8,8})$.  The complete spanning
identity is $A_8C_8=D_8$, where
\[
8C_8=\begin{pmatrix}
@@MATRIX8@@
\end{pmatrix}.
\]

\section{Proof and independent verification}

\begin{proof}[Proof of Theorem~\ref{thm:certificates}]
The affine-support and quadratic-phase argument above proves that all
columns are stabilizer vectors.  Substitution in the two displayed
matrix identities proves that every Dicke layer is in their span.
There are only $18$ block-weight pairs for $(5,2)$ and $24$ for $(5,3)$;
the formulas also permit direct verification on those pairs.  The
supplied verifier checks all $128$ and $256$ physical coordinates,
respectively, with integer arithmetic after clearing denominators.
Exact Gaussian elimination gives column ranks $12$ and $15$.
\end{proof}

The machine-readable certificates, in
\texttt{proofs/spanning\_certificates/}, are
\begin{quote}\ttfamily
certificate\_m7\_r12\_real.json\\
certificate\_m8\_r15\_real.json
\end{quote}
Each file contains the vectors, coefficient matrices, and affine
quadratic normal forms.  The first block occupies the low bits of
each coordinate index.  Hamming weight does not depend on this choice.

The reusable script \texttt{verify.py} accepts a vector list as exact
phase codes, sparse supports and phases, or dense Gaussian-rational
amplitudes.  It also accepts the block descriptions above.  It checks
affineness of each support, reconstructs and checks the entire phase
function, solves for all layers over $\Qi$ when coefficients are not
provided, and checks every physical coordinate of every identity.
Global Gaussian-rational factors in dense inputs are removed exactly;
the output coefficients refer to the resulting canonical vectors.
Floating-point input amplitudes are rejected.
From that directory, the command
\begin{quote}\ttfamily
python verify.py input.json --output checked.json
\end{quote}
checks an incoming list and writes its exact spanning coefficients;
\texttt{--recompute} ignores supplied coefficients and solves afresh.

The script \texttt{audit.py} rebuilds the vectors with the pre-existing
challenge verifier's independent implementation and checks the full
identities again by exact symbolic matrix multiplication.  It also
checks rejection of non-affine supports, cubic phases, odd mixed
$\integer_4$ phases, incorrect coefficients, missing spanning vectors,
floating inputs, and unequal nonzero amplitude magnitudes.  Its
fourteen-qubit capacity test verifies a tensor product of the
seven-qubit certificate on all $16384$ coordinates; this is a verifier
test and is not advertised as a new spanning record.

Numerical simultaneous pursuit was used only to select candidate
columns.  No floating-point residual enters either certificate's
acceptance criterion.  The scripts and exact data are private artifacts;
there is no publication or priority claim here.  In particular, the
original lists reported for $m=9,\ldots,14$ remain unverified by this work.

\begin{proof}[Proof of Corollary~\ref{cor:exponent}]
By Note~2, $\csym=\inf_m m^{-1}\log_2S(m)$ and
$S(a+b)\leq S(a)S(b)$.  Insert $S(8)\leq15$.  For $n=8q+r$ with
$0\leq r<8$, the bound $S(n)\leq15^qS(r)$ gives the uniform constant
$\max_{0\leq r<8}S(r)15^{-r/8}$.  This maximum is finite, and every
symmetric vector has rank at most $S(n)$ by Note~2.
The strict improvement follows from $15<16$.
\end{proof}

\begin{proof}[Proof of Corollary~\ref{cor:layers}]
The infimum formula of Note~6d and the preceding certificate give
$c_k^*\leq15^{s/8}/\binom{s}{k}$ for every multiple $s$ of eight.
Write $s=\sigma k$ and let $H$ be binary entropy.  The exponent to
maximize is $g(\sigma)=\sigma H(1/\sigma)-\beta\sigma$.
Its derivative is $\log_2(\sigma/(\sigma-1))-\beta$, so the unique
maximum is at $\sigma=2^\beta/(2^\beta-1)$, with value
$-\log_2(2^\beta-1)$.  Stirling's bounds, and rounding $s$ to a
multiple of eight, change the logarithm of the minimum by $O(\log k)$.
This yields the stated formula.  The rate strictly improves that from
$\beta=1/2$ because $\beta<1/2$.
\end{proof}

\section{What it is for, and what is open}

The eight-qubit certificate turns the draft's reported bound below
$1/2$ into an independently checked result.  The seven-qubit list is
one vector smaller than the reported size $13$, but its exponent
$\log_2(12)/7$ is larger than $1/2$ and does not improve the asymptotic
bound.  Neither $S(7)=12$ nor $S(8)=15$ is asserted: these are upper
bounds only.  The later lists, in particular the reported
$S(13)\leq54$, can be submitted to the same exact verifier when they
arrive.  No unverified later size is used in the consequences above.
\end{document}
'''
    for name, value in [('TABLE7',table(a)), ('MATRIX7',matrix(a)),
                        ('TABLE8',table(b)), ('MATRIX8',matrix(b))]:
        text = text.replace('@@'+name+'@@', value)
    output = ROOT.parents[1] / 'notes' / 'series' / '02b_spanning_certificates.tex'
    output.write_text(text)
    print(output)


if __name__ == '__main__':
    main()
