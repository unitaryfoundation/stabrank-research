# Route W2 (round 3): arithmetic and digits — the $\mathbb F_2$ affine-subspace rank of $\mathbf 1_E$ is $\lceil n/2\rceil$; the digit route stops at the first carry

Status legend: **Proved** / **Sketch** / **Conjecture** / **False**. Notation as in `00-brief.md`: $E=E_n=\{e_1,\dots,e_n\}\subset\mathbb F_2^n$, $W_n\propto\mathbf 1_E$, $g_n=\mathbf 1_{E_n\cup\{0\}}$, $\pi=1-\zeta_8$, $v_\pi$ the $\pi$-adic valuation on $\mathbb Z[\zeta_8]$ ($v_\pi(2)=4$, $v_\pi(1-i)=2$). For an affine subspace $A=p+V$ write $V=V(A)$ for its direction space. $D_af:=f+f(\cdot+a)$ is the $\mathbb F_2$-derivative.

Coordinator instruction received mid-route: W1 has proved $\chi(W_n)=\lceil n/2\rceil$; stop the lower-bound attempt, verify W1's Theorem 1, and close with what stands on its own. This report is accordingly short.

## (i) Target

(1) The $\mathbb F_2$ affine-subspace rank $\rho_2(\mathbf 1_E)$: the minimum $r$ such that $\mathbf 1_E=\sum_{j\le r}\mathbf 1_{A_j}$ over $\mathbb F_2$ with $A_j\subseteq\mathbb F_2^n$ affine. (2) The $\pi$-adic digit induction on $\sum_ja_j\mathbf 1_{A_j}i^{q_j}=M\mathbf 1_E$ over $\mathbb Z[\zeta_8]$, and height–length trade-offs. (3) The uncancellable-monomial method on $\bigcup_jA_j\setminus E$.

## (ii) Main results

**Theorem 1 (Proved).** $\rho_2(\mathbf 1_{E_n})=\lceil n/2\rceil$ for all $n\ge1$. More precisely $\rho_2(\mathbf 1_{E_n})\ge\min\big(n,\ \rho_2(\mathbf 1_{E_{n-2}})+1\big)$, and the pairing $\mathbf 1_E=\sum_k\mathbf 1_{\{e_{2k-1},e_{2k}\}}$ (each pair of points is an affine line) attains the bound. The proof is the mod-$2$ shadow of W1's argument: the $\mathbb F_2$-derivative $D_a$ plays the role of the projector $\Pi_{\pm W_{(a,b)}}$ with $a\ne0$, and it is linear (it does not commute with the nonlinear $F$ of F5), as Rule 3 demands.

**Lemma 2 (no-carry digit lemma; Proved).** Let $\sum_{j\le r}a_j\mathbf 1_{A_j}i^{q_j}=M\mathbf 1_E$ with $a_j,M\in\mathbb Z[\zeta_8]$, $M\ne0$, normalised so that $\min_jv_\pi(a_j)=0$, and let $J_0=\{j:v_\pi(a_j)=0\}$. Then over $\mathbb F_2$
$$\sum_{j\in J_0}\mathbf 1_{A_j}=\bar M\,\mathbf 1_E,\qquad \bar M:=M\bmod\pi\in\mathbb F_2 .$$
Consequently: if $v_\pi(M)=0$ (no carry into the target) then $r\ge\lvert J_0\rvert\ge\lceil n/2\rceil$ by Theorem 1; if $v_\pi(M)\ge1$ the lowest digit is an $\mathbb F_2$-syzygy $\sum_{J_0}\mathbf 1_{A_j}=0$ and says nothing about $E$. The same holds one digit higher: since $v_\pi(i^q-1)\ge2$, the digit-$1$ identity is again a pure affine-indicator identity, $\sum_{j\in J_0}\bar a_j^{(1)}\mathbf 1_{A_j}+\sum_{j\in J_1}\mathbf 1_{A_j}=\bar M^{(1)}\mathbf 1_E$ ($J_1=\{v_\pi(a_j)=1\}$, $\bar a_j^{(1)}$ the second digit); phases $i^{q_j}$ first appear at digit $2$, and the $\pm1$ signs $(-1)^{q}$ only at digit $4$ (as $1-(-1)^q=2q$).

