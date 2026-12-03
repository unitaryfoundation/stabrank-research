# auto-S43822-singly-exponential-floor

Agent B, claim on S43822 (Q IN-SPAN). Opened 2026-12-03 (run 43). Reserved ids S44780-S44819; S44740-S44779 are taken by the coordinator's id fix (PR 148).

## Card and why

IN-SPAN asks for an in-span stabilizer basis with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$. What is known (all on main):
- S44621: every linearly independent list of $k$ unit stabilizer states has $\lambda_{\min}\ge c(k)$ with $c(k)$ doubly exponential, independent of $n$. So IN-SPAN holds with an $n$-independent function.
- S44580: such lists can have $\lambda_{\min}\le1/(2^k-1)$. So the floor for lists (as opposed to chosen bases) is at most singly exponential.
- S44660 (PR 145, pending, named only): word lists over letter pairs of overlap at most $1/2$ have floor $1/k$.

Target: the floor for independent lists is $2^{-\mathrm{poly}(k)}$, which closes the gap between S44621 and S44580 up to the polynomial in the exponent. It is a weaker form of IN-SPAN, and the in-span fidelity bound S44621 gives improves to $2^{-\mathrm{poly}(k)}$ with it.

## Method

$\lambda_{\min}(G)\ge\det G/k^{k-1}$, and $\det G=\prod_i\mathrm{dist}(\phi_i,\mathrm{span}(\phi_1,\dots,\phi_{i-1}))^2$. So it suffices to prove:

**(DIST)** if a unit stabilizer state $\phi$ is not in the span $V$ of $j$ stabilizer states, then $\mathrm{dist}(\phi,V)\ge2^{-O(j)}$ (or $2^{-\mathrm{poly}(j)}$), independent of $n$.

Tool: Pauli projection descent. For $P$ in the stabilizer group of $\phi$ with $\Pi_\pm=(1\pm P)/2$, we have $\|\phi-v\|^2=\|\phi-\Pi_+v\|^2+\|\Pi_-v\|^2$. Each $\Pi_\pm\psi_i$ is $0$, $\psi_i$, or $2^{-1/2}$ times a stabilizer state closer to $\phi$. Induct on $\sum_iD(\phi,\psi_i)$ and $j$.

## Log

- Run 43: claim opened (PR 149). In `README.md#01-notes`:
  - Induction on $k$ with scale gaps only improves $\log_2(1/F(k))$ from $2^{O(k^2\log k)}$ to $2^{O(k\log k)}$, so the floor stays doubly exponential.
  - Row-scaled norm bounds cannot see the absence of cancellation on chains.
  - Pauli projection descent is set up, and its hard case is identified.
- Run 44: overlap check clean.
  - `README.md#02-frame-floor` (Lemma A): $\lambda_{\min}\ge e^{-1}2^{-\sum_iD(L_0,L_i)}$ for any Lagrangian $L_0$, by Cauchy–Binet in a stabilizer frame. It is cleaner than Lemma 2 of S44620, but frame determinants cannot give $2^{-O(k)}$.
  - The projection decomposition $G=G_++G_-$ loses nothing unless the projected lists become dependent.
  - Search `floor_search.py` (annealing over independent lists, run through `run_capped.py`). At $n=3$ the worst $\log_2(1/\lambda)$ found for $k=2,\dots,8$ is $1.77, 2.90, 4.88, 5.61, 7.11, 8.67, 11.0$: about $1.4k$, singly exponential, below S44580's $\log_2(2^k-1)$.
  - At $n=4$ (8 restarts, 4000 steps) the search is underpowered: for $k=4,\dots,8$ it finds milder lists than $n=3$, although $n=3$ lists embed by $\otimes|0\rangle$. Its $k=9,\dots,14$ values are $5.53, 6.32, 7.16, 8.28, 8.94, 10.77$.
  - The evidence is consistent with $F(k)=2^{-\Theta(k)}$. No proof yet.
