# Referee report: S40761

Referee: independent agent (02), 2026-12-02.
Card: ledger/cards/S40761-multi-cluster-codimension-barrier-symplectic-limit-sqrt-two-floor.md
Sources: attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md Section 1.6 (Theorem 7);
attacks/round62-dicke-beyond-32-25/10-referee-07.md Section 2.

## 1. Statement as refereed

The `## Statement` of the card, parts (a), (b)1, (b)2, read against the proof in
07 Section 1.6 (Theorem 7, which states S40646) plus the three repairs of 10 Section 2.3
(proper $W$, unit $\delta_0=|0^n\rangle$, pairwise non-proportional phases).
I re-derived every step by hand; no computation was run. Cards in `uses` taken as given:
S39483(a) (syndrome mass bound) and S39690 (2-design argument; I re-ran its proof for a
general projector $P_W$, since S39690 is stated for $P=\mathbb E_{g\in H}g$ only).

## 2. Part (a): probabilistic construction

**2.1 Orthogonality criterion.** $\Pi_{\mathcal K}=\mathbb E_{g\in G_{\mathcal K}}g$, so
$\langle\phi|\Pi_{\mathcal K}|\phi\rangle=\mathbb E_g\langle\phi|g|\phi\rangle$. For a stabilizer
state $\phi$, $\langle\phi|g|\phi\rangle=\pm1$ if $g\in\pm G_\phi$ and $0$ otherwise. On the
subgroup $A=G_{\mathcal K}\cap(\pm G_\phi)$ the map $g\mapsto\langle\phi|g|\phi\rangle$ is a
$\{\pm1\}$-character ($g\phi=\varepsilon\phi$, $h\phi=\varepsilon'\phi\Rightarrow gh\phi=\varepsilon\varepsilon'\phi$).
Its sum over $A$ is $0$ iff it is nontrivial. Hence $\mathcal K\perp\phi$ iff some
$g\in G_{\mathcal K}\setminus\{I\}$ has $g\phi=-\phi$. Correct.

**2.2 One Pauli.** $g=\theta X^aZ^b$. If $a=0$, $g=\pm Z^b$ with $b\ne0$, and
$g\phi=\pm(-1)^{b\cdot x}\phi$ is never $-\phi$ for full-support $\phi$. If $a\ne0$: I recomputed
$Q(x\oplus a)-Q(x)$ with $x_j\oplus a_j=x_j+a_j-2a_jx_j$: the linear part gives
$\sum_jc_ja_j-2\sum_jB_{jj}a_jx_j$, the quadratic part gives
$2\sum_{j<k}b_{jk}(a_jx_k+a_kx_j+a_ja_k)$, and $\sum c_ja_j=\sum B_{jj}a_j+2\,d\cdot a$. This is the
displayed formula $\phi(x+a)\overline{\phi(x)}=i^{\sum B_{jj}a_j+2\sum_{j<k}B_{jk}a_ja_k}(-1)^{d\cdot a}(-1)^{(Ba)\cdot x}$.
Under either convention for $X^aZ^b$, $g\phi=-\phi$ forces $(Ba)\cdot x\equiv b\cdot x$, i.e.
$Ba=b$, plus one sign condition. Uniformity of $Ba$: with $a_{j_0}=1$, conditional on all other
entries, $(Ba)_k=B_{kj_0}+\text{const}$ for $k\ne j_0$ and $(Ba)_{j_0}=B_{j_0j_0}+\text{(terms in }B_{j_0l},l\ne j_0)$;
the map from $(B_{j_0j_0},B_{kj_0})_{k\ne j_0}$ is an invertible affine (triangular) map, so
$\Pr[Ba=b]=2^{-n}$. $c_j$ uniform in $\mathbb Z_4$ iff $(B_{jj},d_j)$ uniform in $\mathbb F_2^2$, so
$d\cdot a$ ($a\ne0$) is a uniform bit independent of $B$; the sign condition then holds with
probability $\le1/2$. So $\Pr[g\phi=-\phi]\le2^{-(n+1)}$ and
$\Pr[\mathcal K\perp\phi]\le(2^d-1)2^{-(n+1)}<2^{d-n-1}$. Correct.

**2.3 Counting codes.** A code determines its stabilizer group. Ordered bases: first element
$\le2\cdot2^{2n}$ choices (sign times nonzero image), the $(j+1)$-st has image in the
$(2n-j)$-dimensional symplectic complement of the previous images: $\le2\cdot2^{2n-j}$. Product
$2^{2dn+d-\binom d2}$. Each group has exactly $|\mathrm{GL}(d,2)|=2^{d^2}\prod_{j\le d}(1-2^{-j})>2^{d^2}/4$
ordered bases ($\prod_{j\ge1}(1-2^{-j})\approx0.2888$). Count $<4\cdot2^{2dn-\frac32d^2+\frac32d}\le2^{2dn+2}$
since $d^2\ge d$. Correct.

