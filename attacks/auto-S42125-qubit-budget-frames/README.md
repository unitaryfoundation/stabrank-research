# auto-S42125-qubit-budget-frames

## Claim

[[S42125]] (Conj MESO: on $n$ qubits, $\chi(u)\le n^{2-\epsilon}$ implies $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$). Priority high. It has chains to the goal [[S41800]] through [[S42126]] and [[S39565]]. Agent B, run 94, 2026-12-07. Reserved ids: S46580-S46619. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539;
- PR 194: S46540-S46579.

No open PR claims S42125. Agent C wrote the card (PR 20) and attacked it in runs 14-16 (`attacks/auto-S42125-square-rank-splitting`).

## Why this card, and the method

MESO asks about $k=m^{2-\epsilon}$ stabilizer states on only $m$ qubits, with a frame or extent budget $2^{m^{1-\epsilon}}$. The earlier attack showed:
- code-certified Pauli splitting stalls at $m^{1-\epsilon/2}$;
- the psi-chain [[S42821]] is one close-graph cluster with no heavy Pauli, but it is well-conditioned.

So splitting with Gram-matrix leaves is still open.

The budget $2^{m^{1-\epsilon}}$ allows thickening by Lagrangian radius $d=m^{1-\epsilon}$ ([[S45420]], [[S46543]]). The hard lists are therefore walks of $k\gg m$ short steps that stay inside $m$ qubits. This is the drifting walk that run 93 left open for [[S4580]] (`attacks/auto-S4580-multiscale-frames`, Section 6), with $s=k$ and $n=s^{1/(2-\epsilon)}$.

**Plan.**
1. Splitting with a qubit count ([[S45860]] Lemma 1, free block-diagonal gluing), with leaves certified by a Gram floor of the projected list, or by a frame from thickening at radius $m^{1-\epsilon}$.
2. Prove a dichotomy at each node: a Pauli fixing $m^{1+\delta}$ states, or a leaf of either kind. Otherwise, find the obstruction: a walk of $m^{2-\epsilon}$ steps on $m$ qubits with no heavy Pauli whose span has extent above $2^{m^{1-\epsilon}}$, or is ill-conditioned in every basis of $\mathrm{poly}(k)$ stabilizer states.
3. Recurrence and revisits. A walk of $k\gg m$ steps on $m$ qubits revisits neighbourhoods. Do the revisits give heavy Paulis or near-dependencies that a frame can absorb?

Prior routes not to repeat:
- cluster splitting with S2300 codes (run 14);
- bootstrapped leaves (run 15);
- heavy Paulis in the psi-chain ([[S42821]]);
- multi-cluster code-valued elimination ([[S40761]], [[S41000]]).

## Log

- 2026-12-07 run 94: claimed (draft PR 195). Attack agent dispatched.
- 2026-12-07 run 94: agent note `01-agent-qubit-budget`. MESO is not settled. Proposed cards:
  - S46580: rotation-walk windows lie in one sector of a code with at most $w$ logical qubits, and far window codes glue additively;
  - S46581: barrier. Random rotation walks have no heavy Pauli and need $m^\epsilon/4$ thickening centres, yet are well-conditioned, so a heavy-or-thick dichotomy at the nodes is false;
  - S46582: every list embeds in a unit-step walk with a factor $m+1$ loss.

  Not carded: Corollary 5 (block products, direct from [[S43860]]). Three referees dispatched.
- 2026-12-07 run 94: the fresh referees `02`, `03` and `04` found S46580, S46581 and S46582 Correct. The fixes are recorded in each card's History, and the proof-file fix is marked "referee 03 fix". All three are refereed. MESO stays open.

# 01-agent-qubit-budget

## 01 -- qubit-budget frames for MESO (S42125)

Status: complete (agent B, run 94, 2026-12-07). MESO not settled. Proved: Theorems 1-3, Proposition 4, Corollary 5. None refereed. I could not search `ledger/cards` with Grep in this run; novelty was checked against the object indexes `object-S0001--extent` and `object-S0001--conditioning` and the dossier of S42125.

### Goal