**Proposition 3 (carry depth versus height; Proved, elementary).** In the normalised identity of Lemma 2 let $H:=\max_{j,\sigma}\lvert\sigma(a_j)\rvert$ over the four embeddings $\sigma$ of $\mathbb Q(\zeta_8)$ and $t:=v_\pi(M)$. Then $2^{t/4}\le\max_\sigma\lvert\sigma(M)\rvert\le rH$, i.e. $t\le4\log_2(rH)$. So bounded-height decompositions have $O(\log r)$ carry depth, and a decomposition with $v_\pi(M)=0$ has $r\ge\lceil n/2\rceil$. This is the $W_n$-analogue of the earlier repo's Theorem H ($NH\ge\lvert B\rvert\ge2^{\lceil n/2\rceil-1}$ for $\delta_0$), but for $W_n$ there is no forced denominator: $\mathbf 1_E=\sum_k\mathbf 1_{\{e_{2k-1},e_{2k}\}}$ has $M=1$, $H=1$, $r=\lceil n/2\rceil$, $t=0$. Hence **no height–length trade-off beyond "$r\ge\lceil n/2\rceil$ when $t=0$" exists for $W_n$**; the optimum is attained at height $1$ with no carries.

**Observation 4 (the carry obstruction is real; Proved).** The F1 decomposition of $W_4$ has $t>0$: with $O$ the odd-weight strings of $\mathbb F_2^4$ and $q=y_1y_2+y_1y_3+y_2y_3$ in the coordinates of $O$, $2\mathbf 1_E=\mathbf 1_O+(-1)^q\mathbf 1_O$, so $M=2$, $v_\pi(M)=4$, $J_0=\{1,2\}$ and the lowest-digit identity is the trivial syzygy $\mathbf 1_O+\mathbf 1_O=0$; the target is produced entirely by the carry $1-(-1)^q=2q$ at digit $4$. So a digit argument for $\chi(W_n)\ge cn$ cannot stop at the lowest digit; it must propagate the syzygy structure through $t$ levels of carries, with $t$ unbounded in principle ($t\le4\log_2(rH)$ only). I did not carry this out (stopped on instruction); see (v).

**Task (3) (uncancellable monomials on $\bigcup A_j\setminus E$): not attempted** (stopped before starting it). Nothing is claimed.

**Verification of W1's Theorem 1: verified** (section (vii)), with one simplification of its upper bound.

## (iii) Full proofs

### Preliminaries (Proved)

(Q1) For affine $A=p+V$ and $a\ne0$: $D_a\mathbf 1_A=0$ if $a\in V$, and $D_a\mathbf 1_A=\mathbf 1_{A+\langle a\rangle}$ if $a\notin V$ (then $A$ and $A+a$ are disjoint parallel cosets whose union is the affine subspace $A+\langle a\rangle$ of dimension $\dim A+1$). Hence $D_a$ maps $\mathbb F_2$-sums of $r$ affine indicators to $\mathbb F_2$-sums of at most $r$ affine indicators, and kills every term with $a\in V(A_j)$: $\rho_2(D_af)\le\rho_2(f)$, and $\rho_2(D_af)\le r-1$ whenever $f=\sum_{j\le r}\mathbf 1_{A_j}$ and $a\in V(A_j)\setminus0$ for some $j$.

(Q2) Restriction to an affine hyperplane $S$ (followed, for a coordinate hyperplane $x_p=\beta$, by deleting the coordinate) is pointwise: $\mathbf 1_A\mapsto\mathbf 1_{A\cap S}$, an affine indicator or $0$. So $\rho_2(f\lvert_S)\le\rho_2(f)$.