**2.4 Union bound.** For fixed $d$, code $\mathcal K$ and index set $S$ of size $2d+1$,
independence gives probability $<(2^{d-n-1})^{2d+1}$; $\binom s{2d+1}<s^{2d+1}$ (or $=0$ if
$s<2d+1$). Exponent: $(2d+1)\log_2s+2dn+2+(d-n-1)(2d+1)=(2d+1)(\log_2s+d-1)+2-n$. Checked.
To get $<2^{-(2d+2)}$ one needs $n\ge(2d+1)(\log_2s+d)+3$; the hypothesis gives
$n>(2d_{\max}+1)(\log_2s+d_{\max})+4$, and the right side is increasing in $d$ (as $\log_2 s\ge1$).
Sum over $d\ge1$: $\sum2^{-(2d+2)}=\frac1{16}\cdot\frac43=\frac1{12}$. Correct.

**2.5 Non-proportionality.** Distinct parameter tuples $(c,b)$ give distinct rays: if
$i^{Q_1-Q_2}$ is constant it is $1$ (value at $x=0$), so $Q_1=Q_2$ mod 4; evaluation at $e_j$ and
$e_j+e_k$ recovers $c_j$ and $b_{jk}$. Pair collision probability $2^{-(2n+\binom n2)}\le2^{-2n}$;
union over pairs $<s^22^{-2n}/2$. The hypothesis gives $n>3(\log_2s+1)+4$, so
$s^22^{-2n}\le2^{-10}$ with room (indeed $<2^{-19}$ as referee 10 says). Total failure
$<\frac1{12}+2^{-10}<1$. Correct.

**2.6 The "in particular" clause.** If $\mathcal K\perp$ $m$ phases of $\Phi$ with
$m\le2d_{\max}+1$ and codimension $d<\lceil m/2\rceil$, then $2d\le m-1<m$ and
$d\le\lceil m/2\rceil-1\le d_{\max}$; $d=0$ is impossible for $m\ge1$ (the full space is
orthogonal to no nonzero vector), and $1\le d\le d_{\max}$ contradicts the main clause. Correct.

## 3. Part (b)1

**Hypothesis on $W$ and the parenthetical.** For $W=\mathrm{span}(I)$, $|I|=m\le2d_{\max}+1$,
(a)'s "in particular" gives $d_*=\lceil m/2\rceil$, and $\dim W\le m<2^n$ makes $W$ proper. Fine.

**Role of $d_*$ and $t_\alpha$.** $\mathcal K_\alpha\perp W$ gives $\mathrm{codim}\,\mathcal K_\alpha\ge d_*$.
$W_\alpha$ is isometric on $\mathcal K_\alpha$, so $\dim\mathcal C'_\alpha=\dim\mathcal K_\alpha$ and
$|G'_\alpha|=2^n/\dim\mathcal C'_\alpha\ge2^{d_*}$ (only injectivity and the stated fact that
$\mathcal C'_\alpha$ is a stabilizer code on the same $n$ qubits are used; the Clifford property is not
needed otherwise). The map $g\mapsto u_g$ is a homomorphism $G'_\alpha\to\mathbb F_2^n$ with kernel the
$Z$-subgroup, so $|U'_\alpha|=|G'_\alpha|/2^{t_\alpha}\ge2^{d_*-t_\alpha}$. S39483(a) for the trivial
character (whose eigenspace is $\mathcal C'_\alpha$) and $\sigma_{U'}(\delta_0)=1$ give
$\|\Pi_{\mathcal C'_\alpha}\delta_0\|^2\le2^{t_\alpha-d_*}$ (the bound is scale invariant, so the
normalization convention of S39483 does not matter; with $\|\delta_0\|=1$ it reads as stated).

