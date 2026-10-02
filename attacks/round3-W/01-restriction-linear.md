# Route W1 (round 3): restriction with linearity — $\chi(W_n)=\lceil n/2\rceil$ exactly

Status legend: **Proved** / **Sketch** / **Conjecture** / **False**. Notation as in `00-brief.md`: $E_n=\{e_1,\dots,e_n\}\subset\mathbb F_2^n$, $W_n\propto\mathbf 1_{E_n}$, $g_n:=\mathbf 1_{E_n\cup\{0\}}$ on $\mathbb F_2^n$ (so $\chi(W_n)=\chi(g_{n-1})$ by F1), $\delta_p$ the point mass at $p$, $W_{(a,b)}=i^{a\cdot b}X^aZ^b$ the Weyl operators, $L_j$ the Lagrangian of the term $s_j$, $L_Z=\{(0,b)\}$ the Lagrangian of the computational basis. Unnormalised vectors throughout ($\chi$ is scale invariant). $\Pi_{\pm Q}:=\tfrac12(1\pm Q)$ for a Hermitian Pauli $Q$.

## (i) Target

Prove $\chi(W_n)\ge\chi(W_{n-c})+1$ for a constant $c$, using the coefficients (linearity) of the decomposition, since by F5 no linearity-blind argument can exceed $2\lceil\log_2n\rceil$.

## (ii) Main results

**Theorem 1 (Proved).** For all $n\ge0$, $\chi(g_n)\ge\min\big(n+1,\ \chi(g_{n-2})+1\big)$. Consequently
$$\chi(g_n)=\Big\lfloor\frac n2\Big\rfloor+1\qquad\text{and}\qquad \chi(W_n)=\Big\lceil\frac n2\Big\rceil\quad(n\ge1).$$
So $c^\ast=\lim\chi(W_n)/n=\tfrac12$, the blocked decomposition of F1 is optimal for every $n$, and $\chi(W_5)=\chi(W_6)=3$, $\chi(W_7)=\chi(W_8)=4$, etc. The constant in the target is $c=2$.

**Theorem 2 (Proved; weighted generalisation).** Let $\mathcal F_m$ be the set of vectors $\psi=\gamma\delta_0+\sum_{i\le m}\alpha_i\delta_{e_i}$ on $\mathbb F_2^m$ with all $\alpha_i\ne0$ and $\gamma\in\mathbb C$ arbitrary, together with their Clifford orbits (by F3 these are the states $(\gamma+\sum_{i\le m}\alpha_iP_i)\lvert s\rangle$ with $P_i$ commuting Paulis independent modulo $L_s$). Then $\chi(\psi)\ge\lceil m/2\rceil$ for every $\psi\in\mathcal F_m$, with equality attained by $W_m$. In particular $W_m$ is the *easiest* state of its weighted family.

**Lemma A (Proved; the general tool — "projection–separation").** Let $\psi$ be any vector, $L_0$ any Lagrangian. Then
$$\chi(\psi)\ \ge\ \min\Big(\ \lvert\operatorname{supp}_{L_0}\psi\rvert,\ \ 1+\min_{(a,b)\notin L_0,\ \epsilon=\pm}\chi\big(\Pi_{\epsilon W_{(a,b)}}\psi\big)\Big),$$
where $\operatorname{supp}_{L_0}\psi$ is the support of $\psi$ in the orthonormal stabilizer basis of $L_0$. This is linearity-aware: it uses $\Pi_Q\sum_jc_js_j=\sum_jc_j\Pi_Qs_j$ for Paulis $Q$ that are not diagonal in the basis $L_0$ (non-pointwise linear maps), which is false for nonlinear functions of the $s_j$. It fails on the F5 example precisely there.

**Lemma B (Proved; $W$ is "$X$-sparse").** For every Pauli $Q=W_{(a,b)}$ with $a\ne0$ and either sign $\epsilon$, $\chi(\Pi_{\epsilon Q}\,g_n)\ge\chi(g_{n-2})$. (For $Q$ with $a=0$ this is F4 and can be as bad as $\chi(g_{\lfloor n/2\rfloor})$; the point is that $X$-parts are cheap, $Z$-parts are expensive, and $L_Z$ is the only Lagrangian with no $X$-part.)