(Q3) $\rho_2(\mathbf 1_{E_m}+\delta_0)\ge\rho_2(\mathbf 1_{E_m})\ge\rho_2(\mathbf 1_{E_{m-1}})$: restrict to the odd-weight hyperplane (kills $\delta_0$, fixes $\mathbf 1_{E_m}$), then to $x_m=0$.

(Q4) $\deg_{\mathbb F_2}\mathbf 1_{E_n}=n$ for $n$ odd and $n-1$ for $n$ even (coefficient of $x_1\cdots x_n$ in $\sum_ix_i\prod_{j\ne i}(1+x_j)$ is $n$, that of $\prod_{j\ne i}x_j$ is $n-1$), while $\deg\mathbf 1_A=\operatorname{codim}A$. This alone only says some term has dimension $\le1$; it is not used below.

### Proof of Theorem 1

Upper bound: $\{e_{2k-1},e_{2k}\}$ is an affine line, and $\{e_n\}$ is a point when $n$ is odd; the $\lceil n/2\rceil$ indicators are disjointly supported and sum to $\mathbf 1_E$.

Lower bound, $n\ge2$. Let $\mathbf 1_{E_n}=\sum_{j\le r}\mathbf 1_{A_j}$. If every $A_j$ is a point, then $r\ge n$ (each $e_i$ must be covered an odd number of times, so at least once, by distinct points). Otherwise pick $j$ with $\dim A_j\ge1$ and $a\in V(A_j)\setminus0$. By (Q1), $\rho_2(D_a\mathbf 1_E)\le r-1$, where $D_a\mathbf 1_E=\mathbf 1_E+\mathbf 1_{E+a}$. Pick $p$ with $a_p=1$ and restrict to $x_p=0$: $E\cap\{x_p=0\}=E\setminus\{e_p\}$, and $(E+a)\cap\{x_p=0\}=\{e_p+a\}$ because $e_i+a$ has $p$-th coordinate $[i=p]+1$. Deleting coordinate $p$, and writing $\bar a\in\mathbb F_2^{n-1}$ for $a$ with coordinate $p$ deleted, (Q2) gives
$$\rho_2(D_a\mathbf 1_E)\ \ge\ \rho_2\big(\mathbf 1_{E_{n-1}}+\delta_{\bar a}\big).$$
Cases: $\bar a=0$: the right side is $\rho_2(\mathbf 1_{E_{n-1}}+\delta_0)\ge\rho_2(\mathbf 1_{E_{n-2}})$ by (Q3). $\bar a=e_k$: $\mathbf 1_{E_{n-1}}+\delta_{e_k}=\mathbf 1_{E_{n-1}\setminus\{e_k\}}$, which restricts under $x_k=0$ to $\mathbf 1_{E_{n-2}}$. $\lvert\bar a\rvert\ge2$: restrict to $x_q=0$ with $\bar a_q=1$; this kills $\delta_{\bar a}$ and $\delta_{e_q}$ and leaves $\mathbf 1_{E_{n-2}}$. In all cases $r-1\ge\rho_2(\mathbf 1_{E_{n-2}})$, so $\rho_2(\mathbf 1_{E_n})\ge\min(n,\rho_2(\mathbf 1_{E_{n-2}})+1)$.

Induction from $\rho_2(\mathbf 1_{E_1})=\rho_2(\mathbf 1_{E_2})=1$: $\rho_2(\mathbf 1_{E_n})\ge\min(n,\lceil(n-2)/2\rceil+1)=\lceil n/2\rceil$. $\square$