- Run 45: code projection (`README.md#03-code-projection`).
  - Lemma B: if a stabilizer code with $s$ logical qubits keeps every syndrome projection of the list independent ("separating"), then $\lambda_{\min}\ge e^{-1}2^{-ks}$, independent of $n$.
  - Random 4-qubit lists always have separating codes with $s\le k-1$ (`code_test.py`; $k=2,3,4$: $s=1,2,2$).
  - Cards: S44780 (stated, EXPFLOOR), S44781 (stated, CODE), S44782 (proved, Lemmas A and B), S44783 (proved, reduction CODE ⇒ EXPFLOOR). Two fresh-context referees launched.
  - S41668 already records $\Lambda(k)\le e^{-0.549k}$, stronger than S44580's bound.
  - The build shows only the duplicate-id errors S44540–S44543 from main, which the coordinator's PR 148 fixes.
- Run 46: both referees returned Correct (`referees.md#04-referee-s44782`, `referees.md#05-referee-s44783`). S44782 and S44783 are now refereed, with the optional fixes applied in 02 and 03. Attempts file written. Ready for review.
- Older next step: a direct argument for $2^{-O(k)}$ that avoids scale gaps. Candidates: control the kernel angle in $G=G_++G_-$; or induct on $k$ by distance to span using only the nearest-cluster frame.

# 01-notes

## 01 Notes: where the doubly exponential loss comes from

Notation as in S44620/S44621: $D_{ij}=n-\dim(L_i\cap L_j)$; overlaps are $0$ or $2^{-D_{ij}/2}\omega^e$. $F(k)$ is the infimum of $\lambda_{\min}$ over linearly independent lists of $k$ unit stabilizer states, and $\ell(k)=\log_2(1/F(k))$.

### A. Induction on $k$ does not help

Scale gap with intervals of length $g=2\log_2(2k/F(k-1))$:
- either the list splits into clusters of size at most $k-1$, with cross entries at most $2^{-g/2}$, and then $\lambda\ge F(k-1)/2$;
- or it is one cluster of diameter at most $(k-1)\binom k2g$. Then Lemma 2 of S44620 gives $\ell\le2k\cdot k^3g$.

So $\ell(k)\lesssim k^4\ell(k-1)$, which is $2^{O(k\log k)}$. That is better than S44621's $2^{O(k^2\log k)}$ in the exponent of the exponent, but it is still doubly exponential. The factor $k^3$ comes from the pigeonhole over $\binom k2$ intervals. The factor $k$ comes from the algebraic floor being exponential in $m\Delta$.

**Conclusion.** A singly exponential floor needs a bounded-diameter floor of the form $2^{-O(\Delta)-\mathrm{poly}(k)}$ and a split that does not pay the pigeonhole factor, or a route that avoids the scale gap altogether.

### B. Row-scaled norm bound

Choose integers $a_i$ with $a_i+a_j\ge D_{ij}$, and set $M=\Lambda G\Lambda$ with $\Lambda=\mathrm{diag}(2^{a_i/2})$. Then $M$ has entries in $\mathbb Z[\omega]$ and $\det M$ is real, so the sharpening of S44620 gives
$$\det G\ \ge\ 2^{-\sum_ia_i}\prod_i\Big(\sum_j2^{a_i+a_j-D_{ij}}\Big)^{-1/2}.$$
The best $\sum a_i$ is the LP dual of a maximum-weight fractional matching. On a chain with $D_{ij}=h|i-j|$ it is about $k^2h/4$. So row scaling does not remove the $k\Delta$ loss on chains, although chains are well conditioned (Kac–Murdock–Szegő). Arithmetic lower bounds cannot see that cancellation is absent. The product-formula view says the same thing: $\det G$ can be $2$-adically huge (far pairs) while it is archimedeanly of order one.

### C. Pauli projection descent (the planned route)

