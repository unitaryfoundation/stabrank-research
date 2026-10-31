# Referee N50

Round 36, second pass. Cards S1683, S1720, S1721, S1762, S2103, S2109, S2163, S2164. Verdicts were written before any card History or earlier referee file was read. No scripts were run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1683 | Correct | yes | Parseval gives (a); Walsh inversion and Pauli-related slices give (b) with $c(x)\in\varpi^r\mu_4$ in $\mathbb Z[i]$; S0921 closes; $\dim V=4L+2$ for every two-strand chain. |
| S1720 | Correct | yes | The identity, unit arithmetic, three ladders, both HL/DL implications and both weak exponents re-derived. |
| S1721 | Correct | yes | Parity gives $c_I\in\{0,2\}$; cut identity gives $|I|+\beta$; the counts add to $(3\lfloor n/2\rfloor+5)K+\beta$; converse is S0988 with $e_2=\mathbf 1_U$. |
| S1762 | Correct | yes | Index below $n$ gives $A_n$; $A_n\to S_\chi$ is trivial; S1664(a) gives the 18 rays; $n\ge5$ makes $g$ well defined on all four residues. |
| S2103 | Minor | yes | Everything re-derived, reading $B^{\rm re}$ as an indexed family. As a set of vectors the multiplicity equality in (i) can drop to $\le$, which is all that is used. |
| S2109 | Correct | yes | S2101(ii) with S2107 on flat cells, S2108 on non-flat cells; converse takes a single-flat basis, where $V^{\rm cell}=V$, $\mu=M$. |
| S2163 | Minor | yes | Moebius decoupling both ways, flat splitting and $\mu=7$ all check. $N$ must count index sets $T$, and $\epsilon^{\mathbb R}_{T,a}(V)$, flat, $V^{\mathbb R}_{T,a}$ are defined only by analogy. |
| S2164 | Wrong | no | Clause 1, first bullet fails: $B=\{1,(-1)^{x_1},(-1)^{x_1x_2}\}$ on $\mathbb F_2^2$, sub-cell $\{x_1=1\}$, $q_1\oplus q_3=x_2$ is affine. Clause 2's "all $q_l$ constant" also fails literally. |

## 2. Clauses that stand

**S2164.**

- $\dim\mathcal L_{T,a}\le|T|\le\mu$, and $|B^{\rm pcell}|\le\mu4^\mu N$ with $N$ counting index sets $T$.
- Clause 1, second bullet: $L_V\subseteq L_{B^{\rm pcell}}$ on two-strand chains, for every $L$. The route's citation of S1909 covers small $L$ only; the proof in Notes covers all $L$.
- Clause 2, the isotropic coset statement: every $q_l|_F$ is affine and $a_{\max}(V_F)\le e_B(V_F)\le2\lceil\log_2\rho_F\rceil\le2\lceil\log_2\mu\rceil$ for all $\mu\ge1$.
- Clause 2, last sentence, with "constant" replaced by "pairwise equal up to a constant": at most $2^{|T|-1}$ subflats and flat-cell exponent $0$.
- Clause 1, first bullet, holds in two weaker forms. (a) On the parent cell: if $q_l\oplus q_{l'}\notin\mathcal L_{T,a}$ then it is not in $\mathrm{Aff}(A_{T,a})$. (b) On sub-cells, after iterating the refinement (Notes), with the same size bound.

## 3. `uses` corrections

- S1683: none.
- S1720: none.
- S1721: none.
- S1762: S1660 listed, never invoked (comparison only; route Proposition 4.10 is self-contained). S0004 only names $\Lambda_j$.
- S2103: **S1720 listed, never invoked.** It appears only in route Proposition 3.2 and the Description, as a comparison outside the sealed Statement. Dropping it may cut much of S1720's downstream count. S1903 only names $c(\mu_0)$ in a comparison. S2101 not needed for a sealed clause (S0710 gives $r\le e$). "Optimal constant" needs S0125, which is not listed.
- S2109: none.
- S2163: S0741 listed, never invoked. S2103 not needed: route Theorem 2.1 reproves its $\mu\le6$ content directly from the S2100 and S2101 arguments.
- S2164: S0741 listed, never invoked. S0423 enters only through S0424. The second bullet needs the S2100 argument and the structure of S0562, S0662, not listed directly.

## 4. Notes

**S1683.** (a) $\sum_z|b_z(x)|^2=2^k\sum_y\tilde t(x,y)$ and $|b_z(x)|=|c(x+\alpha_z)|$; summing over $x$ gives $\|c\|^2=\sum_xc(x)$ with $c(x)\in\mathbb Z_{\ge0}$, so $c$ is $0/1$. (b) $\varphi(y)\tilde t(x,y)=c(x)\hat g_x(y)$ forces $|c(x)|^2=2^{r_x}$. The route's ratio $g_x/g_{x'}=\mathrm{const}\cdot(-1)^{w\cdot z}$ is right: $\mathrm{supp}\,s'_l=A_l\times\mathbb F_2^k$, and a $\mathbb Z_4$-quadratic phase has cross term $2B(x,z)$. Since $c(x)\in\mathbb Z[i]$ has norm $2^r$, $c(x)\in\varpi^r\mu_4$. The route's Lemma 3.1(b) omits connectivity; the card rightly adds it. For $M$: pieces of any two-strand chain are independent by descending induction on $N^k_a,H^k_a$, so $\dim V=4L+2>2L+3$ for $L\ge1$. The last clause is read inside "both cases"; the Description excludes non-diagonal twists through complex $\varphi$.