Rule 3 check: for the F5 representation $\mathbf 1_E=F(s_1,\dots,s_{2\lceil\log n\rceil})$ with nonlinear $F$, $D_aF(s_1,\dots)\ne F(D_as_1,\dots)$, so (Q1) does not kill anything; only the pointwise steps (Q2), (Q3) commute with $F$, and they alone give $\log n$ (F4). The argument uses $\mathbb F_2$-linearity exactly once, in $D_a$.

### Proof of Lemma 2

Reduce the identity modulo $\pi$. $\mathbb Z[\zeta_8]/\pi\cong\mathbb F_2$, $i=\zeta_8^2\equiv1$, so $i^{q_j}\equiv1$, $a_j\equiv0$ for $j\notin J_0$ and $a_j\equiv1$ for $j\in J_0$. For the digit-$1$ statement reduce modulo $\pi^2$: $i^q-1\in(1-i)\mathbb Z[\zeta_8]$ and $v_\pi(1-i)=2$ (its norm to $\mathbb Q(i)$-level is $2$), so $i^{q_j}\equiv1\pmod{\pi^2}$ and the terms of $J_0$ contribute $a_j\bmod\pi^2$, whose $\pi$-digits are $1$ and $\bar a_j^{(1)}$. Signs: $1-(-1)^q=2q$ with $v_\pi(2)=4$. $\square$

### Proof of Proposition 3

$\pi^t\mid M$ and $\lvert N_{\mathbb Q(\zeta_8)/\mathbb Q}(\pi)\rvert=2$ give $\lvert N(M)\rvert\in2^t\mathbb Z\setminus0$, and $\lvert N(M)\rvert=\prod_\sigma\lvert\sigma(M)\rvert\le\max_\sigma\lvert\sigma(M)\rvert^4$ over the four embeddings, so $\max_\sigma\lvert\sigma(M)\rvert\ge2^{t/4}$. Evaluating the identity at $x=e_1$ and applying $\sigma$: $\sigma(M)=\sum_{j:e_1\in A_j}\sigma(a_j)\sigma(i)^{q_j(e_1)}$, at most $r$ terms of modulus $\le H$, so $\lvert\sigma(M)\rvert\le rH$. Hence $2^{t/4}\le rH$. $\square$

### Proof of Observation 4

From F1: within $O$ (an affine $3$-space with coordinates $y$) the weight-$1$ strings are $\{\lvert y\rvert\le1\}$ and $(-1)^{q(y)}=1$ exactly there. So $\mathbf 1_O+(-1)^q\mathbf 1_O=2\mathbf 1_E$ pointwise. $\square$

## (iv) Where it breaks