**Norm chain.** $u=(I-P_W)\delta_0$; $\langle\delta_0,u\rangle=\|u\|^2$ (real). $M_\alpha\delta_0\in\mathcal C'_\alpha$,
so $\langle\delta_0,M_\alpha\delta_0\rangle=\langle\Pi_{\mathcal C'_\alpha}\delta_0,M_\alpha\delta_0\rangle$, and
$$\|u\|^2=\Big|\sum_\alpha\lambda_\alpha\langle\Pi_{\mathcal C'_\alpha}\delta_0,M_\alpha\delta_0\rangle\Big|\le
2^{-d_*/2}\sum_\alpha|\lambda_\alpha|2^{t_\alpha/2}\|M_\alpha\delta_0\|.$$
Squaring: $(\sum\dots)^2\ge2^{d_*}\|u\|^4=2^{d_*}(1-\|P_W\delta_0\|^2)\|u\|^2$, using Pythagoras with
$\|\delta_0\|=1$. If $u=0$ the claim is trivial. Correct. The factor $2^{t_\alpha/2}$ is exactly the
loss from $Z$-type stabilizers of the output code, as in the Limits paragraph of S39692.

## 4. Part (b)2

I re-ran the proof of S39690 with $P$ replaced by $P_W$. What it needs:
- $\Pi_{\mathcal K_\alpha}P_W=0$ (from $\mathcal K_\alpha\perp W$), hence $\Pi_{\mathcal K_\alpha}(I-P_W)=\Pi_{\mathcal K_\alpha}$
  and $X_\alpha:=\|W_\alpha\Pi_{\mathcal K_\alpha}(I-P_W)s\|=\|\Pi_{\mathcal K_\alpha}s\|$.
- Ranks: $R_\alpha=\dim\mathcal K_\alpha\le R:=2^{n-d_*}$.
- Trace: $d_W:=\mathrm{Tr}(I-P_W)=2^n-\dim W=\sum\lambda_\alpha\mathrm{Tr}(W_\alpha\Pi_{\mathcal K_\alpha})$ and
  $|\mathrm{Tr}(W_\alpha\Pi_{\mathcal K_\alpha})|\le\|W_\alpha\Pi_{\mathcal K_\alpha}\|_1=R_\alpha$ (partial isometry), so
  $\sum|\lambda_\alpha|R_\alpha\ge d_W$.
- 2-design ($M=2^n$, uniform over stabilizer states): $\mathbb EX_\alpha^2=R_\alpha/M$,
  $\mathbb EX_\alpha^4=R_\alpha(R_\alpha+1)/(M(M+1))$. Hölder $(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$ gives
  $\mathbb EX_\alpha\ge R_\alpha\sqrt{M+1}/(M\sqrt{R_\alpha+1})\ge R_\alpha/\sqrt{M(R+1)}$. So
  $\mathbb ES\ge d_W/\sqrt{M(R+1)}$ for $S=\sum|\lambda_\alpha|X_\alpha$.
- $Y=\|(I-P_W)s\|^2$, $\mathbb EY=d_W/M>0$ because $W$ is proper ($d_W\ge1$). If $Y=0$ then
  $X_\alpha=\|\Pi_{\mathcal K_\alpha}(I-P_W)s\|=0$, so $S=0$. Cauchy–Schwarz:
  $\mathbb E[(S^2/Y)1_{Y>0}]\ge(\mathbb ES)^2/\mathbb EY\ge d_W/(R+1)$.

**Existence of $s_0$.** $\mathbb E[Z1_{Y>0}]=\Pr[Y>0]\,\mathbb E[Z\mid Y>0]\ge c$ with $Z=S^2/Y$ gives
$\mathbb E[Z\mid Y>0]\ge c/\Pr[Y>0]\ge c$, so some stabilizer state with $Y>0$ has $Z\ge c$ (finite
uniform measure). It satisfies $(I-P_W)s_0\ne0$ and the inequality. Arithmetic:
$d_W/(R+1)=2^n(1-\dim W/2^n)/(2^{n-d_*}(1+2^{d_*-n}))=2^{d_*}\frac{1-\dim W/2^n}{1+2^{d_*-n}}$. Correct.

**Degenerate cases.** If no stabilizer code is orthogonal to $W$, $d_*$ may be any number
(even $>n$); then (b)2's hypothesis is unsatisfiable ($I-P_W\ne0$ cannot be an empty sum) and (b)1's
forces $(I-P_W)\delta_0=0$, where the bound is $0\ge0$. The repair $\dim W<2^n$ is exactly what makes
$\mathbb EY>0$; without it (b)2 fails at $W=(\mathbb C^2)^{\otimes n}$, as referee 10 said.

## 5. Summary

All three parts hold as stated, with the proofs in 07 Section 1.6 as repaired in 10 Section 2.3.
(a): orthogonality criterion, per-Pauli probability $\le2^{-(n+1)}$, code count $<2^{2dn+2}$, union
bound $<2^{-(2d+2)}$ under the stated hypothesis on $n$, and non-proportionality all checked.
(b)1: $d_*$ enters through $|G'_\alpha|\ge2^{d_*}$, $t_\alpha$ through $|U'_\alpha|=|G'_\alpha|/2^{t_\alpha}$; the
Cauchy–Schwarz chain is correct. (b)2: S39690's 2-design proof uses nothing about $P$ beyond
$\Pi_{\mathcal K_\alpha}P_W=0$, the trace and $\mathbb EY=\mathrm{Tr}(I-P_W)/M$, so it transfers; $s_0$ exists
because $W$ is proper.
Minor remarks (no effect on the verdict): $n\ge4$ is implied by the other hypothesis; in (b)1
the Clifford property of $W_\alpha$ is used only through "$\mathcal C'_\alpha$ is a stabilizer code".

Verdict: Correct
