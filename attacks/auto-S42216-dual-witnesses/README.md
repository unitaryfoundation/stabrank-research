# auto-S42216-dual-witnesses

## Claim

[[S42216]] (Conj EXT_lin: rank at most $n^{2+\epsilon}$ on $n$ qubits implies $\xi\le2^{\theta'n}\|v\|^2$ with $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)\approx0.228$). It is one hop from the goal [[S41800]] through [[S42217]]. Agent B, run 96, 2026-12-07. Reserved ids: S46660-S46699. The other open blocks:
- PR 190: S46380-S46419;
- PR 196: S46620-S46659.

No open PR claims S42216.

## Why this card, and the method

The target is weak: a constant-factor gain in the exponent over the trivial $\xi\le2^n$, at rank $n^{2+\epsilon}$. Every earlier attempt was an induction on $n$ or a frame or re-basis argument, and those are barred:
- padding removes heavy Paulis ([[S44420]], [[S44421]]);
- the chain lists ([[S43740]], [[S43741]]) defeat cluster inductions;
- splitting without a Gram-type leaf is impossible ([[S46581]]).

This run tries methods that do not split the list:
1. **Dual witnesses.** $\xi(v)=\max\{|\langle w|v\rangle|^2:|\langle w|s\rangle|\le1\ \forall s\}$. A large extent at rank $k$ needs a witness $w$ that is flat on all stabilizer states but correlates strongly with a vector in a $k$-dimensional stabilizer span. Can counting (there are $2^{n^2/2+O(n)}$ stabilizer states, $k=n^{2+\epsilon}$ of them in the list) or restriction to random stabilizer codes bound such $w$ in the linear-exponent regime?
2. **Code restriction.** Restrict to a random stabilizer code of dimension $2^{\alpha n}$, or project the list onto one. Low-rank spans meet such codes in few dimensions; does the extent in the code control the extent?
3. **Obstruction.** Is there a list of $n^{2+\epsilon}$ stabilizer states whose span contains a vector of extent $2^{\theta n}$? That would refute EXT_lin. Natural candidates: projections of $T^{\otimes m}$, and capture-optimal spans.

Prior routes not to repeat:
- induction on $n$ with heavy Paulis ([[S44421]]);
- the ill-conditioned cluster and partner frames ([[S43740]], [[S43741]]);
- the frame conjecture route ([[S43742]]);
- syndrome splitting with a qubit count;
- S2301 block elimination.

## Log

- 2026-12-07 run 96: claimed (draft PR). Attack agent dispatched.
- 2026-12-07 agent `01-agent-dual`: EXT_lin not settled. Carded:
  - [[S46660]] (merge frames), deprecated after referee 02 (Wrong at non-integer $\tau$) and replaced by [[S46663]] (integer $\tau$), refereed by 05 (Correct with fixes);
  - [[S46661]], a barrier for code restriction, refereed by 03 (Correct);
  - [[S46662]], flat witnesses $\|w\|^2\le(2^n+2)/3$, refereed by 04 (Correct; folklore, likely Liu and Winter).

  The agent's Proposition 4, the anatomy of a counterexample, is in the Description of S46663.
- Open: a counterexample needs a long greedy merge chain of entangled Lagrangians, with a core of codimension $\Omega(n)$. Inside a merged class a new idea is needed: a re-basis along the chain, or thickening.

# 01-agent-dual

## Agent dual: dual witnesses for EXT_lin (S42216)

### Goal

Target: [[S42216]] (EXT_lin). There are $\epsilon>0$ and $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)$ with $\xi(v)\le2^{\theta'n}\|v\|^2$ whenever $\chi(v)\le n^{2+\epsilon}$, for large $n$. Methods from the brief: A dual witnesses, B code restriction, C obstruction. No proof of EXT_lin is claimed. What is proved here:
- Theorem 2: a qubit-aware, per-class form of the Lagrangian merge of [[S45180]], which gives EXT_lin on lists with short merge chains, a class that contains generic lists and does not depend on the number of Lagrangians.
- Proposition 1: flat witnesses have $\|w\|^2\le(2^n+2)/3$ (3-design moments), so $\xi\le\frac{2^n+2}3\|v\|^2$ always.
- Proposition 3 (barrier for B): restriction to random stabilizer codes of codimension $c$ loses a factor $2^c$, up to the factor $(1-2^{c-n})^2$, on every stabilizer state (referee 03 fix), so it reduces EXT_lin only to a stronger EXT statement on fewer qubits; random codes of positive codimension contain on average fewer than $k2^{-c-cn+c(c-1)/2}$ of the list states.
- Proposition 4: anatomy of a counterexample (what a span with extent $2^{cn}$ at rank $k$ must look like).

### Setting

- $D=2^n$. $\mathrm{Stab}_n$ = unit stabilizer states. $\xi(v)=\min\{(\sum|c_i|)^2:v=\sum c_is_i\}$ ([[S2301]]); $\sqrt{\xi}$ is a norm (a gauge of the absolutely convex hull of $\mathrm{Stab}_n$).
- Flat set $\mathcal W_n=\{w:|\langle s|w\rangle|\le1\ \forall s\in\mathrm{Stab}_n\}$. By norm duality $\xi(v)=\max_{w\in\mathcal W_n}|\langle w|v\rangle|^2$.
- For a subspace $V$: $\xi_V=\sup\{\xi(v):v\in V,\|v\|=1\}=\max_{w\in\mathcal W_n}\|P_Vw\|^2$ (because $\sup_{v}|\langle w|v\rangle|=\|P_Vw\|$ over unit $v\in V$, and the two suprema commute).
- $M(k,n)=\sup\{\xi(v)/\|v\|^2:v\ne0\text{ on }n\text{ qubits},\ \chi(v)\le k\}$. EXT_lin says $M(\lfloor n^{2+\epsilon}\rfloor,n)\le2^{\theta'n}$ for large $n$.
- Symplectic picture. $L_s\subset\mathbb F_2^{2n}$ = stabilizer group of $s$ modulo phases (a Lagrangian, [[S44620]]). For isotropic $K$, a *sector* of $K$ is a joint eigenspace of Hermitian Pauli representatives of a basis of $K$ (dimension $2^{n-\dim K}$); $\mathrm{codim}\,K:=n-\dim K$. For isotropic $K_1,K_2$, $a(K_1,K_2)$ is the rank of the commutation pairing $K_1\times K_2\to\mathbb F_2$. For Lagrangians $a(S,T)=d(S,T):=n-\dim(S\cap T)$, and $|\langle s|t\rangle|\in\{0,2^{-d(L_s,L_t)/2}\}$.
- Frame inequality ([[S1710]]): if $V\subseteq\mathrm{span}\,U$ with $U$ unit stabilizer states and Gram floor $\lambda>0$, then $\xi_V\le|U|/\lambda$.
- Known regime ([[S2301]](3)): $\log_2\xi\le12\sqrt{k\log_2(2k)}$, so the trivial bound $2^n$ and S2301 cross at $k\log_2(2k)\approx n^2/144$. EXT_lin is a statement strictly beyond both.

### Results

**Proposition 1 (flat witnesses are short).** For $n\ge1$, every $w\in\mathcal W_n$ has $\|w\|^2\le(D+2)/3$. Equivalently every unit $\psi$ has stabilizer fidelity $F(\psi)\ge3/(D+2)$, and every $v$ has $\xi(v)\le\frac{D+2}3\|v\|^2$. Moreover $\xi_V\le\max\{\|P_Vw\|^2:w\in\mathcal W_n,\ \|w\|^2\ge\xi_V\}$, so EXT_lin concerns only witnesses with $2^{\theta'n}<\|w\|^2\le(D+2)/3$. (Probably folklore; not found in the ledger's extent index.) NORM-BASED.

**Lemma (sector overlaps; restated from [[S45180]], proof included).** For isotropic $K_1,K_2$ and sectors $\Pi_1,\Pi_2$ of them, $\|\Pi_1\Pi_2\|^2\in\{0,2^{-a}\}$ with $a=a(K_1,K_2)$, and $\dim(K_1+K_2)\le n+a$.

**Theorem 2 (qubit-aware merge frames).** Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits, $V$ their span, and $\tau$ an integer with $\tau\ge3\log_2k+2$ (referee 02 fix: for non-integer $\tau$ the greedy bound below fails). Call a partition $\mathcal Q$ of the set of distinct Lagrangians $\{L_{s_i}\}$ *admissible* if $a(K_Q,K_{Q'})\ge\tau$ for all distinct classes, where $K_Q=\bigcap_{S\in Q}S$. For every admissible partition:
1. $V\subseteq\mathrm{span}\,U$ for unit stabilizer states $U$ with $|U|\le\sum_Qs_Q2^{c_Q}\le k\,2^{c_{\max}}$, where $c_Q=\mathrm{codim}\,K_Q\le n$, $s_Q\le$ the number of list states in class $Q$, $c_{\max}=\max_Qc_Q$;
2. every eigenvalue of the Gram matrix of $U$ lies in $[\frac12,\frac32]$; hence $\xi_V\le2k\,2^{c_{\max}}$.

Admissible partitions exist: greedy merging of classes with $a<\tau$, from singletons, ends in one whose classes satisfy $c_Q\le\min(n,(m_Q-1)(\tau-1))$, $m_Q$ the number of Lagrangians in $Q$. The one-class partition is always admissible, with $c=\mathrm{codim}\bigcap_iL_{s_i}$.

**Corollary 2a (EXT_lin on short merge chains).** Fix $\theta'>0$. Let $\tau_k=\lceil3\log_2k\rceil+2$. If the list has an admissible partition (at $\tau_k$) with $c_{\max}\le\theta'n-\log_2(2k)$, then $\xi_V\le2^{\theta'n}$. In particular this holds when greedy merging at $\tau_k$ ends with every class of at most $1+(\theta'n-\log_2(2k))/(\tau_k-1)$ Lagrangians. For $k\le n^{2+\epsilon}$ that is about $\theta'n/(3(2+\epsilon)\log_2n)$ Lagrangians per class, with no bound on the total number $L$ of Lagrangians (compare [[S45180]], whose bound is $k(16L^2k^2)^{L-1}$). The class contains:
- lists whose distinct Lagrangians are pairwise at distance $d\ge\tau_k$ (all classes singletons, $\xi_V\le2k$), which includes $k$ independent uniform stabilizer states with probability at least $1-\frac{k^2}22^{-j(j-1)/2}$ (referee 05 fix), $j=n-\tau_k+1$ (Proof of 2a; this tends to 1 for $k\le n^3$);
- lists whose Lagrangians share a common isotropic core of codimension at most $\theta'n-\log_2(2k)$.

**Proposition 3 (code restriction loses the codimension).** Let $1\le c<n$ and let $C$ be a uniformly random code of codimension $c$ (uniform isotropic $K$ of dimension $c$, uniform signs), $\Pi_C$ its projector.
1. $\mathbb E\,\Pi_C=2^{-c}I$, so $v=2^c\,\mathbb E\,\Pi_Cv$, and for every $v$: $\sqrt{\xi(v)}\le2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}$, hence $M(k,n)\le2^cM(k,n-c)$.
2. For every stabilizer state $v$: $2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}\ge2^{c/2}(1-2^{c-n})$, while $\sqrt{\xi(v)}=1$. So the averaging inequality loses a factor at least $2^c(1-2^{c-n})^2$ in $\xi$ on every stabilizer state, even with every restricted extent known exactly.
3. For a list $s_1,\dots,s_k$: $\mathbb E\,\#\{i:s_i\in C\}=k\,2^{-c}\prod_{j=0}^{c-1}(2^{n-j}+1)^{-1}$.
4. Consequently B gives EXT_lin at $(k,n)$ only from $M(k,n-c)\le2^{\theta'n-c}$, an extent bound on $n'=n-c$ qubits at the same rank with the smaller exponent $(\theta'n-c)/n'<\theta'$: a stronger statement.

**Proposition 4 (anatomy of a counterexample).** Suppose $v\in V=\mathrm{span}\{s_1,\dots,s_k\}$ has $\xi(v)>2^{cn}\|v\|^2$ with $c>0$. Then:
1. $k\log_2(2k)>c^2n^2/144$ ([[S2301]](3));
2. every admissible partition at $\tau_k$ has a class with $c_Q>cn-\log_2(2k)$; greedy merging produces a class of more than $1+(cn-\log_2(2k))/(\tau_k-1)$ Lagrangians, whose common core has codimension above $cn-\log_2(2k)$ (Theorem 2);
3. for every partition of $[n]$ into blocks of at most $\ell$ qubits, $W_0=\max_iW(s_i)$ (block entanglement of [[S43900]]) satisfies $2W_0+4X Y+1\ge cn$, with $X,Y$ as in [[S44180]] at $W=W_0$; at fixed $\ell$ and $k\le n^3$ this is $W_0\ge cn/2-O(4^\ell\log^2n)$;
4. one may assume no Pauli fixes a constant fraction of the list ([[S44421]]).

### Proofs

#### P1. Proposition 1

The uniform distribution on $\mathrm{Stab}_n$ is a complex projective 3-design (Kueng and Gross, arXiv:1510.02767; Webb, arXiv:1510.02769; Zhu, arXiv:1510.02619). For a projective $t$-design and any vector $w$, $\mathbb E_s|\langle s|w\rangle|^{2t}=\|w\|^{2t}\binom{D+t-1}t^{-1}$. Let $w\in\mathcal W_n$, $w\ne0$, and $x_s=|\langle s|w\rangle|^2\in[0,1]$. Then $x_s^3\le x_s^2$ for every $s$, so
$$\frac{6\|w\|^6}{D(D+1)(D+2)}=\mathbb E\,x^3\le\mathbb E\,x^2=\frac{2\|w\|^4}{D(D+1)},$$
that is $\|w\|^2\le(D+2)/3$. For unit $\psi$, $F(\psi)\ge2^{-n}>0$ (computational basis), and $w=\psi/\sqrt{F(\psi)}\in\mathcal W_n$ has $\|w\|^2=1/F(\psi)$, so $F(\psi)\ge3/(D+2)$. For any $v$, $\xi(v)=\max_{w\in\mathcal W_n}|\langle w|v\rangle|^2\le\max\|w\|^2\|v\|^2\le\frac{D+2}3\|v\|^2$. Finally $\mathcal W_n$ is compact, so $\xi_V=\|P_Vw_*\|^2$ for some $w_*\in\mathcal W_n$, and $\|w_*\|^2\ge\|P_Vw_*\|^2=\xi_V$. If $\xi_V>2^{\theta'n}$, the maximizer has $\|w_*\|^2>2^{\theta'n}$. $\square$

Check $n=1$: the bound is $4/3$, and the largest one-qubit extent is that of the face state, $1/F=2/(1+3^{-1/2})\approx1.268$.

#### P2. Sector lemma

Let $A=K_1\cap K_2^\perp$, $B=K_2\cap K_1^\perp$. The pairing $K_1\times K_2\to\mathbb F_2$ has left kernel $A$ and right kernel $B$, so $\dim K_1-\dim A=\dim K_2-\dim B=a$. Choose complements $K_1=A\oplus A'$, $K_2=B\oplus B'$ and bases $p_1,\dots,p_a$ of $A'$, $q_1,\dots,q_a$ of $B'$ with $\omega(p_i,q_j)=\delta_{ij}$ (possible since the pairing $A'\times B'$ is nondegenerate). Let $P_i,Q_j$ be the Hermitian Pauli representatives used by the sectors. Write $\Pi_1=\Pi_A\prod_i\frac{I+\epsilon_iP_i}2$, $\Pi_2=\Pi_B\prod_j\frac{I+\delta_jQ_j}2$, where $\Pi_A,\Pi_B$ are the sector projectors of $A$, $B$ (restrictions of the two characters). Elements of $A$ commute with $K_1$ (isotropy) and with $K_2$ ($A\subseteq K_2^\perp$); likewise $B$. So $\Pi_A,\Pi_B$ commute with every $P_i,Q_j$ and with each other, and
$$\Pi_1\Pi_2=\Pi_A\Pi_B\cdot\prod_i\tfrac{I+\epsilon_iP_i}2\prod_j\tfrac{I+\delta_jQ_j}2 .$$
If $\Pi_A\Pi_B=0$ we are done. Otherwise its range $R$ is invariant under all $P_i,Q_j$, which satisfy the relations of $a$ independent qubits ($P_i$ anticommutes with $Q_i$ only). So $R\cong(\mathbb C^2)^{\otimes a}\otimes R'$ with $P_i\mapsto X_i$, $Q_i\mapsto Z_i$ up to the signs, and the operator restricted to $R$ is $\bigotimes_i\frac{I+\epsilon_iX}2\frac{I+\delta_iZ}2\otimes I_{R'}$, of norm $\prod_i|\langle\pm|0/1\rangle|=2^{-a/2}$. Hence $\|\Pi_1\Pi_2\|^2=2^{-a}$.

For the dimension: the form restricted to $K_1+K_2$ has radical $R_0$, and $(K_1+K_2)/R_0$ carries a nondegenerate form whose rank is $2a$: $K_1+K_2=(A+B)+\mathrm{span}\{p_i,q_j\}$, the form vanishes on $A+B$ against everything, and on $\mathrm{span}\{p_i,q_j\}$ it is the nondegenerate dual pairing. The subspace $R_0+\mathrm{span}\{p_i\}$ is isotropic of dimension $\dim R_0+a$ (the $p_i$ are independent modulo the radical), so $\dim R_0+a\le n$. So $\dim(K_1+K_2)=\dim R_0+2a\le n+a$. $\square$

#### P3. Theorem 2

*Frame of a class.* Fix an admissible $\mathcal Q$ and a class $Q$. Every list state $s$ with $L_s\in Q$ has $K_Q\subseteq L_s$, so $s$ is an eigenvector of every Hermitian Pauli with image in $K_Q$, and lies in exactly one sector of $K_Q$. Let $\Sigma_Q$ be the set of sectors so used; $s_Q=|\Sigma_Q|$ is at most the number of list states in $Q$, and $\sum_Qs_Q\le k$. Pick a Lagrangian $M_Q\supseteq K_Q$ (for instance $L_s$ for some $s$ in $Q$). The sign characters of $M_Q$ that restrict to the character of a sector $\sigma$ on $K_Q$ number $2^{n-\dim K_Q}=2^{c_Q}$; their stabilizer states are orthonormal and lie in $\sigma$, which has dimension $2^{c_Q}$, so they form an orthonormal stabilizer basis of $\sigma$. Let $U_Q$ be the union of these bases over $\sigma\in\Sigma_Q$, an orthonormal basis of $A_Q=\bigoplus_{\sigma\in\Sigma_Q}\sigma$, and $U=\bigcup_QU_Q$. Then every list state lies in some $A_Q$, so $V\subseteq\mathrm{span}\,U$, and $|U|=\sum_Qs_Q2^{c_Q}\le k2^{c_{\max}}$.

*Gram matrix.* Order $U$ by classes. The Gram matrix is $G=I+E$, where $E$ has zero diagonal blocks and off-diagonal blocks $E_{QQ'}=B_Q^*B_{Q'}$, $B_Q$ the isometry onto $A_Q$ given by $U_Q$. Thus $\|E_{QQ'}\|=\|P_{A_Q}P_{A_{Q'}}\|$. Now $P_{A_Q}P_{A_{Q'}}=\sum_{\sigma\in\Sigma_Q,\sigma'\in\Sigma_{Q'}}\Pi_\sigma\Pi_{\sigma'}$ is an $s_Q\times s_{Q'}$ block operator between the orthogonal decompositions $\bigoplus\sigma$ and $\bigoplus\sigma'$, with blocks of norm at most $2^{-a(K_Q,K_{Q'})/2}\le2^{-\tau/2}$ by the sector lemma. A block operator has norm at most the Frobenius norm of its matrix of block norms, so $\|E_{QQ'}\|\le\sqrt{s_Qs_{Q'}}\,2^{-\tau/2}$. By the block Schur test for Hermitian $E$,
$$\|E\|\le\max_Q\sum_{Q'\ne Q}\|E_{QQ'}\|\le2^{-\tau/2}\sqrt{s_Q}\sum_{Q'}\sqrt{s_{Q'}}\le2^{-\tau/2}\sqrt k\cdot\sqrt{|\mathcal Q|\,k}\le2^{-\tau/2}k^{3/2}\le\tfrac12,$$
using Cauchy-Schwarz, $|\mathcal Q|\le k$, and $2^{\tau/2}\ge2k^{3/2}$. So the eigenvalues of $G$ lie in $[\frac12,\frac32]$, $U$ is linearly independent, and the frame inequality ([[S1710]]: write $v=\sum_uc_uu$, then $\|c\|_2^2\le\|v\|^2/\lambda_{\min}$ and $\|c\|_1^2\le|U|\,\|c\|_2^2$) gives $\xi(v)\le2|U|\,\|v\|^2\le2k2^{c_{\max}}\|v\|^2$.

*Greedy merging.* Start with singleton classes ($K=S$, $c=0$). While two classes have $a(K_Q,K_{Q'})<\tau$, which for integer $\tau$ is $a\le\tau-1$ (referee 02 fix), replace them by $Q\cup Q'$, whose core is $K_Q\cap K_{Q'}$. By the dimension part of the sector lemma,
$$c_{Q\cup Q'}=n-\dim K_Q-\dim K_{Q'}+\dim(K_Q+K_{Q'})\le c_Q+c_{Q'}+a\le c_Q+c_{Q'}+\tau-1 .$$
By induction on merges, $c_Q\le(m_Q-1)(\tau-1)$; trivially $c_Q\le n$. Each merge lowers the number of classes, so the process stops, and then every pair has $a\ge\tau$: the final partition is admissible. The one-class partition is admissible vacuously. $\square$

Remark. The per-class form is the point: the bound depends on the largest merged class, not on the number $L$ of Lagrangians. The proof is the bookkeeping of [[S45180]] with the threshold $3\log_2k+2$ and the trivial cap $c_Q\le n$; S45180's card states only the worst case $c_Q\le(L-1)\log_2(16L^2k^2)$, but its proof keeps the per-class invariant I3; the gluing at a general threshold is Lemma 4 of the S45860 proof file (referee 05 fix).

#### P4. Corollary 2a

If $c_{\max}\le\theta'n-\log_2(2k)$ then $\xi_V\le2k2^{c_{\max}}\le2^{\theta'n}$. The class-size version follows from $c_Q\le(m_Q-1)(\tau_k-1)$. Common core: take the one-class partition. Pairwise far Lagrangians: singleton classes are admissible because $a(S,T)=d(S,T)$ for Lagrangians; then $c_{\max}=0$ and $\xi_V\le2k$.

Random lists. Let $\tau$ be the integer threshold of part 2 and assume $j=n-\tau+1\ge1$, an integer (otherwise the claim is vacuous); in the rest of this paragraph $\tau_k$ stands for this $\tau$ (referee 02 fix). For a uniform stabilizer state $t$, $L_t$ is a uniform Lagrangian (each Lagrangian carries $2^n$ states). For a fixed isotropic $J$ of dimension $j$, counting ordered isotropic bases gives
$$\Pr[J\subseteq L_t]=\frac{\#\{j\text{-subspaces of a Lagrangian}\}}{\#\{\text{isotropic }j\text{-subspaces}\}}=\prod_{i=0}^{j-1}\frac{2^n-2^i}{2^{2n-i}-2^i}=\prod_{i=0}^{j-1}\frac1{2^{n-i}+1}.$$
For fixed $S$, the number of $j$-subspaces of $S$ is $\prod_{i<j}\frac{2^{n-i}-1}{2^{j-i}-1}$, so
$$\Pr[\dim(S\cap L_t)\ge j]\le\prod_{i=0}^{j-1}\frac{2^{n-i}-1}{(2^{j-i}-1)(2^{n-i}+1)}\le\prod_{m=1}^{j}\frac1{2^m-1}\le2^{-j(j-1)/2}.$$
$d(S,L_t)<\tau_k$ means $\dim(S\cap L_t)\ge j$. A union bound over at most $k^2/2$ pairs of independent states finishes, giving failure probability at most $\frac{k^2}22^{-j(j-1)/2}$. $\square$

#### P5. Proposition 3

1. The distribution of $C$ is invariant under conjugation by Clifford unitaries (they permute signed isotropic subgroups of each dimension). So $\mathbb E\,\Pi_C$ commutes with the Pauli group, which acts irreducibly, and is a scalar by Schur's lemma; its trace is $2^{n-c}$, so it is $2^{-c}I$. The distribution is finite, so $v=\sum_Cp_C\,2^c\Pi_Cv$ and the triangle inequality for the norm $\sqrt\xi$ gives $\sqrt{\xi(v)}\le2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}$. A code $C$ of codimension $c$ is a Clifford image of $|0^c\rangle\otimes(\mathbb C^2)^{\otimes(n-c)}$, and $\Pi_C$ maps a stabilizer state to $0$ or a multiple of a stabilizer state in $C$ (standard: each factor $\frac{I\pm P}2$ maps a stabilizer state to $0$, to itself, or to $2^{-1/2}$ times a stabilizer state), and a stabilizer state of $|0^c\rangle\otimes(\mathbb C^2)^{\otimes(n-c)}$ has $Z_1,\dots,Z_c$ in its group, so it is $|0^c\rangle$ times a stabilizer state. So if $\chi(v)\le k$, then $\Pi_Cv$ is, up to that Clifford, $|0^c\rangle\otimes u$ with $u$ of rank at most $k$ on $n-c$ qubits, and $\xi(\Pi_Cv)\le\xi(u)\le M(k,n-c)\|\Pi_Cv\|^2$ (a decomposition of $u$ tensored with $|0^c\rangle$ is one of $|0^c\rangle\otimes u$). Cauchy-Schwarz and $\mathbb E\|\Pi_Cv\|^2=\langle v|\mathbb E\Pi_C|v\rangle=2^{-c}\|v\|^2$ give $\sqrt{\xi(v)}\le2^c\sqrt{M(k,n-c)}\,2^{-c/2}\|v\|$, so $M(k,n)\le2^cM(k,n-c)$. (The orthogonal split into the $2^c$ sectors of one fixed $K$ gives the same inequality: $\xi_V\le\sum_\sigma\xi_{\Pi_\sigma V}$ for an orthogonal decomposition.)
2. Let $v$ be a stabilizer state, $K$ the isotropic group of $C$. If $K\cap L_v=0$, the sector lemma with $K_1=K$, $K_2=L_v$ ($a=\dim K-\dim(K\cap L_v^\perp)=c$, since $L_v^\perp=L_v$, and $\Pi_A=I$, $\Pi_B\ge|v\rangle\langle v|$ so the product is nonzero) gives $\|\Pi_Cv\|^2=2^{-c}$, whatever the signs. By transitivity of $\mathrm{Sp}(2n,2)$ on nonzero vectors, a fixed nonzero $x$ lies in $K$ with probability $(2^c-1)/(4^n-1)$; a union bound over the $2^n-1$ nonzero $x\in L_v$ gives $\Pr[K\cap L_v\ne0]\le(2^c-1)/(2^n+1)<2^{c-n}$. A multiple $\lambda s$ of a stabilizer state has $\sqrt{\xi(\lambda s)}=|\lambda|$. Hence $2^c\,\mathbb E\sqrt{\xi(\Pi_Cv)}=2^c\,\mathbb E\|\Pi_Cv\|\ge2^c2^{-c/2}(1-2^{c-n})$.
3. $s_i\in C$ iff $K\subseteq L_{s_i}$ and the signs of $C$ agree with the eigenvalues of $s_i$ on $K$ (probability $2^{-c}$ given the first event). The first event has probability $\prod_{j<c}(2^{n-j}+1)^{-1}$ by the count in P4. Linearity of expectation.
4. With item 1, EXT_lin at $(k,n)$ from B needs $2^cM(k,n-c)\le2^{\theta'n}$. Since $M\ge1$, $c\le\theta'n$, and then $\log_2M(k,n')\le\theta'n-c=\frac{\theta'n-c}{n-c}\,n'$ with $\frac{\theta'n-c}{n-c}<\theta'$ for $c>0$ (as $\theta'<1$). By item 2 the loss $2^c$ is not an artefact of the Cauchy-Schwarz step. $\square$

#### P6. Proposition 4

1. [[S2301]](3) gives $2^{cn}<\xi(v)/\|v\|^2\le2^{12\sqrt{k\log_2(2k)}}$.
2. For any admissible partition, Theorem 2 gives $2^{cn}<2k2^{c_{\max}}$, so $c_{\max}>cn-\log_2(2k)$. The greedy partition is admissible and its class $Q$ attaining $c_{\max}$ has $(m_Q-1)(\tau_k-1)\ge c_Q$.
3. [[S44180]] with $W=W_0$ and $C=I$ gives $\xi(v)\le2|U|\,\|v\|^2$ with $\log_2|U|\le2W_0+4XY$. So $cn<2W_0+4XY+1$. For $k\le n^3$, $W_0\le n$ and fixed $\ell$: $X=O(4^\ell\log n)$, $Y=O(\ell+\log n)$.
4. This is [[S44421]](4) as stated in its card and in the dossier of [[S42216]]. $\square$

### Obstruction

No list of $n^{2+\epsilon}$ stabilizer states with span extent $2^{cn}$ was found, for any $c>0$. Each candidate of the brief, with what is proved about it:

- **Projections of $T^{\otimes n}$.** For a span $V$ let $u=P_VT^{\otimes n}/\|P_VT^{\otimes n}\|$. The witness $w_T=T^{\otimes n}/\cos^n\frac\pi8$ is flat (multiplicativity of stabilizer fidelity for one-qubit factors, as in [[S42217]]), and $\langle w_T|u\rangle=\|P_VT^{\otimes n}\|/\cos^n\frac\pi8$, so $\xi(u)\ge\mathrm{cap}_V(T^{\otimes n})\,2^{\theta n}$. This candidate refutes EXT_lin (with $\theta'$ close to $\theta$) exactly when some span of $n^{2+\epsilon}$ stabilizer states captures $2^{-o(n)}$ of $T^{\otimes n}$ (capture $1-\delta^2$ would in addition refute [[S41800]]). This is the remark of [[S42217]]: EXT_lin is $\mathrm{cap}_k(w)\le2^{\theta'n}F(w)$ for all $w$. By Proposition 4 such a $V$ has a greedy class of $\Omega(n/\log n)$ Lagrangians with a common core of codimension $\Omega(n)$, and terms of block entanglement $\Omega(n)$ for every partition into blocks of bounded size.
- **Small-norm vectors of ill-conditioned spans.** The carded ill-conditioned lists all have small span extent: the chains ([[S43740]], [[S42820]], extent $O(L)$), the independent product lists ([[S44580]]), and the product lists with tiny in-span fidelity ([[S46340]]), which are block products and so have quasi-polynomial frames ([[S44100]]). Ill-conditioning of a list is not the obstruction; Proposition 4(2) locates the open case in long merge chains of entangled Lagrangians.
- **Tensor products.** $\xi$ is submultiplicative under $\otimes$ (tensor two decompositions), and $\chi(v_1\otimes v_2)\ge\chi(v_1)$ (apply $I\otimes\langle x|$ with $\langle x|v_2\rangle\ne0$; it maps stabilizer states to multiples of stabilizer states or to 0). For products $v=\bigotimes_j\psi_j$ of one-qubit states, $\xi(v)=\prod\xi(\psi_j)$ (Bravyi et al. 2019), so EXT_lin restricted to such products says exactly: $\prod_j\xi(\psi_j)>2^{\theta'n}$ implies $\chi(\bigotimes\psi_j)>n^{2+\epsilon}$. That contains the exact form of the goal for $T^{\otimes n}$ and is no easier. Products of $m=O(\log n)$ blocks of bounded rank have polynomial extent; to reach $2^{cn}$ a product needs at least $cn/b$ non-stabilizer factors on $b$ qubits each (as $\xi\le\frac{2^b+2}3$ per factor by Proposition 1), and then polynomial rank is the open question itself. Heuristic, not a theorem: such products should have rank $2^{\Omega(n/b)}$.
- **Rank-2 seeds.** The rank-2 three-qubit state of extent $12/5$ ([[S42214]]) gives, by tensor powers, extent $2^{0.421n}$ at rank $2^{n/3}$: exponential rank, so irrelevant at rank $n^{2+\epsilon}$. Any refutation of EXT_lin needs $\mathcal S_{\rm opt}(k)\ge2^{c\,k^{1/(2+\epsilon)}}$, a superpolynomial lower bound on the rank-extent function, far beyond the known $k^{1.26}$.

### Next

1. **The open case is a long merge chain.** By Proposition 4(2), a counterexample needs a greedy class of more than $(cn-\log_2(2k))/(\tau_k-1)\approx cn/(9\log_2n)$ Lagrangians, consecutive merges at pairing rank below $\tau_k$, whose core has codimension above $cn-\log_2(2k)$, with entangled terms. A concrete test family: Lagrangians $S_0,\dots,S_m$ along a path of symplectic transvections by entangling Paulis, $d(S_i,S_{i+1})=1$, $d(S_0,S_m)=m$, with a few sectors per Lagrangian. Compute $\xi_V$ at $n\le5$ with the certified column-generation SDP of `attacks/auto-S39565-kappa-sdp/`.
2. **Inside a class.** A merged class is a list on $c_Q$ logical qubits whose Lagrangians are pairwise within the merge threshold along a chain. Merging again inside the class at a smaller threshold does not help: the distances $d(S,T)$ are the same in the quotient $K_Q^\perp/K_Q$. A new idea is needed there, for instance a re-basis along the chain as in [[S42820]], or the thickening of [[S45420]].
3. **Qubit-aware Pascal count (heuristic, not proved here).** Running the recursion of [[S45860]] with path length at most $n$ (each split removes a logical qubit) in place of $kT$ seems to give frames of size $2^{\mu+nH(4kT/(\mu n))}$, a linear exponent only for $k=O(n^2/\log n)$: the same regime as [[S2301]]. So qubit counting inside heavy-split recursions does not reach rank $n^{2+\epsilon}$.
4. **Witness moments.** Proposition 1 uses 3-design moments only. The Clifford group is not a 4-design, so moment bounds cannot be union-bounded over the $2^{O(n^2)}$ Clifford images of a witness; a witness-side proof of EXT_lin must use the low dimension of $V$ in another way.

### Proposed cards

Ids are suggestions from the run's block S46660-S46699; the coordinator assigns. As carded: card 1 is S46660 (deprecated after referee 02, successor S46663 with integer $\tau$), card 3 is S46661, card 2 is S46662; card 4 is folded into the Description of S46663 (referee 02 and 03 fixes).

1. **theorem, S46661 (suggested).** Title: qubit-aware merge frames - for an admissible Lagrangian partition at threshold $\tau\ge3\log_2k+2$, a span of $k$ stabilizer states lies in the span of at most $k2^{c_{\max}}$ stabilizer states with Gram eigenvalues in $[\frac12,\frac32]$, $c_{\max}$ the largest class codimension; greedy merging gives $c_Q\le\min(n,(m_Q-1)(\tau-1))$, so EXT_lin holds on lists with short merge chains.
   Statement: Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits, $V$ their span, $\tau\ge3\log_2k+2$. For a partition $\mathcal Q$ of $\{L_{s_i}\}$ with $a(K_Q,K_{Q'})\ge\tau$ for distinct classes, where $K_Q=\bigcap_{S\in Q}S$ and $a$ is the rank of the commutation pairing, there are unit stabilizer states $U$ with $V\subseteq\mathrm{span}\,U$, $|U|\le k2^{c_{\max}}$, $c_{\max}=\max_Q(n-\dim K_Q)$, and Gram eigenvalues in $[\frac12,\frac32]$; so $\xi(v)\le2k2^{c_{\max}}\|v\|^2$ on $V$. Greedy merging of classes with $a<\tau$ yields such a partition with $n-\dim K_Q\le\min(n,(m_Q-1)(\tau-1))$, $m_Q=|Q|$. In particular, if $c_{\max}\le\theta'n-\log_2(2k)$ then $\xi(v)\le2^{\theta'n}\|v\|^2$ on $V$.
   uses: [S0001, S2301, S1710, S44620, S45180]. related: [S42216, S45860, S44180]. Proof: P2, P3, P4. NORM-BASED.
2. **proposition, S46662 (suggested).** Title: flat witnesses are short - $\|w\|^2\le(2^n+2)/3$ for every $w$ with $|\langle s|w\rangle|\le1$ on all stabilizer states; so $F(\psi)\ge3/(2^n+2)$ and $\xi(v)\le\frac{2^n+2}3\|v\|^2$.
   Statement: For $n\ge1$ and every $w\in(\mathbb C^2)^{\otimes n}$ with $|\langle s|w\rangle|\le1$ for all stabilizer states $s$, $\|w\|^2\le(2^n+2)/3$. Hence every unit $\psi$ has $F(\psi)\ge3/(2^n+2)$ and every $v$ has $\xi(v)\le\frac{2^n+2}3\|v\|^2$.
   uses: [S0001, S2301]; literature: stabilizer states form a 3-design (Kueng-Gross, Webb, Zhu 2015). Proof: P1. Check the literature before carding; likely folklore. NORM-BASED.
3. **proposition (barrier), S46663 (suggested).** Title: Clifford-averaged code restriction loses the codimension - $v=2^c\mathbb E\Pi_Cv$ gives $M(k,n)\le2^cM(k,n-c)$, the averaged restricted extent overestimates $\sqrt\xi$ by $2^{c/2}(1-2^{c-n})$ on every stabilizer state, and a random code of codimension $c$ contains on average $k2^{-c}\prod_{j<c}(2^{n-j}+1)^{-1}$ of $k$ given stabilizer states.
   Statement: Proposition 3, items 1 to 3, with $M(k,m)$ the largest ratio $\xi(v)/\|v\|^2$ over $m$-qubit $v$ with $\chi(v)\le k$, and $C$ uniform over codes of codimension $c$, $1\le c<n$, with uniform signs.
   uses: [S0001, S2301]. related: [S42216, S45180]. Proof: P5 (and the sector lemma of P2).
4. **proposition, S46664 (suggested).** Title: anatomy of an EXT_lin counterexample - a span of $k$ stabilizer states with a vector of extent above $2^{cn}$ has $k\log_2(2k)>c^2n^2/144$, a greedy merge class of more than $1+(cn-\log_2(2k))/(\lceil3\log_2k\rceil+1)$ Lagrangians whose core has codimension above $cn-\log_2(2k)$, and a term of block entanglement $W$ with $2W+4XY+1>cn$ for every partition into blocks of at most $\ell$ qubits.
   Statement: Proposition 4, items 1 to 3. uses: [S2301, S44180, card 1]. Proof: P6. Low priority; a corollary.

### Methods tried

- A, dual witnesses by 3-design moments of the flat set: **partial** (Proposition 1; moments of order at most 3 bound $\|w\|^2$ by $(2^n+2)/3$ only, no use of $\dim V$).
- A, dual witnesses against frames of merged Lagrangian classes, with the qubit cap $c_Q\le n$: **partial** (Theorem 2, Corollary 2a: EXT_lin on short merge chains, including generic lists).
- B, restriction to random stabilizer codes by Clifford averaging, and syndrome splitting: **barrier** (Proposition 3: loss $2^c$, attained on every stabilizer state; reduces EXT_lin to a stronger statement).
- B, intersection of the span with random codes: **barrier** (Proposition 3(3): a random code of positive codimension contains on average fewer than $k2^{-c-cn+c(c-1)/2}$ list states).
- C, obstruction from $T$ projections, ill-conditioned spans, tensor products, rank-2 seeds: **reduced** (Proposition 4; products reduce to the exact goal; no construction).
- Qubit-aware Pascal count in the heavy-split recursion of S45860: **stalled** (heuristic count gives a linear exponent only at $k=O(n^2/\log n)$, the S2301 regime).