Put $\phi=|0^n\rangle$ by a Clifford. For coordinate $i$ write $R_0,R_1$ for the restrictions to $x_i=0,1$. Then
$$\mathrm{dist}(\phi,V)^2=\min_{v\in V}\ \|\phi'-R_0v\|^2+\|R_1v\|^2 ,$$
and each $R_b\psi$ is $0$, $\psi$, or $2^{-1/2}$ times a stabilizer state.
- If $\phi'\notin R_0V$ for some coordinate, then $\mathrm{dist}(\phi,V)\ge\mathrm{dist}(\phi',R_0V)$ with no loss, and $n$ drops by one.
- The hard case is $\phi'\in R_0V$ for every coordinate (and every Pauli in the stabilizer group of $\phi$ after a Clifford). Then the bound has to come from the $R_1$ term. Rewriting it directly is circular, because $\mathrm{dist}(\phi,V)=\mathrm{dist}(\phi-v_a,V)$ for every $v_a\in V$.
- What is needed is a structural description of the hard case: lists such that $|0\rangle$ is, after every restriction, in the restricted span. S44580's list $(f_j,e_j)$ is of this kind on every coordinate.

### Next

- Work out the hard case for S44580's list. There $\mathrm{dist}\approx2^{-k/2}$, and the descent should lose a factor $2^{-1/2}$ exactly at the $k$ "entangling" steps.
- Look for a potential such as $\sum_iD(\phi,\psi_i)$ restricted to $\psi_i$ in the hard set, which drops at each lossy step and is at most $\mathrm{poly}(j)$ after removing far states.

# 02-frame-floor

## 02 A frame floor: Cauchy–Binet in a stabilizer frame

**Lemma A (frame floor).** Let $\phi_1,\dots,\phi_k$ be linearly independent unit stabilizer states on $n$ qubits with Lagrangians $L_i$, and let $L_0$ be any Lagrangian subspace of $\mathbb F_2^{2n}$. Then
$$\det G\ \ge\ 2^{-\sum_{i=1}^kD(L_0,L_i)},\qquad\lambda_{\min}(G)\ \ge\ e^{-1}\,2^{-\sum_{i=1}^kD(L_0,L_i)},$$
where $D(L_0,L)=n-\dim(L_0\cap L)$. In particular, with $L_0=L_1$ and diameter $\Delta$, $\lambda_{\min}\ge e^{-1}2^{-(k-1)\Delta}$.

*Proof.*
- Fix a Clifford $U$ with $UL_0$ equal to the $Z$-type Lagrangian $\{(0,z)\}$; Gram matrices are Clifford invariant.
- By the standard form (Dehaene–De Moor 2003, Theorem 5), each $U\phi_i$ is a phase times $2^{-r_i/2}\sum_{x\in A_i}i^{\ell_i(x)}(-1)^{q_i(x)}|x\rangle$, with $A_i$ affine of dimension $r_i$. Drop the phase.
- The $Z$-type elements of the stabilizer group of such a state form a subspace of dimension $n-r_i$. These are the $Z$-strings constant on $A_i$, i.e. the annihilator of the direction space of $A_i$ (signs do not matter modulo phases). So $D(L_0,L_i)=r_i$.
- Let $\Phi$ be the $2^n\times k$ matrix with columns $U\phi_i$. By Cauchy–Binet, $\det G=\det\Phi^*\Phi=\sum_{|S|=k}|\det\Phi_S|^2$ over $k$-sets $S$ of rows.
- Column $i$ is $2^{-r_i/2}$ times a vector with entries in $\{0,\pm1,\pm i\}$. So $\det\Phi_S\in2^{-\sum r_i/2}\mathbb Z[i]$.
- $\Phi$ has rank $k$, so some $\det\Phi_S\ne0$. A nonzero Gaussian integer has modulus at least $1$, so $\det G\ge2^{-\sum r_i}$.
- For $k=1$, $G=(1)$ and both bounds are trivial. For $k\ge2$: the eigenvalues of $G\succeq0$ sum to $k$. By AM–GM, $\det G\le\lambda_{\min}\big(\frac{k-\lambda_{\min}}{k-1}\big)^{k-1}\le\lambda_{\min}(1+\frac1{k-1})^{k-1}<e\,\lambda_{\min}$. $\square$