**Remark C (Proved; corrects F3).** The class $\{(\sum_i\alpha_iP_i)\lvert s\rangle\}$ *is* closed under every Pauli projection: if $Q\notin\pm L_s$, then with $R\in\operatorname{Stab}(s)$ anticommuting with $Q$, $\Pi_Q(\sum_i\alpha_iP_i)\lvert s\rangle=\big(\sum_{[P_i,Q]=0}\alpha_iP_i+\sum_{\{P_i,Q\}=0}\alpha_iP_iR\big)\Pi_Q\lvert s\rangle$, a single member of the class on the stabilizer state $\Pi_Q\lvert s\rangle$ (the new Paulis need no longer commute pairwise; coefficients can merge, $\alpha_i\pm\alpha_k$, when two of them become equal modulo the new Lagrangian). This is route (b) of the brief; the invariant that drops is $m$, and Lemma B is the statement that it drops by at most $2$ while a term is killed.

**Corollary D (Proved).** Conjecture H is not refuted by the $W$ family: $F(W_{2k})=\tfrac{9}{8k}$ with $\chi(W_{2k})=k$, so $\delta_k\le\tfrac{9}{8k}$ for $k\ge2$, consistent with $\delta_k=\Theta(1/k)$. In every orthonormal stabilizer basis $W_n$ has $\ge4n/9$ nonzero coefficients (F2) but stabilizer rank only $\lceil n/2\rceil$.

## (iii) Full proofs

### Preliminaries (all standard, Proved)

(P1) If $s$ is a stabilizer state and $Q$ a Hermitian Pauli, then $\Pi_{\pm Q}s$ is a stabilizer state or $0$; it is $0$ iff $Qs=\mp s$, i.e. iff the phase-space point $q$ of $Q$ lies in $L_s$ and the sign is the wrong one. For $q\in L_s$ exactly one of the two signs kills $s$. Hence for any decomposition $\psi=\sum_{j\le r}c_js_j$, any $j$, any $q\in L_j$: there is a sign $\epsilon$ with $\chi(\Pi_{\epsilon W_q}\psi)\le r-1$.

(P2) Restriction to a coordinate hyperplane $x_i=\beta$ (then dropping the coordinate) is $\Pi_{\pm Z_i}$ followed by discarding a product factor, so it does not increase $\chi$. Tensoring with a stabilizer state does not change $\chi$ (restrict back). Cliffords do not change $\chi$.

(P3) F1's reduction: $\chi(\mathbf 1_{E_m})=\chi(g_{m-1})$. Proof: restrict $\mathbf 1_{E_m}$ to the odd-weight hyperplane $H=\{\sum x_i=1\}\supseteq E_m$; the CNOT-Clifford $U:x\mapsto(x_1,\dots,x_{m-1},x_m+\sum_{i<m}x_i)$ maps $H$ to $\{x_m=1\}$ and $\mathbf 1_{E_m}\lvert_H$ to $g_{m-1}\otimes\lvert1\rangle$; by (P2) $\chi(g_{m-1})\le\chi(\mathbf 1_{E_m})$; conversely $\mathbf 1_{E_m}=U^{-1}(g_{m-1}\otimes\lvert1\rangle)$. Also, for any $\gamma$: $\chi(\mathbf 1_{E_m}+\gamma\delta_0)\ge\chi(g_{m-1})$ (the same restriction to $H$ kills $\delta_0$).