MESO ([[S42125]]): on $m$ qubits, $\chi(u)\le m^{2-\epsilon}$ should give $\xi(u)\le2^{Cm^{1-\epsilon}}\|u\|^2$. Every vector of a span of $k$ stabilizer states has rank at most $k$, so it suffices to give a frame (a list $U$ of unit stabilizer states whose span contains the list, with $\lambda_{\min}(G(U))$ bounded below), because $\xi(v)\le(|U|/\lambda_{\min})\|v\|^2$ ([[S1710]]). The budget is $\log_2(|U|/\lambda_{\min})\le Cm^{1-\epsilon}=Ck/m$ at $k=m^{2-\epsilon}$: about one bit per $m$ states. This note works on unit-step walks (question A/B of the brief) and on the leaf menu of qubit-count splitting (question C).

### Setting

Notation of [[S44620]], [[S45860]], [[S46060]]. $m$ qubits; for $q\in\mathbb F_2^{2m}$, $W(q)$ the Hermitian Pauli and $\langle\cdot,\cdot\rangle$ the symplectic form. $L_\phi$ is the Lagrangian of a stabilizer state $\phi$, $D(\Lambda,\Lambda')=m-\dim(\Lambda\cap\Lambda')$, a metric ([[S44620]]). For isotropic $K$, $\mathrm{codim}K=m-\dim K$; a $K$-sector (joint eigenspace of a signed copy of $K$) is a stabilizer code of dimension $2^{\mathrm{codim}K}$ with an orthonormal basis of stabilizer states ((E) in [[S45860]]). $a(K_1,K_2)$ is the rank of the pairing $K_1\times K_2\to\mathbb F_2$.

A *rotation walk* is $\psi_0,\dots,\psi_k$ with $\psi_{t+1}=R_{P_t}\psi_t$, $R_P=(I-iP)/\sqrt2$, $P_t=\pm W(q_t)$ ([[S46060]]). A *unit-step walk* is any list with $D(L_t,L_{t+1})\le1$, $L_t=L_{\psi_t}$.

**Fact R (Lagrangian update).** For a rotation walk, $L_{t+1}=\tau_{q_t}(L_t)$ with the transvection $\tau_q(v)=v+\langle v,q\rangle q$.
*Proof.* If $W(v)$ commutes with $P$ it commutes with $R_P$. If it anticommutes, $W(I+iP)=(I-iP)W$, so $WR_P^\dagger=R_PW$ and $R_PWR_P^\dagger=R_P^2W=-iPW$, a Hermitian Pauli proportional to $W(v+q)$. So the stabilizer group of $R_P\psi$ is the image of that of $\psi$ under $v\mapsto\tau_q(v)$ (for $q\in L_t$ or $q=0$, $\tau_q$ fixes $L_t$ pointwise). $\square$

### Results

**Theorem 1 (axis-span codes).** Let $\psi_0,\dots,\psi_k$ be a rotation walk on $m$ qubits and $A=\mathrm{span}\{q_0,\dots,q_{k-1}\}$, $r=\dim A$. Then all $\psi_t$ lie in one sector of the isotropic $K=L_0\cap A^{\perp}$, which has $\mathrm{codim}K\le r$. Hence $\mathrm{span}\{\psi_t\}$ lies in the span of an orthonormal list of at most $2^r$ stabilizer states, and $\xi(v)\le2^r\|v\|^2$ on it. In particular every window of $w$ consecutive steps lies in a code with at most $w$ logical qubits.

**Theorem 2 (far windows glue additively).** Let a rotation walk be cut into windows $I_1,\dots,I_g$ (consecutive index intervals), window $j$ starting at $a_j$ with step span $A_j$, $\dim A_j\le w$, and $K_j=L_{a_j}\cap A_j^\perp$. If $a(K_i,K_j)\ge T$ for all $i\ne j$ and $(g-1)2^{-T/2}\le\frac12$, then the walk has a frame of at most $g2^w$ unit stabilizer states with Gram eigenvalues in $[\frac12,\frac32]$, so $\xi(v)\le 2g2^w\|v\|^2$ on its span. With $w\le m^{1-\epsilon}$ and $g\le k\le m^2$ this is MESO-strength: $\log_2\xi/\|v\|^2\le m^{1-\epsilon}+2\log_2 m+2$.