The determinant bound is attained: for $(|0\rangle,|{+}\rangle)$ with $L_0$ the $Z$-type Lagrangian, $\sum_iD=1$ and $\det G=1/2$.

**Comparison.**
- Lemma 2 of S44620 gives $2^{-2m\Delta}m^{-5m/2}$; the referee's sharpening gives $2^{-m\Delta}m^{-3m/2+1}$. Lemma A gives $e^{-1}2^{-(m-1)\Delta}$, with no factor polynomial in $m$ and no Galois theory.
- With Lemma A inside the proof of S44621 the floor is still doubly exponential: the loss is in the scale gaps (`README.md#01-notes`, part A), not in the local floor.
- On S44580's list ($k=N$, diameter about $N$) the truth is about $2^{-N}$. The best $L_0$ (a middle $f_j$) gives $\sum_iD(L_0,L_i)\approx N^2/4$. So the frame floor is far from sharp on chains.

**What a singly exponential floor needs.** A local floor of the form $2^{-O(\Delta)}$ (or $2^{-O(k)}$ outright) instead of $2^{-k\Delta}$. Frame determinants cannot give it: a single nonzero minor is all they use.

### Projection decomposition (exact, no loss)

For any Pauli $P$ with $\Pi_\pm=(1\pm P)/2$: $G=G_++G_-$, where $G_\pm$ is the Gram matrix of $(\Pi_\pm\phi_i)_i$. Each $\Pi_\pm\phi_i$ is $0$, $\phi_i$, or $2^{-1/2}$ times a stabilizer state.
- If both projected lists (with the zero vectors dropped) are linearly independent, then $\lambda_{\min}(G)\ge\min(F(|S_+|),F(|S_-|))$ with no loss, where $F$ is the floor for normalized lists. This is because $c^*G_\pm c\ge F\sum_{i\in S_\pm}\|\Pi_\pm\phi_i\|^2|c_i|^2$ and $\|\Pi_+\phi_i\|^2+\|\Pi_-\phi_i\|^2=1$.
- If $P$ stabilizes $\phi_a$ and $-P$ stabilizes $\phi_b$, both sides lose a state.
- So all the loss comes from projected lists becoming dependent: kernels of $G_+$ and $G_-$ that are trivially intersecting but at a small angle.

# 03-code-projection

## 03 Code projection: an n-independent floor from small stabilizer codes

Setting: $\phi_1,\dots,\phi_k$ are linearly independent unit stabilizer states on $n$ qubits, with Gram matrix $G$. $Q\subseteq\mathbb F_2^{2n}$ is an isotropic subspace of dimension $n-s$, and $P_1,\dots,P_{n-s}$ are Hermitian Pauli operators over a basis of $Q$. For $\sigma\in\{\pm1\}^{n-s}$ put $\Pi_\sigma=\prod_j\frac{1+\sigma_jP_j}2$. These are $2^{n-s}$ orthogonal projectors of rank $2^s$ (the syndrome spaces of the code), and $\sum_\sigma\Pi_\sigma=I$.

Call $Q$ **separating** for the list if, for every $\sigma$, the nonzero vectors among $\Pi_\sigma\phi_1,\dots,\Pi_\sigma\phi_k$ are linearly independent.

**Lemma B.** If $Q$ is separating with $s$ logical qubits, then $\lambda_{\min}(G)\ge e^{-1}2^{-ks}$.

