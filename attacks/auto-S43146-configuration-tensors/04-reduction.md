# 04 Proofs for S43147 (configuration bound) and S43148 (S43146 implies S43105)

## 0. Conventions

**Spectral points.** Spectral points, $E_{ab}$ and $d_\phi$ are as in [[S41561]], on $\{A,B,C\}$, and $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$. The standard facts F1 to F4 are those of `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 0:
- invariance under invertible local maps and nonzero scalars;
- $\phi=1$ on nonzero product vectors;
- subadditivity $\phi(U+V)\le\phi(U)+\phi(V)$;
- F1: $t_A\in[0,1]$;
- F2: $\phi(E^{(m)}_{BC})=m^{t_A}$;
- F3: additivity over independent supports;
- F4: degeneration at first order.

**Degeneration.** A tensor $W$ is a *degeneration* of $V$ if there are $e\ge0$ and tensors $W_1,\dots,W_e$ with $W+\sum_{j=1}^e\epsilon^jW_j\le V$ (a restriction) for every $\epsilon\ne0$.

**F4'.** If $W$ is a degeneration of $V$, then $\phi(W)\le\phi(V)$.

Proof (F4 at degree $e$):
- Expand $(W+\sum_j\epsilon^jW_j)^{\otimes N}=\sum_{i=0}^{Ne}\epsilon^iR_i$, with $R_0=W^{\otimes N}$.
- For distinct nonzero $\epsilon_0,\dots,\epsilon_{Ne}$, the Vandermonde system gives $\lambda_l$ with $\sum_l\lambda_l\epsilon_l^i=\delta_{i0}$ for $0\le i\le Ne$. So $W^{\otimes N}=\sum_l\lambda_l(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$.
- Each summand is a nonzero multiple of a restriction of $V^{\otimes N}$, or zero.
- Subadditivity and multiplicativity give $\phi(W)^N\le(Ne+1)\phi(V)^N$. Take $N$-th roots and let $N\to\infty$. $\square$

**The configuration map.** For $b\ge1$, a nonempty set $G$ of $b$-qubit Pauli operators $P_g$, pairwise not proportional, and $\psi\in(\mathbb C^2)^{\otimes b}$, put
$$\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C,\qquad V_A=(\mathbb C^2)^{\otimes b},\ V_B=V_C=\mathbb C^G.$$
It is linear in $\psi$.

## 1. S43147: the configuration bound

**Theorem.** Let $\psi\ne0$ and let $W$ be a degeneration of $\Lambda_G\psi$. For every spectral point $\phi$ and every $m\ge1$,
$$\log_2\chi(\psi^{\otimes m})\ \ge\ m\big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\big).$$

Proof. Put $n=bm$, and let $G^m$ be the set of the $n$-qubit Paulis $P_{g_1}\otimes\dots\otimes P_{g_m}$, which are pairwise not proportional. Write $\Lambda=\Lambda_{G^m}$.

*(i) Powers.* Under the natural identifications $V_A=((\mathbb C^2)^{\otimes b})^{\otimes m}$ and $\mathbb C^{G^m}=(\mathbb C^G)^{\otimes m}$, $\Lambda(\psi^{\otimes m})=(\Lambda_G\psi)^{\otimes m}$. Multiplicativity and F4' give $\phi(\Lambda\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$.

*(ii) Stabilizer states.* Let $s$ be an $n$-qubit stabilizer state with stabilizer group $\mathcal S$.
- **Parallel or orthogonal.** For Paulis $P,Q$ put $R=P^\dagger Q$. If $R$ commutes with every element of $\mathcal S$, then $Rs$ is stabilized by $\mathcal S$, so $Qs\propto Ps$. Otherwise some $M\in\mathcal S$ anticommutes with $R$, and $\langle s|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle=0$, so $\langle Ps|Qs\rangle=0$.
- **Classes.** So $G^m$ splits into classes $x$, of sizes $m_x$, with orthonormal vectors $e_x$ and unit scalars $c_g$ such that $P_gs=c_ge_x$ for $g\in x$. Orthonormality in $\mathbb C^{2^n}$ bounds the number of classes by $2^n$.
- **Value.** $\Lambda s=\sum_xe_x\otimes\sum_{g\in x}c_g|g\rangle|g\rangle$. The summands have independent supports at $A$, $B$ and $C$. The summand of $x$ becomes $e_x\otimes E^{(m_x)}_{BC}$ under the invertible diagonal map $|g\rangle\mapsto c_g^{-1}|g\rangle$ at $B$. By F3 and F2, $\phi(\Lambda s)=\sum_xm_x^{t_A}$.
- **Bound.** Since $\sum_xm_x=|G|^m$ and $t\mapsto m^t$ is concave for $t_A\in[0,1]$ (F1), the sum is at most $2^{n(1-t_A)}|G|^{mt_A}$.

*(iii) Decomposition.* Let $r=\chi(\psi^{\otimes m})$ and $\psi^{\otimes m}=\sum_{i\le r}c_is_i$ with $c_i\ne0$. By linearity, subadditivity, scale invariance and (ii),
$$\phi(\Lambda\psi^{\otimes m})\le\sum_i\phi(\Lambda s_i)\le r\,2^{n(1-t_A)}|G|^{mt_A}.$$
With (i): $\phi(W)^m\le r\,2^{bm(1-t_A)}|G|^{mt_A}$. Take $\log_2$. $\square$

## 2. S43148: a positive answer to S43146 gives $c_T\ge121/1728>7/100$

Write $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$. Its value is $V_A=\mathbb C^{4^P}$, and it is the tensor of $2^P\times2^Q$ by $2^Q\times2^P$ matrix multiplication up to naming.

**Theorem.** Suppose there are integers $P\ge1$, $Q\ge0$ and a set $G$ of pairwise non-proportional $2P$-qubit Pauli operators such that:
1. $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$;
2. $32\log_2|G|\le32Q+37P$.

Then $c_T\ge\frac{121}{1728}>\frac7{100}$, and $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every $n\ge1$.

Proof.
- **The value of the target.** By multiplicativity and the definition of $d_\phi$, $\phi(M_{P,Q})=2^{P(t_B+t_C)+Qt_A}$.
- **Apply S43147.** Take $b=2P$, $\psi=|T\rangle^{\otimes2P}$ and $W=M_{P,Q}$. For every $m\ge1$,
$$\tfrac1{2Pm}\log_2\chi(|T\rangle^{\otimes2Pm})\ \ge\ \tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1+\frac{Q-\log_2|G|}{2P}.$$
- **The constant.** Condition 2 gives $c\ge1-\frac{37}{64}=\frac{27}{64}$. Since $t_A\ge0$ (F1), the right side is at least $\frac12(k\,t_A+t_B+t_C)-1$ with $k=\frac{27}{32}\in(\frac12,1]$.
- **The spectral point.** Take $\phi$ from [[S43101]] at this $k$:
$$\tfrac1{2Pm}\log_2\chi(|T\rangle^{\otimes2Pm})\ \ge\ \tfrac12\Big(1+\tfrac{27}{32}+\tfrac8{27}\Big)-1=\tfrac{1849}{1728}-1=\tfrac{121}{1728}.$$
- **The exponent.** $c_T=\lim_n\frac1n\log_2\chi(|T\rangle^{\otimes n})$ exists and equals the infimum ([[S0300]]). So the limit along $n=2Pm$ gives $c_T\ge\frac{121}{1728}$, and the infimum gives the bound for every $n$.
- **Comparison.** $121\cdot100=12100>12096=7\cdot1728$. $\square$

**Remarks.**
1. Condition 1 forces $|G|\ge2^{P+Q}$ (the $B$ flattening of $M_{P,Q}$), so condition 2 can hold only with $c\le\frac12$. Under the claimed exact exponent $\omega(1,k',1)=1+k'+\frac1{4k'}$ (S43101 with its matching upper bound), $|G|\ge\underline R(M_{P,Q})\ge2^{P+Q+P^2/(4Q)}$. Condition 2 then needs $Q/P\ge\frac85$ (`03-matmul-targets.md`).
2. The constant $\frac{37}{64}$ is chosen so that $k=2\cdot\frac{27}{64}$ lands at $0.07$. The route itself gives the rate $c-\frac12+\frac1{16c}$ for any $c\in(\frac14,\frac12]$ (`02` §1).
3. Only S43101 is imported, as in [[S43103]]. Nothing in the proof uses the upper-bound half of VW26.

**Remark (S43147).** $\mathcal L_n$ of [[S43102]] is the case $b=1$, $G=\{I,X,Z\}$, with $W$ the semidirect sum of Lemma 2 there. The theorem is that proof with $G$ in place of $\{I,X,Z\}$, Paulis on blocks, and degenerations of any degree.