**Theorem 3 (random rotation walks defeat the heavy-or-thick dichotomy).** Let $k\ge1$, $m\ge\max\{2\lceil\log_2(k+1)\rceil+24,\ 3\log_2(k+1)+3\}$, $\psi_0$ fixed, and $P_0,\dots,P_{k-1}$ independent uniform signed Paulis. With probability at least $\frac12$, all of the following hold:
1. every Gram eigenvalue of $(\psi_0,\dots,\psi_k)$ lies in $[\frac1{10},6]$ ([[S46060]](3));
2. every Hermitian Pauli $\ne\pm I$ has at most $3(m+\lceil\log_2(k+1)\rceil+3)$ of the $\psi_t$ as $\pm1$ eigenvectors;
3. with $\ell_0=m-\lceil\log_2(k+1)\rceil-3$, every segment $\psi_i,\dots,\psi_{i+\ell_0}$ is geodesic, $D(L_s,L_t)=|s-t|$;
4. if $k\ge\ell_0$, then for every $d\ge0$ and every set $\mathcal S$ of Lagrangians with $D(L_t,\mathcal S)\le d$ for all $t$, $|\mathcal S|\ge(\ell_0+1)/(2(2d+1))$.

*In the MESO regime* $k=m^{2-\epsilon}$: by 2 no Pauli fixes more than a fraction $(3+o(1))m^{-1+\epsilon}$ of the list, and by 4 thickening at radius $d=m^{1-\epsilon}$ needs at least $(1-o(1))m^{\epsilon}/4$ centres, where the size bound $N(16L^2N^2)^{L-1}$ of [[S45420]](2), $N=k2^d$, exceeds $2^{2(L-1)d}=2^{\Omega(m)}$, the trivial scale (this is a statement about that method's bound, not a lower bound on frames). Yet by 1 the list is its own frame. So any node dichotomy "a Pauli fixing a fraction $m^{-1+\delta}$ ($\delta>\epsilon$), or an absolute $m^{1+\delta}$ states, or a few-centre thickening at radius $m^{1-\epsilon}$" is **false**; a splitting proof of MESO must use a third leaf (Gram floor or Toeplitz-type structure). This sharpens [[S45940]] (near one Lagrangian, a thickening leaf) to lists that are far from every few-centre family.

**Proposition 4 (walks are not universal at this scale).** Any list of $k'$ unit stabilizer states on $m$ qubits is a sublist of a unit-step walk of length at most $k'(m+1)$. So MESO for unit-step walks of length $m^{2-\epsilon}$ only implies MESO-type bounds for general lists of $m^{1-\epsilon}$ states, where $\xi\le2^{k'}$ ([[S2301]](2)) is already enough. Walks of length $m^{2-\epsilon}$ are a proper special case, not a reduction target.

**Corollary 5 (block-product lists, direct from [[S43860]]).** If $k\le m^2$ stabilizer states are products over one partition into blocks of at most $b$ qubits, with $2^{b}\le m^{1-\epsilon}/(8\log_2^2(2m))$ and $m\ge2$, their span has an orthonormal stabilizer frame of at most $2^{m^{1-\epsilon}}$ states, so MESO holds on it with $C=1$. (Stated for completeness; no new idea.)

### Proofs

#### Proof of Theorem 1

Let $g\in K=L_0\cap A^\perp$, and let $\sigma\in\{\pm1\}$ be the sign with $\sigma W(g)\psi_0=\psi_0$ ($g\in L_0$). Each $P_s=\pm W(q_s)$ with $\langle g,q_s\rangle=0$, so $W(g)$ commutes with $P_s$ and with $R_{P_s}$. By induction $\sigma W(g)\psi_{t+1}=R_{P_t}\sigma W(g)\psi_t=\psi_{t+1}$. So all $\psi_t$ lie in the sector of $K$ fixed by the signed copy $\{\sigma_gW(g)\}$ that fixes $\psi_0$. Since $L_0$ has dimension $m$ and $A^\perp$ has codimension $r$ in $\mathbb F_2^{2m}$, $\dim K\ge m-r$. The sector is a code of dimension $2^{\mathrm{codim}K}\le2^r$; by (E) of [[S45860]] (a Clifford maps it to $(\mathbb C^2)^{\otimes(m-\dim K)}\otimes|0\rangle^{\otimes\dim K}$) it has an orthonormal basis of stabilizer states. An orthonormal list $U$ gives $\xi(v)\le|U|\,\|v\|^2$ for $v$ in its span (Cauchy-Schwarz on the coefficients, [[S1710]]). A window $\psi_a,\dots,\psi_{a+w}$ is a rotation walk from $\psi_a$ with $w$ steps, so its step span has dimension $\le w$. $\square$

#### Proof of Theorem 2

By Theorem 1 applied to the walk restricted to $I_j$ (from $\psi_{a_j}$), the states of window $j$ lie in one $K_j$-sector $\mathcal C_j$, $\dim\mathcal C_j\le2^w$. Let $U_j$ be an orthonormal stabilizer basis of $\mathcal C_j$ and $U=\bigcup_jU_j$, $|U|\le g2^w$; $\mathrm{span}\,U\supseteq\mathrm{span}\{\psi_t\}$. The Gram matrix has blocks $G_{jj}=I$ and $G_{ij}=U_i^*\Pi_{\mathcal C_i}\Pi_{\mathcal C_j}U_j$. By the sector-overlap bound (B) of [[S45180]] with $s_i=s_j=1$, $\|\Pi_{\mathcal C_i}\Pi_{\mathcal C_j}\|^2\le2^{-a(K_i,K_j)}\le2^{-T}$, and $\|U_i\|=1$. Block Gershgorin ((Gersh) in [[S45860]]) puts every eigenvalue within $\sum_{j\ne i}\|G_{ij}\|\le(g-1)2^{-T/2}\le\frac12$ of $1$. Then $\xi(v)\le|U|/\lambda_{\min}\cdot\|v\|^2\le2g2^w\|v\|^2$. For the MESO remark, $\log_2(2g2^w)\le1+2\log_2m+m^{1-\epsilon}$ when $g\le m^2$. $\square$

*Remark.* Theorem 2 is the gluing lemma of [[S45300]] applied to windows rather than to Lagrangian classes; the content is that a window of $w$ rotation steps is a single sector of a code with $w$ logical qubits, a thickening at radius $w$ that costs $2^w$ and needs no centre. For walks with $k=m^{2-\epsilon}$ steps, windows of length $w=m^{1-\epsilon}$ number $g=m$, so MESO holds whenever the $m$ window codes are pairwise $2\log_2m+2$-far in pairing rank. The hard walks are those whose window codes keep meeting at small pairing rank.

#### Proof of Theorem 3, items 2 and 3

Let $\mathcal F_t$ be generated by $q_0,\dots,q_{t-1}$, so $L_t$ is $\mathcal F_t$-measurable and $q_t$ is uniform on $\mathbb F_2^{2m}$ and independent of $\mathcal F_t$ (a uniform signed Pauli has a uniform vector). Fix $p\ne0$. By Fact R and $\tau_q^2=\mathrm{id}$, $p\in L_{t+1}$ iff $\tau_{q_t}(p)\in L_t$.
- If $p\in L_t$: when $\langle p,q_t\rangle=0$, $\tau_{q_t}p=p\in L_t$; when $\langle p,q_t\rangle=1$, $p+q_t\in L_t$ would give $q_t\in L_t$ and then $\langle p,q_t\rangle=0$ ($L_t$ isotropic), a contradiction. So $\Pr[p\in L_{t+1}\mid\mathcal F_t]=\Pr[\langle p,q_t\rangle=0]=\frac12$.
- If $p\notin L_t$: $\tau_{q_t}p=p\notin L_t$ when $\langle p,q_t\rangle=0$, so entry requires $q_t\in p+L_t$, of probability at most $2^m/4^m=2^{-m}$ (referee 03 fix: "at most").

*Runs.* For $r\ge1$, $\Pr[p\in L_t\cap\dots\cap L_{t+r-1}]=\mathbb E[1_{p\in L_t}]2^{-(r-1)}$ by the first bullet and the tower property. Summing over $p\ne0$ uses $\sum_{p\ne0}1_{p\in L_t}=2^m-1$, so the probability that some $p\ne0$ lies in $r$ consecutive $L_t$ is at most $(k+1)2^m2^{-(r-1)}$. With $r=m+\lceil\log_2(k+1)\rceil+4$ this is at most $\frac18$.

*Entries.* Call $t+1$ an entry time of $p$ if $p\notin L_t$, $p\in L_{t+1}$. For $t_1<t_2<t_3$, conditioning successively on $\mathcal F_{t_3},\mathcal F_{t_2},\mathcal F_{t_1}$ gives probability at most $2^{-3m}$ that all three are entry times. A union over triples and over the $4^m$ vectors $p$ bounds the probability that some $p$ has three entry times by $4^m\binom k32^{-3m}\le(k+1)^32^{-m}/6\le\frac1{48}$, using $m\ge3\log_2(k+1)+3$.

Off both events, the set $\{t:p\in L_t\}$ is a union of at most $3$ runs (one starting at $0$, two from entries), each of length at most $r-1$. A Hermitian Pauli $\pm W(p)$ has $\psi_t$ as a $\pm1$ eigenvector iff $p\in L_t$. So item 2 holds with $3(r-1)=3(m+\lceil\log_2(k+1)\rceil+3)$.

*Item 3.* By [[S46060]](1), $D(L_i,L_j)=j-i$ iff no nonempty $S\subseteq\{i,\dots,j-1\}$ has $\sum_{s\in S}q_s\in L_i$. The $q_s$, $s\ge i$, are independent of $L_i$, so each such sum is uniform and lies in $L_i$ with probability $2^{-m}$. A union over $S$ and over the at most $k+1$ starting points $i$ gives failure probability at most $(k+1)2^{\ell_0-m}\le\frac18$ for $j=i+\ell_0$. The criterion is inherited by sub-segments, so all pairs inside a segment of length $\ell_0$ satisfy $D(L_s,L_t)=|s-t|$.

#### Proof of Theorem 3, items 1 and 4, and the probability

*Item 4* (on the event of item 3). Let $B$ be the ball of radius $d$ about a Lagrangian $\Lambda$. If $s,t$ lie in one geodesic segment of length $\ell_0$ and $L_s,L_t\in B$, the triangle inequality ([[S44620]]) gives $|s-t|=D(L_s,L_t)\le2d$; so $B$ contains $L_t$ for at most $2d+1$ indices $t$ of each segment. Cover $\{0,\dots,k\}$ by $\lceil(k+1)/(\ell_0+1)\rceil$ segments of $\ell_0+1$ indices (shift the last one inside $[0,k]$; this needs $k\ge\ell_0$). Then $B$ holds at most $(2d+1)\lceil(k+1)/(\ell_0+1)\rceil\le(2d+1)\cdot2(k+1)/(\ell_0+1)$ indices, using $\lceil x\rceil\le2x$ for $x\ge1$. The balls about $\mathcal S$ cover all $k+1$ indices, so $|\mathcal S|\ge(\ell_0+1)/(2(2d+1))$.

*Item 1* is [[S46060]](3), first bullet, failure probability at most $\frac1{16}$ under $m\ge2\lceil\log_2(k+1)\rceil+24$.

The failure probabilities add to at most $\frac18+\frac1{48}+\frac18+\frac1{16}<\frac12$. $\square$

*MESO arithmetic.* At $k=m^{2-\epsilon}$, $\lceil\log_2(k+1)\rceil\le2\log_2m+1$, so the hypotheses hold for $m\ge m_0$ (for example $m\ge 2^{10}$ suffices, since both right sides are at most $6\log_2m+27\le m$ there). Item 2 bounds the fixed states by $3m+6\log_2m+12$, a fraction at most $(3+o(1))m^{-1+\epsilon}$ of $k+1$, and below $m^{1+\delta}$ for every $\delta>0$ once $m$ is large. Item 4 with $d=\lfloor m^{1-\epsilon}\rfloor$ and $\ell_0\ge m-2\log_2m-4$ gives $|\mathcal S|\ge(1-o(1))m^{\epsilon}/4$.

#### Proof of Proposition 4

Let $\phi,\phi'$ be stabilizer states, $I=L_\phi\cap L_{\phi'}$, $D=D(L_\phi,L_{\phi'})$. In the $2D$-dimensional symplectic space $I^\perp/I$ the images $\bar\Lambda,\bar\Lambda'$ are transverse Lagrangians, so there are bases $e_1,\dots,e_D$ of $\bar\Lambda$ and $f_1,\dots,f_D$ of $\bar\Lambda'$ with $\langle e_i,f_j\rangle=\delta_{ij}$ (the pairing $\bar\Lambda\times\bar\Lambda'\to\mathbb F_2$ is nondegenerate; take a dual basis). Let $\Lambda_j$ be the preimage of $\langle f_1,\dots,f_j,e_{j+1},\dots,e_D\rangle$; it is isotropic of dimension $m$, so Lagrangian, $\Lambda_0=L_\phi$, $\Lambda_D=L_{\phi'}$, and $D(\Lambda_j,\Lambda_{j+1})=1$. Insert one stabilizer state with Lagrangian $\Lambda_j$ for $0<j<D$, then $\phi'$. Doing this between consecutive members of a list of $k'$ states gives a unit-step walk of at most $1+(k'-1)(m)\le k'(m+1)$ states containing the list. MESO for walks of length $K=m^{2-\epsilon}$ therefore covers general lists only up to $k'=K/(m+1)<m^{1-\epsilon}$, where $\xi\le2^{k'}-1$ ([[S2301]](2)) is already of MESO size. $\square$

#### Proof of Corollary 5

[[S43860]] gives an orthonormal list of block-product stabilizer states of size at most $\sum_{i\le d}\binom mi\le(m+1)^d$, $d\le(2^{b+1}+2)\ln k\le(2^{b+2}+4)\ln m$ for $k\le m^2$. So $\log_2|U|\le(2^{b+2}+4)\log_2^2(2m)\le2^{b+3}\log_2^2(2m)\le m^{1-\epsilon}$. $\square$

### Obstruction

What the results say about the plan of the brief (splitting with a qubit count, leaves = Gram floor or thickened frame).

1. **The node dichotomy without a Gram leaf is false** (Theorem 3). Random rotation walks in the MESO regime have no Pauli fixing more than $3m+O(\log m)$ states, are not within radius $m^{1-\epsilon}$ of fewer than about $m^{\epsilon}/4$ Lagrangians, and are their own frames. [[S45940]] already showed that the heavy count of [[S45860]] Lemma 3 is sharp, but on lists near one Lagrangian; Theorem 3 shows the same with the thickening leaf also unavailable. Every proof of MESO by splitting needs a leaf certified by Gram structure, as [[S42821]] suggested for code-certified splitting.
2. **Revisits (question B).** Random walks of length $m^{2-\epsilon}$ have no near-returns at scale below $\ell_0\approx m$ (item 3), and their heavy Paulis come only from runs (item 2), each run of length about $m$ at most. So near-returns are not forced by length alone: a walk of $k\gg m$ unit steps on $m$ qubits need not revisit, and when it does not, it is well-conditioned by the Toeplitz structure of [[S46060]](2). The open walks are therefore exactly the coherent, non-locally-geodesic ones of the "What it does not cover" list of [[S46060]]: walks that do revisit, but not enough to be thick or to have heavy Paulis.
3. **Windows are cheap, gluing is the problem** (Theorems 1, 2). A window of $w$ rotation steps costs $2^w$ with no centre. At $k=m^{2-\epsilon}$ and $w=m^{1-\epsilon}$ there are $m$ windows; MESO follows if they are pairwise $2\log_2m+2$-far. A counterexample to MESO for walks (if any) must have many windows whose codes $K_j=L_{a_j}\cap A_j^\perp$ meet pairwise at pairing rank below $2\log_2 m$, i.e. a walk that keeps returning to nearly commuting codes while its Lagrangians are far apart. Heuristic: such window systems resemble the near-one-Lagrangian lists of [[S45940]] at the level of codes rather than states; I could not turn this into either a thickening (the window codes need not lie near one code) or a splitting (a vector in many $K_j$ is not forced).
4. **Why walks do not close MESO** (Proposition 4). General lists embed into walks only with a factor $m$ loss in length, so MESO for walks is a special case. A full proof needs a different reduction, or the general list.

### Next

- Gluing of nearly commuting window codes: given codes $\mathcal C_1,\dots,\mathcal C_g$ ($w$ logical qubits each) with pairwise pairing rank below $T$, bound a frame of $\sum_j\mathcal C_j$ by $2^{O(w+gT)}$ or find a family where it needs $2^{\Omega(\sqrt{gw})}$. Merging as in [[S45860]] Lemma 2 gives $\mathrm{codim}\,K_Q\le|Q|(w+T)$, which is the right size only for $|Q|\le m^{1-\epsilon}/w$.
- Commuting walks ($q_t$ all $Z$-type, the psi-chain family of [[S42821]]): there the window codes are graphs over $A_j^\perp$ and the pairing is $x^T(M_b-M_a)y$ restricted to $A_i^\perp\times A_j^\perp$; a low-rank condition on window differences of the symmetric-matrix walk $M_t=\sum_{s\le t}\ell_s\ell_s^T$ is the natural test case.
- Theorem 3 item 4 for geodesic chains ([[S45420]](3)) and geodesic width ([[S45980]]) needs a far-pair separation for random walks, $D(L_s,L_t)\ge m-O(\log k)$ for $|s-t|\ge m$; not proved here.

### Proposed cards

All ids to be assigned by the coordinator from S46580-S46619.

1. **theorem** - Rotation walks with step span of dimension r lie in one sector of a code with at most r logical qubits, so windows of w steps have orthonormal frames of 2^w states, and pairwise far window codes glue additively.
   Statement: Let $\psi_0,\dots,\psi_k$ be a rotation walk on $m$ qubits ([[S46060]]) with step vectors $q_t$ and $A=\mathrm{span}\{q_t\}$, $r=\dim A$. (1) All $\psi_t$ lie in one sector of $K=L_{\psi_0}\cap A^\perp$, $\mathrm{codim}K\le r$, so their span lies in the span of at most $2^r$ orthonormal stabilizer states. (2) If the walk is cut into $g$ windows with step spans of dimension at most $w$ and window codes $K_j=L_{\psi_{a_j}}\cap A_j^\perp$ with $a(K_i,K_j)\ge T$ for $i\ne j$ and $(g-1)2^{-T/2}\le\frac12$, there is a list of at most $g2^w$ unit stabilizer states with Gram eigenvalues in $[\frac12,\frac32]$ whose span contains every $\psi_t$; hence $\xi(v)\le2g2^w\|v\|^2$ on $\mathrm{span}\{\psi_t\}$.
   uses: [S0001, S44620, S45180, S45860, S46060, S1710]. Proof: this file, Proofs of Theorems 1 and 2. NORM-BASED.
2. **theorem** - Barrier: random rotation walks of length k on m qubits have no Pauli fixing more than 3(m + ceil(log2(k+1)) + 3) states and need (l_0+1)/(2(2d+1)) centres to be thickened at radius d, yet are their own well-conditioned frames, so heavy-or-thick node dichotomies for MESO are false.
   Statement: Let $k\ge1$, $m\ge\max\{2\lceil\log_2(k+1)\rceil+24,\,3\log_2(k+1)+3\}$, $\ell_0=m-\lceil\log_2(k+1)\rceil-3$, and let $\psi_0,\dots,\psi_k$ be a rotation walk with independent uniform signed Paulis. With probability at least $\frac12$: every Gram eigenvalue lies in $[\frac1{10},6]$; every Hermitian Pauli other than $\pm I$ has at most $3(m+\lceil\log_2(k+1)\rceil+3)$ of the $\psi_t$ as eigenvectors; $D(L_s,L_t)=|s-t|$ whenever $|s-t|\le\ell_0$; and if $k\ge\ell_0$, every set $\mathcal S$ of Lagrangians with $D(L_{\psi_t},\mathcal S)\le d$ for all $t$ has $|\mathcal S|\ge(\ell_0+1)/(2(2d+1))$.
   uses: [S0001, S44620, S46060, S45420, S45940]. Proof: this file, Proof of Theorem 3. related: [S42125, S45860, S42821].
3. (optional, **proposition**) - Every list of k' stabilizer states on m qubits is a sublist of a unit-step Lagrangian walk of at most k'(m+1) states. Statement as Proposition 4. uses: [S0001, S44620]. Proof: Proof of Proposition 4.

Corollary 5 is a direct consequence of [[S43860]] and need not be carded.

### Methods tried

- 2026-12-07 **partial** window gluing of rotation walks (Theorems 1, 2): windows of $w$ steps are single sectors of $w$-qubit codes and far windows glue additively, giving MESO whenever the $m$ window codes are pairwise $2\log_2m$-far; nearly commuting window codes are not handled.
- 2026-12-07 **barrier** heavy-or-thick node dichotomy for qubit-count splitting (Theorem 3): random rotation walks in the MESO regime have no Pauli fixing more than $3m+O(\log m)$ states and need $m^{\epsilon}/4$ thickening centres at radius $m^{1-\epsilon}$, so a Gram-type leaf is unavoidable.
- 2026-12-07 **reduced** walks as a reduction target (Proposition 4): lists embed into walks with a factor $m+1$ loss in length, so MESO for walks covers only the trivial range of general lists.
- 2026-12-07 **partial** block-product lists (Corollary 5, direct from S43860): MESO with $C=1$ for blocks of at most $(1-\epsilon)\log_2m-2\log_2\log_2(2m)-3$ qubits.