**S1720.** $2=-i\varpi^2$, $2/\varpi=1-i=-i\varpi$, and $(\zeta-1)/\varpi=0,i,i-1,-1$ for $\zeta=1,i,-1,-i$. Each level set lies on a flat of dimension $\le\dim A_l$, so S0822 costs $\le\lfloor\dim A_l/2\rfloor+1$. HL$\Rightarrow$DL: $K+3(\lfloor n/2\rfloor+1)K+P(n)K$. DL$\Rightarrow$HL: two divisions, $c/2=(ic/\varpi)/\varpi$. Weak forms with $N=nK\ge4$, $C\ge0$: $K(\frac32n+4)\le3.5N$, so $3.5N+N^C\le N^{C+2}$; and $n^C(nK)^{C^2}\le(nK)^{C^2+C}$. A wHL use with $|I|\le1$ is trivial, since an even count of one flat is empty.

**S1721.** Units are $\equiv1\pmod\varpi$, so $f\equiv c_I$ and $c_I\in\{0,2\}$. At a point of $C_{ll'}$ the three-term identity gives $2-1$, $1$ or $0+1$. Max cut gives $|X|+\beta\le|I|+\beta$. $\beta\le|E|/2\le K(K-1)/4$. Equal flats ($A_l=A_{l'}$) cause no trouble.

**S1762.** Coset action: a subgroup of index $<n$ contains $A_n$ for $n\ge5$. $n!/2>(n-1)!\ge\chi!$ makes $A_n\to S_\chi$ trivial. The count is the same for summand sets and ray sets, since optimal rays are independent. S1664(a) gives $F\in V_n$. For $n\ge5$ the interior $\{1,\dots,n-1\}$ meets all four residues, so $g$ is defined there, and $\alpha,\beta$ absorb the endpoints.