(P4) Action of Weyl operators on functions: $(W_{(a,b)}\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$.

### Proof of Lemma A

Let $\psi=\sum_{j\le r}c_js_j$ be optimal, $r=\chi(\psi)$. Either every $L_j$ equals $L_0$ — then each $s_j$ is (a multiple of) an element of the orthonormal basis of $L_0$, and $r\ge\lvert\operatorname{supp}_{L_0}\psi\rvert$ — or some $L_j\ne L_0$; then, $L_j$ being $n$-dimensional and $L_0$ Lagrangian, $L_j\not\subseteq L_0$, so pick $q=(a,b)\in L_j\setminus L_0$ and by (P1) a sign $\epsilon$ with $\chi(\Pi_{\epsilon W_q}\psi)\le r-1$. $\square$

### Proof of Lemma B

Let $Q=W_{(a,b)}$, $a\ne0$; by the $S_n$-symmetry of $g_n$ assume $a_n=1$, and write $a=(\bar a,1)$ with $\bar a\in\mathbb F_2^{n-1}$. Restrict $\Pi_{\epsilon Q}g_n=\tfrac12(g_n+\epsilon Qg_n)$ to $x_n=0$. For $x=(y,0)$: $g_n(y,0)=g_{n-1}(y)$ and, by (P4), $(Qg_n)(y,0)=i^{a\cdot b}(-1)^{b\cdot(y+\bar a,1)}g_n(y+\bar a,1)=\theta\,\delta_{\bar a}(y)$ with $\lvert\theta\rvert=1$, since $g_n(\cdot,1)=\delta_0$. Hence
$$\big(\Pi_{\epsilon Q}g_n\big)\big\lvert_{x_n=0}=\tfrac12\big(g_{n-1}+\epsilon\theta\,\delta_{\bar a}\big)=:\tfrac12\phi\qquad\text{on }\mathbb F_2^{n-1}.$$
By (P2) $\chi(\Pi_{\epsilon Q}g_n)\ge\chi(\phi)$, and $\chi(\phi)\ge\chi(g_{n-2})$ by cases:
- $\bar a=0$: $\phi=(1+\epsilon\theta)\delta_0+\mathbf 1_{E_{n-1}}$, and $\chi(\phi)\ge\chi(g_{n-2})$ by (P3).
- $\bar a=e_k$: $\phi=\delta_0+\sum_{i\ne k}\delta_{e_i}+(1+\epsilon\theta)\delta_{e_k}$; restrict to $x_k=0$ to get $g_{n-2}$.
- $\lvert\bar a\rvert\ge2$: pick $p$ with $\bar a_p=1$; restricting to $x_p=0$ kills $e_p$ and $\bar a$ and leaves $g_{n-2}$. $\square$

(Sanity check, $n=2$, $Q=X_1X_2$: $\Pi_+g_2=\tfrac12(\lvert00\rangle+\lvert11\rangle)+\lvert10\rangle+\lvert01\rangle$; restricted to $x_2=0$ it is $\tfrac12\lvert0\rangle+\lvert1\rangle=\tfrac12(g_1+\delta_{e_1})$, as the formula says with $\bar a=e_1$.)

### Proof of Theorem 1

Apply Lemma A with $L_0=L_Z$: $\operatorname{supp}_{L_Z}g_n=E_n\cup\{0\}$ has $n+1$ points; every $(a,b)\notin L_Z$ has $a\ne0$, so Lemma B bounds the second branch by $1+\chi(g_{n-2})$. Hence $\chi(g_n)\ge\min(n+1,\chi(g_{n-2})+1)$.

Induction with bases $\chi(g_0)=\chi(\delta_0)=1$, $\chi(g_1)=\chi(\lvert0\rangle+\lvert1\rangle)=1$: assuming $\chi(g_{n-2})\ge\lfloor(n-2)/2\rfloor+1=\lfloor n/2\rfloor$, we get $\chi(g_n)\ge\min(n+1,\lfloor n/2\rfloor+1)=\lfloor n/2\rfloor+1$. The matching upper bound is F1's blocking: $\chi(W_{n+1})\le\lceil(n+1)/2\rceil=\lfloor n/2\rfloor+1$ (explicitly: write $g_{n}=\mathbf 1_{\lvert y_{B_1}\rvert\le1}\mathbf 1_{y_{B_1^c}=0}+\sum_{k\ge2}\mathbf 1_{\lvert y_{B_k}\rvert=1}\mathbf 1_{y_{B_k^c}=0}$ with $\lvert B_1\rvert=3$ and the other blocks of size $4$ and one remainder block, using $\chi(g_3)=\chi(W_4)=2$, $\chi(W_4)=2$, $\chi(W_3)=2$, $\chi(W_2)=\chi(W_1)=1$; all residues mod $4$ give $\lfloor n/2\rfloor+1$). Finally $\chi(W_n)=\chi(g_{n-1})=\lfloor(n-1)/2\rfloor+1=\lceil n/2\rceil$. $\square$

Small values check against F1: $\chi(W_2)=1$, $\chi(W_3)=\chi(W_4)=2$. New: $\chi(W_5)=3$ (rank $2$ is impossible: with two terms, either both are computational basis states, or a projection $\Pi_{\epsilon Q}$ with $a\ne0$ leaves a single stabilizer state whose restriction to $x_n=0$ is $\tfrac12(g_3+\epsilon\theta\delta_{\bar a})$, a vector with support of size $3$, $4$ non-affine points $\{0,e_1,e_2,e_3\}$, or $5$ points — never a stabilizer state).

### Proof of Theorem 2

Same argument inside $\mathcal F_m$; write $\mu(m)=\min_{\mathcal F_m}\chi$. For $\psi=\gamma\delta_0+\sum_{i\le m}\alpha_i\delta_{e_i}$ and $Q=W_{(a,b)}$ with $a_m=1$, the computation of Lemma B gives $(\Pi_{\epsilon Q}\psi)\lvert_{x_m=0}=\tfrac12(\psi_{m-1}+\epsilon\theta\alpha_m\delta_{\bar a})$ with $\psi_{m-1}=\gamma\delta_0+\sum_{i<m}\alpha_i\delta_{e_i}\in\mathcal F_{m-1}$. If $\bar a=0$ this is in $\mathcal F_{m-1}$ (a new $\gamma$); if $\bar a=e_k$, restrict to $x_k=0$ (the coefficient at $e_k$ may have cancelled, which is why we restrict) to land in $\mathcal F_{m-2}$; if $\lvert\bar a\rvert\ge2$, restrict to $x_p=0$, $\bar a_p=1$, to land in $\mathcal F_{m-2}$. Since $\mathcal F_{m-1}\to\mathcal F_{m-2}$ by restriction $x_{m-1}=0$, in all cases $\chi(\Pi_{\epsilon Q}\psi)\ge\mu(m-2)$. Lemma A with $L_0=L_Z$ (support $\ge m$) gives $\mu(m)\ge\min(m,\mu(m-2)+1)$. With $\mu(1)=1$ and $\mu(2)=1$ (e.g. $\delta_{e_1}+\delta_{e_2}$) this yields $\mu(m)\ge\lceil m/2\rceil$, attained by $W_m$. Clifford orbits: rank is Clifford invariant. $\square$

### Proof of Remark C

$\Pi_Q P_i\lvert s\rangle=P_i\Pi_{\pm Q}\lvert s\rangle$ with the sign $+$ if $[P_i,Q]=0$ and $-$ if they anticommute. If $Q\notin\pm L_s$, choose $R\in\operatorname{Stab}(s)$ with $\{R,Q\}=0$ (exists because $L_s^\perp=L_s$); then $\Pi_{-Q}\lvert s\rangle=\Pi_{-Q}R\lvert s\rangle=R\,\Pi_{Q}\lvert s\rangle$. Substitute. $\square$

### Why this does not contradict F5 (Rule 3 check)

F5 exhibits $\mathbf 1_E=F\big([x_{S_j}=0],[x_{S'_j}=0]\big)_j$ with $2\lceil\log_2n\rceil$ stabilizer functions. In the proof above the only step that fails for such a nonlinear $F$ is (P1) applied through Lemma A: $\Pi_Q$ with $a\ne0$ is not a pointwise operation, so $\Pi_QF(s_1,\dots)$ is not $F(\Pi_Qs_1,\dots)$ and no term is "killed". Every pointwise step (restrictions to $x_i=\beta$, the odd-weight hyperplane) *would* commute with $F$; these alone are the $Z$-type projections and give only $\log n$ (F4). So the argument uses linearity exactly once, in the $X$-part projections, and that is where all of the gain is. Consistently with the barrier, the linearity-blind sub-argument (restrict only) never kills a generic term.

## (iv) Where it breaks (scope of the tool)

1. **What was needed.** Two ingredients: (a) Lemma A, which is completely general; (b) Lemma B, the "$X$-sparsity" of the target: for every $Q$ outside one fixed Lagrangian $L_0$, $\Pi_{\pm Q}\psi$ still contains a copy of the target two sizes down. For $g_n$ this holds because $Qg_n$ is a translate of $g_n$ (up to signs) and the translate meets each hyperplane $x_i=0$ in *one* point, which a further coordinate restriction removes. This is a property of weight-$1$ supports (and their Clifford orbits); it is not a property of Dicke states $D^n_k$, $k\ge2$, where $S\cap(S+a)$ is large for $\lvert a\rvert$ even, nor of $\lvert T\rangle^{\otimes n}$.

2. **Per-step gain is one term.** Lemma A kills one term per projection, so the method is capped at $\chi\le n/c$-type (linear) bounds, in line with the coordinator's expectation that $\Omega(n)$ is the natural ceiling of restriction arguments. For super-linear bounds on other targets one needs to kill many terms per projection (round-2 Proposition E dichotomy) — Lemma A does not do this.

3. **For $\lvert T\rangle^{\otimes n}$ with $L_0=L_Z$.** Lemma A applies verbatim; the analogue of Lemma B would be "$\chi(\Pi_{\pm W_{(a,b)}}T^{\otimes n})\ge\chi(T^{\otimes(n-c)})$ for all $a\ne0$". For $\lvert a\rvert=O(1)$ this is true (product structure), for large $\lvert a\rvert$ one gets $\tfrac12e(\lvert x\rvert/8)\big(1+\epsilon\theta\,e(-\lvert x\wedge a\rvert/4)\big)$, a $T$-state modulated by a function of $\lvert x\wedge a\rvert\bmod4$, and no comparison with $T^{\otimes(n-c)}$ is known. This is exactly the MT/PSV obstruction (Lagrangians with no low-weight elements) in a different guise; even if resolved it would only reproduce MT's $\Omega(n)$.

## (v) Precise open lemmas (none needed for $W_n$; these are the natural next questions)

**Open Lemma 1 (generic weights).** Is $\chi(\sum_{i\le m}\alpha_i\delta_{e_i})=m$ for generic $\alpha$? Theorem 2 gives $\ge\lceil m/2\rceil$; on $m=3$ qubits only finitely many ratio classes $(\alpha_1:\alpha_2:\alpha_3)$ admit rank $2$ (the span of two stabilizer states on a $2$-plane meets the hyperplane "zero at the fourth point" in a line), so generically $\chi=3$ there. A proof for all $m$ would need a version of Lemma B that tracks which coefficient ratios are in $\{\pm1,\pm i\}$-type classes.

**Open Lemma 2 (Dicke states).** For $D^n_2=\sum_{\lvert x\rvert=2}\delta_x$: is $\chi(\Pi_{\pm W_{(a,b)}}D^n_2)\ge\chi(D^{n-c}_2)$ for all $a\ne0$? If so, Lemma A gives $\chi(D^n_2)\ge\min(\binom n2,\chi(D^{n-c}_2)+1)=\Omega(n)$. The difficulty: $D^n_2$ and its translate by $a$ overlap in $\{x:\lvert x\rvert=2,\lvert x\wedge a\rvert=\lvert a\rvert/2\}$, which for $\lvert a\rvert=2$ has size $\Theta(n)$.

**Open Lemma 3 (many terms per step).** Find targets/families for which some $\Pi_{\pm Q}$ kills $\Omega(r)$ terms of every $r$-term decomposition while $\chi(\Pi_{\pm Q}\psi)\ge\chi(\text{target } O(1)\text{ sizes down})$; this is what a super-linear version of Lemma A would need.

## (vi) Verdict

**Solved.** $\chi(W_n)=\lceil n/2\rceil$ for all $n\ge1$ (Theorem 1, Proved), so $c^\ast=1/2$, the F1 blocking decomposition is optimal, and the necessary condition of Conjecture H is satisfied by the $W$ family ($\delta_k\le 9/(8k)$, $k\ge2$). The proof is a two-line induction once one uses Pauli projections with nonzero $X$-part instead of computational-basis restrictions: every Lagrangian other than $L_Z$ contains such a Pauli (Lemma A), and every such projection of $g_n$ still contains $g_{n-2}$ (Lemma B), so each step kills a term at a cost of two qubits. Route (b) of the brief (the Pauli-sum class, with the invariant $m$) is the right frame; route (a) restricted to computational-basis hyperplanes is exactly the $Z$-type special case and is insufficient on its own; route (c) is unnecessary. The same argument gives $\chi\ge\lceil m/2\rceil$ for every weighted $W$-type state $\gamma\delta_0+\sum_i\alpha_i\delta_{e_i}$ and its Clifford orbit (Theorem 2). Recommendation for W4: the exact values $3,3,4$ for $n=5,6,7$ are now predicted; numerics can serve as an independent check of Lemma B (rank-$2$ impossibility for $n=5$).
