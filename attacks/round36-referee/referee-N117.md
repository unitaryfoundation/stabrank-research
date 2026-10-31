# Referee N117

Batch: S4260, S4261, S4262. Round 36, 2026-10-31. Read: routes `attacks/round31-argon/02-diagonal-clifford-full-support.md` (Sections 1-2) and `attacks/round31-argon/03-dicke-code-merging-multiplicity.md` (Sections 1-2), `attacks/round36-referee/referee-N65.md`, `attacks/round36-referee/referee-N52.md` (the cards' own proof pointers), and the Statements of S0001, S0100, S0101, S0420, S2240, S2242, S2322. Histories of the three cards not opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4260 | Correct | yes | Clause 1 from S2322(2) for $\psi\ne0$ and Clifford invertibility; clause 2 from S0420, S0101, plus the $M_{\mathrm{fs}}=1$ case; clause 3 by expanding $\prod_\ell(1-2x_\ell y_\ell)$. All rechecked. |
| S4261 | Correct | yes | Trace identity gives Part 1; $G_l$, the index, the dimension and the corrected chain re-derived and tested on six small pairs, disjoint flats included. |
| S4262 | Correct | yes | Clause 1 case analysis on $r_F$ holds; clause 2 from S2242(1),(2), so `max` is safe; clause 3 contradiction recomputed: $\frac{33}{256}$ against $\frac{20}{256}$. |

## 2. Clauses that stand

No card here is below Minor, so every clause stands.

## 3. `uses` corrections

- S4260: none. S0001, S0100, S0101, S0420, S2322 are all invoked; S2321 and S2320 enter only through S2322.
- S4261: none. S0001 is the definition. Nothing else is invoked: $H\to G$ injective is elementary ($-I\notin H$).
- S4262: none. S2240(2) for the covering, S2242(1),(2) for the atom, S4261(2) for the modulus and the dimension, S0001 as definition.

## 4. Notes

**S4260**
- Clause 1, $k=\chi(\psi)\ge1$: S2322(2) gives $B$ with $H_u^{\otimes n}D_B\psi$ in the span of at most $2k-1$ states $D_j|+^n\rangle$, each a scalar times a $\mu_4$-valued full-support state. Right side: $D_B^\dagger H^{\otimes n}$ is Clifford and $H_u^{-1}=2^{-n}H_u$. Tested at $n=1$: $\delta_0$ gives $1\le1\le1$; $(1,1)$ has $\chi_{\mathrm{fs}}=2$ at $B=0$, $1$ at $B=1$.
- Clause 2: $t\ne0$ since $r\ge1$, so $\tilde t\ne0$ and $M_{\mathrm{fs}}\ge1$. $\mathbb Q(i)$-rationality of the span: linear equations over $\mathbb Q(i)$. Take an independent subset of the $\hat s_j$. S0420 applies at $M\ge2$ with $A=\mathbb F_2^n$; its $v(d_M)\le v(\det)-(M-2)$ rechecked.
- $e^{\min}\le a_{\max}$: $\tilde t\in L_W$ and S0101. $M=1$: $a_{\max}=0\le1=g(1)$. $g'(M)=\log_2M+1/\ln2-1>0$ on $M\ge1$. The last member is $g(2r-1)$.
- Clause 3: $(-1)^{y\cdot x}=\sum_S(-2)^{|S|}x^Sy^S$, $x^S=1$ iff $x\supseteq S$, uniqueness of the multilinear form, $v(-2)=2$. Checked at $n=1$, $B=0,1$ on general $t$.

**S4261**
- Every element of $H$ squares to $I$ (else $-I\in H$), so it is $\pm$ its Hermitian lift and $\varepsilon$ is well defined. $\tilde g_2=\chi_{12}(g)\tilde g_1$ gives the homomorphism even though $\varepsilon$ is not one.
- $\operatorname{Tr}(P_1P_2)=\frac{2^n}{|H_1||H_2|}\sum_g\chi_{12}(g)$ and $\|P_1P_2\|_F^2=\operatorname{Tr}(P_1P_2)$ give Part 1.
- $G_l$: the phase of $X^aZ^b$ on $s_l$ varies in $w$ by $(-1)^{\lambda(w)\lambda(a)+B_q(w,a)+b\cdot w}$, so the condition is $b|_{W_l}=\widetilde B(a,\cdot)$. Size $2^n$. Tests: $|0\rangle\to Z$, $|+\rangle\to X$, $|{+i}\rangle\to Y$.
- Index: common extension exists iff $a\in K_{12}$; fibre $(W_1+W_2)^\perp$. The flats may be disjoint.
- Tested: $|+\rangle,|{+i}\rangle$ ($r=1$, overlap$^2\ \frac12$); $|{+}{+}\rangle,CZ|{+}{+}\rangle$ ($r=2$, $\frac14$); $i^{x_1+x_2+x_3}$ against $|{+}{+}{+}\rangle$ ($\widetilde B=I$, $r=3$, $\frac18$); $|+\rangle,|-\rangle$ (dim 2); $|0\rangle|+\rangle,|1\rangle|{+i}\rangle$ ($r=1$, overlap 0, dim 4, $H_1\cap H_2=\{I\}$).

**S4262**
- Clause 1: $\frac14\sum_tE(\bar\zeta\rho)^t\le\frac12+\frac12|E\rho|$, and S4261(2) with $W_1=W_2=W_F$ gives $|E\rho|\in\{0,2^{-r_F/2}\}$. For $\frac34$: $(\widetilde B_l-\widetilde B_{l'})(w,w)=\mu(w)$ with $\mu=\lambda_l+\lambda_{l'}$. $r_F=0$: $\mu=0$ on $W_F$, $\rho=$ constant times $(-1)^{\text{affine}}$, density $\le\frac12$. $r_F=1$: a rank-1 form is not alternating, $\mu\ne0$, $E\rho^2=0$, density $\le\frac14+\frac1{2\sqrt2}$. $r_F\ge2$: $\le\frac34$. Equality at $(-1)^{x_1x_2}$.
- Clause 2: on a non-empty cell $t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ forces $e_l=e_{l'}$, so the sealed `max` is harmless; $\mu_4$ injects mod $\varpi^3$, one atom. Empty cell: $\alpha=0$, trivial. Bullets: $|E\rho|=2^{-r/2}\ge2\alpha-1$; $\alpha>\frac34$ makes $\rho$ constant by clause 1, then $|E\rho|=1$, $r=0$.
- Clause 3, each number redone in fractions of $|A_l|$: covering $\ge\frac{15}{16}$; outside $B_0$ at most $(m-1)2^{-\kappa-2}\le\frac14$; $B_0$ at least $\frac{11}{16}$. A constant ratio on $l'\in B_0$ gives every condition of (a), so failure of (a) means non-constant.
- Failure of (b) binds every $l''$, for $l'\in B_0$, and a flat's size is a power of 2, so triples are at most $2^{-2\kappa-5}$. Third flats cover at most $(m-2)2^{-\kappa-4}\le\frac1{16}$ of $A_{ll'}$.
- Sum over $B_0$ of $|A_{ll'}\cap U|\ge\frac3{16}\cdot\frac{11}{16}=\frac{33}{256}$. Multiplicity $\mu$ obeys $\mu\le\mathbf 1_{\mu\ge1}+\binom\mu2$, so the sum is at most $\frac1{16}+\binom{m-1}22^{-2\kappa-5}\le\frac1{16}+\frac1{64}=\frac{20}{256}$.
- The "in particular" hypothesis: union bound over $L$. $m=2$: $\kappa=0$, no third flats; the argument still runs. $m\ge2$ is in fact forced by S2240(2) and the density hypothesis.
- Attack tried: hypothesis met with disjoint partners ($A_{l'},A_{l''}$ two halves of $A_l$, $m=3$, $\kappa=1$): non-constant ratio would need $\frac18$ of $A_l$ in $U$, above $\frac1{16}$, so (a) holds. No counterexample found.

## 5. Flags outside the batch

- S2240's sealed setup does not say $c_l\in\mathbb Q(i)$, though $v_\varpi(c_l)$ needs it; S2242, S4262 and others read it that way.
- Route 03 Theorem 1.1(3) (support confinement, code basis) is not sealed in S4261; users were not checked for an appeal to it.
- S4262's Description names S4140 as a user of Part 1, but S4140 is not in its `related`.