**S2103.** (i) Set reading: $n=1$, $s_1=(1,i)$ ($\lambda=x$, $q=0$), $s_2=(1,-i)$ ($\lambda=x$, $q=x$). Then $(l,a)=(1,0)$ and $(2,0)$ give the same vector $e_0$, so as a set of vectors $0$ lies in one support while $|T(0)|=2$. The route counts pairs $(l,\lambda_l(x))$, so the family reading is meant and the equality holds there. (ii) Generators of $(B^{\rm re})^{\rm cell}$ are indexed by $(T,a)$, $l\in T$, since a nonempty intersection picks one $a_l$ per $l$. The last inequality needs $N\le M^\mu$ for $1\le\mu\le M$, which gives $2^\mu N\le(2M)^\mu$; the route's $N\le(M+1)^\mu$ alone is not enough. Values $s_{\mathbb R}=0,2,2,4,4,6$ re-derived from $2^{\rho-1}\mid\det$, Hadamard and the forced $d_2,\dots,d_{\rho-1}$ even; $s_{\mathbb R}$ is monotone by bordering $N'\sim N'\oplus(2)$. (iii) $\mu_i=1$: disjoint supports give $e_i=0$ directly. $\mu_i=2$: S1920 lattice form. $3\le\mu_i\le5$: $e_i\le2\log_2\mu_i$. For $m=M_i\ge3$: $\mu(2m+1)^\mu\le m^{3\mu}\le m^{4\mu_0}$. S1901 adds. "Optimal" holds for the stated $V'$ at towers ($V'=V$, S0125); nothing is claimed against larger $V'$. At $\mu_0=2$, S1903's constant is already $2$, a harmless misquote.

**S2109.** S2101(ii) re-derived. Flat $T$: pick $\rho_T$ independent phases for S2107. Non-flat $T$: S2108 verbatim. Converse: $V^{\rm cell}=V$ on one flat, $r(V,V)=a_{\max}(V)$ by S0710.

**S2163.** Item 1: for $x\in\Omega_{U,b}$, $x\in A_{T,a}$ iff $T\subseteq U$ and $a=b|_T$; so Moebius inversion on $(T,b|_T)$ gives $\le$, and restriction to $\Omega_{U,b}$ gives $\ge$. Read $\epsilon^{\mathbb R}_{T,a}(V)=\min\{e:\varpi^et|_{\Omega_{T,a}}\in N^{\mathbb R}_{T,a}R^T\ \forall t\in L_V\}$, and $V^{\mathbb R}_{T,a}=\mathrm{span}\{\sigma_{l,T,a}:l\in T\}$. Item 2: with flat meaning $\Omega_{T,a}=A_{T,a}$, the flat cells are disjoint and $t\mathbf 1_{A_{T,a}}\in L_{V^{\mathbb R}_{T,a}}$; the residual goes through item 1. The route's "(equivalently $\Omega_T=A_T$)" is false for one $a$ ($T=\{1\}$, $A_2\subseteq\{\lambda_1=1\}$, $a=0$), but the proof works with either definition. Item 3 at $\mu=7$: a non-flat cell has $|T|\le6$, so $\epsilon\le s_{\mathbb R}(6)=6$; flat cells of dimension $7$ use S2162, dimension $6$ S2162, dimension $\le5$ S0425. Set-builder for $N$: it must count $T$, as in S2103. If it counted distinct flats, $s_1=i^{x_1}$, $s_2=i^{x_2}(-1)^{x_1x_2}$ would give $N=1$ and $9>8$ vectors in $B^{\rm acell}$.

**S2164.** Counterexample to clause 1, first bullet. $n=2$, $M=3$, $\lambda_l=0$, $\kappa_l=1$, $q_1=0$, $q_2=x_1$, $q_3=x_1x_2$, $T=\{1,2,3\}$, $a=0$, $A_{T,a}=\mathbb F_2^2$. The span is $\{0,x_1,x_1x_2,x_1+x_1x_2\}$, so $\mathcal L_{T,a}=\{0,x_1\}$ and the sub-cells are $\{x_1=0\},\{x_1=1\}$. On $\{x_1=1\}$: $(-1)^{q_1}=(1,1)$, $(-1)^{q_3}=(1,-1)$ are distinct, not proportional, and $q_1\oplus q_3=x_2$ is affine with polar rank $0$. Adding an idle $x_3$ makes the sub-cell $2$-dimensional. The route's proof forgets that restriction creates new affine differences. Attacks tried: the pair survives under any reading, since $q_1\oplus q_3=x_1x_2\notin\mathcal L_{T,a}$; only replacing $A_{T,a,c}$ by $A_{T,a}$ rescues the text, and that is not what is sealed.

Repair: refine repeatedly by nonconstant affine elements of the current restricted span. Each split lowers the dimension of the span modulo constants, so there are at most $2^{|T|}$ leaves and the bound $\mu4^\mu N$ survives. On a leaf each $q_l\oplus q_{l'}$ is constant or non-affine.

Clause 2, last sentence. $q_1=x_1$, $q_2=x_1+x_2$ on $\mathbb F_2^2$, $U=\mathbb F_2^2$, $F=\mathbb F_2^2$. The half-spaces are $\{x_2=0\},\{x_2=1\}$, and $q_1=x_1$ is not constant on them. The route's proof uses level sets of $\Phi_F$, a different refinement. Exponent $0$ still holds: on each subflat the span is one ray.

Clause 1, second bullet, all $L$. In a two-strand chain every exact region has $N_T$ of rank $1$, except the top cells $T=\{B^{L-1}_a,u'^L_a\}$: $N_0$; $F^0_a$; $N^k_a$ and $H^k_a$ for $1\le k<L$. So the S2100 inversion gives $t_0\in L_{B^{\rm cell}}\subseteq L_{B^{\rm pcell}}$ for $t_0=t-\sum_at\mathbf 1_{T^L_a\times L}$. On top, $t\mathbf 1_{T^L_a\times L}$ is an $R$-combination of $\mathbf 1_{H^L_a}$, $\mathbf 1_{N^L_a}$, which are in $B^{\rm pcell}$ up to sign. The refinement of the Repair keeps this.

Clause 2, first display: $\Phi$ from a basis of the linear parts has full image, so S0424 applies with $M=\rho_F$.

## 5. Flags outside the batch

- S2162: S2163's $\mu=7$ clause inherits its $M=7$ computation, which N38 passed on a script read, not a run.
- S2108: its History reports a counterexample at $\mu=8$. If so, S2109's forward direction is vacuous beyond the cases already proved.
- Users of S2164: any card citing "non-affine difference on every sub-cell" or "all $q_l$ constant" needs the repaired form.
- Route 25 Section 2.1: "equivalently $\Omega_T=A_T$" is false for a single $a$. Later routes that copy the definition of a flat phase-cell should be read with $\Omega_{T,a}=A_{T,a}$.
- Dates of S2162, S2163, S2164 are 2026-04-14, before the round.