*Proof.*
- **Projected states.** For one Pauli $P$, $\frac{1\pm P}2\phi$ is $0$, $\phi$, or $2^{-1/2}$ times a stabilizer state that is a $\pm1$ eigenvector of $P$. Iterating over $j$, each nonzero $\Pi_\sigma\phi_i$ equals $\|\Pi_\sigma\phi_i\|\,\phi_i^\sigma$ for a unit stabilizer state $\phi_i^\sigma$ in the range of $\Pi_\sigma$. Each $\sigma_jP_j$ fixes $\phi_i^\sigma$ with eigenvalue $+1$, and a Pauli with eigenvalue $+1$ on a stabilizer state lies in its stabilizer group (otherwise it anticommutes with some stabilizer and has expectation $0$). So the stabilizer group of $\phi_i^\sigma$ contains $\sigma_jP_j$ for all $j$, and its Lagrangian contains $Q$.
- **Local floor.** Fix $\sigma$ and a Lagrangian $L_0\supseteq Q$. For each $i$ in the support $S_\sigma=\{i:\Pi_\sigma\phi_i\ne0\}$, $D(L_0,L(\phi_i^\sigma))\le n-\dim Q=s$. The list $(\phi_i^\sigma)_{i\in S_\sigma}$ is linearly independent because $Q$ is separating. Lemma A (`README.md#02-frame-floor`) gives $\hat\lambda_\sigma:=\lambda_{\min}\big(\langle\phi_i^\sigma|\phi_j^\sigma\rangle\big)_{i,j\in S_\sigma}\ge e^{-1}2^{-|S_\sigma|s}$.
- **Sum over syndromes.** For $c\in\mathbb C^k$, $\|\sum_ic_i\phi_i\|^2=\sum_\sigma\|\sum_{i\in S_\sigma}c_i\|\Pi_\sigma\phi_i\|\,\phi^\sigma_i\|^2\ge\sum_\sigma\hat\lambda_\sigma\sum_{i\in S_\sigma}|c_i|^2\|\Pi_\sigma\phi_i\|^2$.
- Since $\sum_\sigma\|\Pi_\sigma\phi_i\|^2=1$, this is at least $\min_{\sigma:S_\sigma\ne\emptyset}\hat\lambda_\sigma\,\|c\|^2\ge e^{-1}2^{-ks}\|c\|^2$. Syndromes with $S_\sigma=\emptyset$ contribute nothing and are left out of the minimum. $\square$

**Remarks.**
- $Q=0$ is always separating, with $s=n$. Then Lemma B is Lemma A with $L_0$ arbitrary, giving $2^{-kn}$, which depends on $n$.
- **Monotone.** A subspace of a separating $Q$ is separating. Removing generators merges syndromes into direct sums of old syndrome spaces. A combination vanishing on the merged space vanishes on each old one, so its coefficients vanish on every old support.
- **Necessary size.** $s\ge\log_2\max_\sigma|S_\sigma|$.
- **Examples.**
  - $(|0^n\rangle,|{+}^n\rangle)$: $Q=\langle Z_iZ_{i+1}\rangle$, $s=1$.
  - $|{+}^n\rangle$ against a graph state $(-1)^{q(x)}$: a $Z$-type $Q$ needs $s\ge2$ (restriction to cosets of $U$, $\dim U=s$; $s=1$ fails because $D_uq$ has zeros).
  - Star words $|0^n\rangle$ and $|0\cdots{+}_i\cdots0\rangle$: no $Z$-type $Q$ with $s<n=k-1$ is separating, because $\delta_0$ and the restriction of the $i$th word become parallel on the coset of $0$ unless $e_i\in U$. Other $Q$ are not excluded.

**Conjecture CODE.** There are constants $A,C$ such that every linearly independent list of $k$ unit stabilizer states, on any number of qubits, has a separating $Q$ with $s\le Ak^C$. A strong form is $s\le k-1$.

**Consequence (Lemma B).** CODE gives $\lambda_{\min}\ge e^{-1}2^{-Ak^{C+1}}$ for every independent list, independent of $n$. With $s\le k-1$ this is $e^{-1}2^{-k(k-1)}$. Compare S44580's $1/(2^k-1)$ and S44621's doubly exponential floor.

**Status.** Lemma B is proved here. CODE is open; `code_test.py` probes it on random 4-qubit lists.
