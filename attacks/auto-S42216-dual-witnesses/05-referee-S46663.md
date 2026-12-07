# Referee report on S46663 (fresh context, 2026-12-07)

Card: `ledger/cards/S46663-merge-frames-at-integer-threshold-...md`. Proof: `01-agent-dual.md`, sector lemma, Theorem 2, Corollary 2a, Proposition 4, proofs P2, P3, P4, P6. I did not read the other referee files.

## What I checked

- **Sector lemma (P2).** The left and right kernels of the pairing are $A=K_1\cap K_2^\perp$ and $B=K_2\cap K_1^\perp$, so $\dim K_1-\dim A=\dim K_2-\dim B=a$. The dual bases $p_i,q_j$ with $\omega(p_i,q_j)=\delta_{ij}$ exist. $\Pi_A$ and $\Pi_B$ commute with every $P_i,Q_j$ and with each other, so $\Pi_1\Pi_2=\Pi_A\Pi_B\cdot X$ with $X$ commuting with $\Pi_A\Pi_B$. On the range $R\ne0$, the $P_i,Q_i$ generate a Pauli group on $a$ qubits in which $-I$ acts as $-1$. Its unique irreducible representation gives $R\cong(\mathbb C^2)^{\otimes a}\otimes R'$ and norm $\prod_i|\langle\pm|0/1\rangle|=2^{-a/2}$. Dimension: on the spanning set $A\cup B\cup\{p_i\}\cup\{q_j\}$ the form has rank $2a$, so $\dim(K_1+K_2)=\dim R_0+2a$. The $p_i$ are independent modulo $R_0$ (pair with $q_j$), so $R_0+\mathrm{span}\{p_i\}$ is isotropic of dimension $\dim R_0+a\le n$. Hence $\dim(K_1+K_2)\le n+a$. Correct. This agrees with Lemmas A and C of [[S45180]].
- **Class frame.** For a basis of $M_Q$ extending one of $K_Q$, with matching Hermitian representatives, the $M_Q$-states with a fixed character on $K_Q$ number $2^{c_Q}$. They are orthonormal and lie in a sector of dimension $2^{c_Q}$, so they form an orthonormal basis of it. Each list state lies in exactly one sector of its class, so $\sum_Qs_Q\le k$ and $|U|=\sum_Qs_Q2^{c_Q}\le k2^{c_{\max}}$. Correct.
- **Cross blocks and the Schur test.** $\|B_Q^*B_{Q'}\|=\|P_{A_Q}P_{A_{Q'}}\|$. The bound "norm at most the Frobenius norm of the matrix of block norms" is right, and gives $\sqrt{s_Qs_{Q'}}2^{-\tau/2}$. The block Schur test (norm at most that of the symmetric nonnegative matrix of block norms, which is at most its largest row sum) is right. Cauchy-Schwarz with $|\mathcal Q|\le k$ (classes partition the distinct Lagrangians) gives a row sum of at most $2^{-\tau/2}k^{3/2}$. Also $2^{-\tau/2}k^{3/2}\le\frac12$ is equivalent to $\tau\ge3\log_2k+2$, so the hypothesis implies it, with equality possible, e.g. $k=8,\tau=11$. A repeated ray across classes would give an off-diagonal entry of modulus $1>\frac12$, so $U$ is a set without repetitions, as the Statement needs.
- **Frame to extent.** $v=\sum_uc_uu$ with $\|v\|^2=c^*Gc\ge\frac12\|c\|_2^2$, and $\xi(v)\le\|c\|_1^2\le|U|\,\|c\|_2^2\le2|U|\,\|v\|^2$. Correct (this is [[S1710]]).
- **Greedy recursion.** $c_{Q\cup Q'}=n-\dim K_Q-\dim K_{Q'}+\dim(K_Q+K_{Q'})\le c_Q+c_{Q'}+a$. Since $a$ and $\tau$ are integers, $a<\tau$ gives $a\le\tau-1$. Induction gives $(m_Q+m_{Q'}-1)(\tau-1)$; the cap $c_Q\le n$ is trivial. Every merge lowers the number of classes, and the final partition is admissible by the stopping rule. This holds for every merge order. Correct.
- **Part 3.** $\tau=\lceil3\log_2k\rceil+2$ is an admissible integer, and $\tau-1\ge1$. A class bound $m_Q\le1+(\theta'n-\log_2(2k))/(\tau-1)$ gives $c_Q\le\theta'n-\log_2(2k)$, so $2k2^{c_{\max}}\le2^{\theta'n}$. The clause is vacuous when $\theta'n<\log_2(2k)$. The common-core clause is the one-class partition, which is vacuously admissible. Correct.
- **Part 4.** Each Lagrangian carries $2^n$ states, so $L_t$ is uniform. Counting ordered isotropic bases ($\prod_{i<j}(2^{2n-i}-2^i)$) against bases inside a Lagrangian ($\prod_{i<j}(2^n-2^i)$) gives $\prod_{i<j}(2^{n-i}+1)^{-1}$; the double count is valid by transitivity on isotropic $j$-subspaces. The Gaussian binomial gives $\prod_{m=1}^j(2^m-1)^{-1}\le2^{-j(j-1)/2}$, since $2^m-1\ge2^{m-1}$. Also $d<\tau$ is equivalent to $\dim(S\cap L_t)\ge j$, and the union bound over $\binom k2\le k^2/2$ pairs is valid, conditioning on one state of each pair. On the good event, all Lagrangians are distinct and pairwise at $d=a\ge\tau$, so the greedy procedure makes no merge: all classes are singletons, $c_{\max}=0$, and $\xi\le2k$. Hand check at $n=2$, $j=1$: the exact probability is $7/15$, against the bound $3/5$. Correct.
- **Small cases.** At $k=1$: $\tau\ge2$, one class, $|U|=1$, $\xi\le2$; part 4 has no pairs. At $n=1$ with $|0\rangle,|+\rangle$: $k=2$, $\tau\ge5$, $a=1$, merge, $c=1=\min(1,4)$, $U=\{|0\rangle,|1\rangle\}$ with identity Gram matrix, and the bound $8\ge$ the true value. With $\tau$ not tiny ($k=8$, $\tau=11$, $n=20$): two Lagrangians at $d=10$ merge to $c=10=(2-1)(\tau-1)$, so part 2 is tight. At $a=11$ the cross block is at most $4\cdot2^{-5.5}<0.09$.
- **Description: counterexample bullets.** Bullet 1 follows from [[S2301]](3): $cn<12\sqrt{k\log_2(2k)}$. Bullet 2: part 1 gives $c_{\max}>cn-\log_2(2k)$, then part 2 applies. Bullet 3: [[S44180]] with per-state bound $W_0=\max_iW(s_i)$ and $C=I$ gives $\log_2\xi\le1+2W_0+4XY$. At fixed $\ell$ and $k\le n^3$ that is $W_0\ge cn/2-O(4^\ell\log^2n)$. All correct. Quotient remark: $d(S,T)$ for $S,T\supseteq K_Q$ is the same in $K_Q^\perp/K_Q$. True.

## Required fixes

1. Description, "New here", first item. The bound "threshold $3\log_2k+2$ with window $[\frac12,\frac32]$" is not new. It is Lemma 4 of the [[S45860]] proof file (gluing at a general real threshold $T$, window widened by $R=\beta k^{3/2}2^{-T/2}$, by the same Cauchy-Schwarz with $q\le k$), taken at $\beta=1$ (orthonormal class frames) and $T=\tau$. The [[S45860]] card itself shows the factor $\frac32k^{3/2}2^{-T/2}$. Replace the item with: "the instance $\beta=1$, $T=3\log_2k+2$ of the gluing Lemma 4 of [[S45860]] (Lemma 3 of [[S45300]] at a general threshold), stated for an arbitrary admissible partition". Also cite [[S45860]]'s per-node bound (its Lemma 2), not only I3 of [[S45180]], as the source of the per-class codimension invariant.

## Optional fixes

1. Proof file, Corollary 2a: it states failure probability $k^22^{-j(j-1)/2}$, while P4 and the card have $\frac{k^2}22^{-j(j-1)/2}$. Use the latter in both.
2. Proof file, Remark after P3: [[S45180]]'s proof keeps the per-class invariant I3, and [[S45860]] Lemma 2 states $\mathrm{codim}\,K_Q\le(|Q|-1)T$ for every node. "S45180 states only the worst case" is true of its card statement only; say so.
3. Description, counterexample bullet 3: add "at fixed block size $\ell$ and $k\le n^3$", the regime in which P6(3) gives $W_0\ge cn/2-O(4^\ell\log^2n)$.
4. Description, quotient remark: label "merging again at a smaller threshold does not help" as a heuristic. Only the invariance of distances is proved, and a threshold set by the smaller class size $k_Q$ is a different scheme.
5. Statement part 4 says "$\tau$ is as in part 2". It means the integer $\tau$ of the preamble, since part 2 fixes no particular $\tau$. This is harmless; the Statement cannot be changed anyway.

## Novelty note

Every ingredient is in refereed cards: the sector lemma and codimension lemma ([[S45180]] Lemmas A, C), the per-class invariant ([[S45180]] I3, [[S45860]] Lemma 2), and the gluing bound $k^{3/2}2^{-T/2}$ ([[S45860]] Lemma 4, [[S45300]] Lemma 3). New, and correct:
- the saving $\tau-1$ per merge at integer $\tau$ (Lemma 2 of [[S45860]] at real $T$ gives only $c<(m-1)T$);
- the formulation for an arbitrary admissible partition with the cap $c_Q\le n$;
- the application to extent (part 3);
- the random-list statement (part 4), not found in the cited cards.

"A refinement, not a new method" is accurate. The Statement is true as written.

Verdict: Correct with fixes