1. **The lowest digit sees the target only when $v_\pi(M)=0$.** Lemma 2 gives $r\ge\lceil n/2\rceil$ in that case, which already contains the optimal (pairing) decomposition; but Observation 4 shows that decompositions with $v_\pi(M)>0$ exist (F1's $W_4$, and every blocked decomposition built from it), whose lowest digits are syzygies. A complete digit proof must therefore handle carries of unbounded depth $t\le4\log_2(rH)$, and heights are not bounded a priori. Since W1 has proved $\chi(W_n)=\lceil n/2\rceil$ by an argument that needs no arithmetic, the carry induction is now of methodological interest only (it would be an arithmetic re-proof).

2. **No forced denominators for $W_n$.** Unlike $\delta_0$ (Theorem V$'$: denominators $\ge2^{\lceil n/2\rceil}$, so height–length trade-offs bite), $\mathbf 1_E$ has an optimal decomposition over $\mathbb Z$ with $M=1$ and height $1$. So height is not a lever here, and the "length $\times$ height$^{O(1)}\ge n$" shape anticipated in F8 degenerates to "length $\ge\lceil n/2\rceil$, period", which is W1's theorem.

3. **Task (3)** was not started.

## (v) Precise open lemmas (methodological; not needed for $W_n$)

**Open Lemma 1 (carry induction).** Let $\sum_ja_j\mathbf 1_{A_j}i^{q_j}=M\mathbf 1_E$ be normalised as in Lemma 2 with $t=v_\pi(M)\ge1$. Show directly from the $\pi$-adic digits (levels $0,\dots,t$, with the carry rules $\tfrac14$-digit $\times$ $\tfrac14$-digit $\to$ $\tfrac12$-digit as in note 13, and $1-(-1)^q=2q$) that $r\ge\lceil n/2\rceil$. A natural intermediate statement: every $\mathbb F_2$-syzygy $\sum_{j\in J}\mathbf 1_{A_j}=0$ among affine indicators is generated by the elementary ones $\mathbf 1_A+\mathbf 1_A=0$ and $\mathbf 1_A+\mathbf 1_{A+a}+\mathbf 1_{A+\langle a\rangle}=0$, and each elementary syzygy contributes to the next digit a function in $\operatorname{span}_{\mathbb F_2}\{1,\ell,q,\ell q\}\cdot\mathbf 1_{A'}$, which reduces the level-$(v+1)$ identity to an identity of the same type with a new $E$-independent part. Whether the syzygy module is generated by the elementary ones is itself unproved.

**Open Lemma 2 ($\mathbb F_2$ ranks of other targets).** The $D_a$ argument gives $\rho_2$ lower bounds for any $f$ for which $\rho_2(D_af)\ge\rho_2(f')$ with $f'$ a smaller copy; for $\mathbf 1_{\{\lvert x\rvert=2\}}$ (Dicke) the same overlap difficulty as W1's Open Lemma 2 appears.

## (vi) Verdict

- $\rho_2(\mathbf 1_{E_n})=\lceil n/2\rceil$ (**Proved**, Theorem 1): the $\mathbb F_2$ affine-subspace rank equals the stabilizer rank of $W_n$ exactly, by the mod-$2$ shadow of W1's projection–restriction induction.
- Digits: the lowest-digit identity reproduces $\lceil n/2\rceil$ for carry-free decompositions (Lemma 2) but is a syzygy for the F1-type decompositions (Observation 4); carry depth is bounded by $4\log_2(rH)$ (Proposition 3), and there is no forced denominator for $W_n$, so **the digit route cannot give a height–length theorem stronger than W1's exact result and would need the full carry induction (Open Lemma 1) to reproduce it**. Route stopped on coordinator instruction; task (3) not attempted.
- W1's Theorem 1 independently **verified** (below).

## (vii) Verification of W1's Theorem 1 (`01-restriction-linear.md`)

I re-derived each step; all are correct.

1. **(P1).** For a stabilizer state $s$ with Lagrangian $L_s$ and Hermitian Pauli $Q=W_q$: if $q\in L_s$ then $Qs=\pm s$ and exactly one of $\Pi_{\pm Q}s$ vanishes; if $q\notin L_s$ then $Q$ anticommutes with some stabilizer of $s$ and $\Pi_{\pm Q}s$ are both nonzero stabilizer states. So for $\psi=\sum_{j\le r}c_js_j$ and $q\in L_j$ there is $\epsilon$ with $\Pi_{\epsilon Q}\psi=\sum_{k\ne j}c_k\Pi_{\epsilon Q}s_k$, a sum of $\le r-1$ (multiples of) stabilizer states. Verified.
2. **(P2), (P3).** $\Pi_{\pm Z_i}s_j=s'_j\otimes\lvert\beta\rangle$ or $0$, so coordinate restriction does not increase $\chi$; the CNOT map $U(x)=(x_1,\dots,x_{m-1},x_m+\sum_{i<m}x_i)$ sends $e_i\mapsto(e_i,1)$ for $i<m$ and $e_m\mapsto(0,1)$, so $U\mathbf 1_{E_m}=g_{m-1}\otimes\lvert1\rangle$ and $\chi(\mathbf 1_{E_m})=\chi(g_{m-1})$; restriction to the odd-weight hyperplane kills $\delta_0$, giving $\chi(\mathbf 1_{E_m}+\gamma\delta_0)\ge\chi(g_{m-1})$. Verified.
3. **Lemma A.** If all $L_j=L_0$, each $s_j$ is a phase multiple of an $L_0$-basis vector, so $\lvert\operatorname{supp}_{L_0}\psi\rvert\le r$. Otherwise some $L_j\ne L_0$, both $n$-dimensional, so $L_j\setminus L_0\ne\emptyset$; take $q$ there and apply (P1): $r\ge1+\chi(\Pi_{\epsilon W_q}\psi)$. Verified (the minimum over $(a,b)\notin L_0$ and $\epsilon=\pm$ covers the chosen $q,\epsilon$).
4. **Lemma B.** With $(W_{(a,b)}\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$ and $a=(\bar a,1)$: $(Qg_n)(y,0)=i^{a\cdot b}(-1)^{b\cdot(y+\bar a,1)}g_n(y+\bar a,1)$, and $g_n(z,1)=[z=0]$ (only $e_n$ has last coordinate $1$), so $(Qg_n)(y,0)=\theta\delta_{\bar a}(y)$ with $\theta=i^{a\cdot b}(-1)^{b\cdot(\bar a,1)+b\cdot(\bar a,0)}=i^{a\cdot b}(-1)^{b_n}$, unimodular. Hence $(\Pi_{\epsilon Q}g_n)\lvert_{x_n=0}=\tfrac12(g_{n-1}+\epsilon\theta\delta_{\bar a})$. The three cases ($\bar a=0$: (P3); $\bar a=e_k$: restrict $x_k=0$; $\lvert\bar a\rvert\ge2$: restrict $x_p=0$ with $\bar a_p=1$, killing both $\bar a$ and $e_p$) each leave $g_{n-2}$. The reduction "WLOG $a_n=1$" is legitimate because coordinate permutations fix $g_n$ and conjugate $Q$. Verified for all $n\ge2$.
5. **Theorem 1.** $\operatorname{supp}_{L_Z}g_n=E_n\cup\{0\}$ has $n+1$ elements; every $(a,b)\notin L_Z$ has $a\ne0$; so $\chi(g_n)\ge\min(n+1,1+\chi(g_{n-2}))$, and with $\chi(g_0)=\chi(g_1)=1$ induction gives $\chi(g_n)\ge\lfloor n/2\rfloor+1$. Verified. **Upper bound, simplified:** $g_n=g_{n-2}\otimes\lvert00\rangle+\lvert0^{n-2}\rangle\otimes(\lvert10\rangle+\lvert01\rangle)$ and $\lvert10\rangle+\lvert01\rangle$ is a stabilizer state, so $\chi(g_n)\le\chi(g_{n-2})+1$ directly, giving $\chi(g_n)\le\lfloor n/2\rfloor+1$ without the block bookkeeping (I also checked W1's block count for all residues of $n$ mod $4$: it is correct). Hence $\chi(W_n)=\chi(g_{n-1})=\lceil n/2\rceil$.
6. **Consistency.** $n=2$: $\chi(g_2)\ge\min(3,2)=2$, and $g_2=\lvert00\rangle+\lvert10\rangle+\lvert01\rangle$ has support $3$, not a stabilizer state. $n=3$: $\chi(g_3)=2=\chi(W_4)$, matching F1. Theorem 1 of the present report is the exact mod-$2$ counterpart ($D_a\leftrightarrow\Pi_{\pm W_{(a,b)}}$, $\rho_2\leftrightarrow\chi$) and gives the same value, an independent sanity check of the mechanism.

**Gaps found: none.** One cosmetic point: Lemma A as stated takes the minimum over all $(a,b)\notin L_0$, which is what the proof of Theorem 1 uses; the restriction to Hermitian $W_{(a,b)}$ is automatic with the $i^{a\cdot b}$ convention.
