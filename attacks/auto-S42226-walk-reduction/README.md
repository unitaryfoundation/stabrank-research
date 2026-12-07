# auto-S42226-walk-reduction

## Claim

[[S42226]] (Q SRE_qp: is $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ with $c<\frac1{8\log_215}$?). Priority high. It has a chain to the goal [[S41800]] through [[S42227]] and [[S42080]]. Agent B, run 95, 2026-12-07. Reserved ids: S46620-S46659. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539;
- PR 194: S46540-S46579;
- PR 195: S46580-S46619.

No open PR claims S42226. It has no attempt file of its own. The neighbouring attempts are on [[S42221]] (inverse theorem; Pauli-support counting, [[S42229]]) and on [[S42080]].

## Why this card, and the method

[[S42229]] settles decompositions of diameter $O(\log^2s)$, and the near-orthogonal bound settles separated ones. The open case is decompositions that are locally close and globally far: chains and walks.

Run 94 (PR 195) found that unit-step walks are not a reduction target for MESO, because embedding a list in a walk costs a factor $m+1$ in length. For a quasi-polynomial question, a polynomial loss in length only changes the constant: $\log^2(s\,\mathrm{poly}(s))=O(\log^2s)$. But the constant matters here ($c<0.032$), and the loss is in $m$, not in $s$.

**Plan.**
1. Reduction. Can SRE_qp, possibly with a worse constant or in a weaker form that still implies WTE, be reduced to vectors in spans of rotation walks or unit-step walks? This needs a qubit reduction for $\Psi_2$ ($m\le\mathrm{poly}(s)$), and geodesic interpolation ([[S45220]]) in place of unit steps.
2. Walks. Bound $\Psi_2$ or $F_S$ on spans of walks:
   - windows are single codes ([[S46580]], PR 195);
   - principal angles between stabilizer codes are quantised;
   - commuting ($Z$-type) walks are the test case.
3. Obstruction. A walk whose span contains $f$ with $\Psi_2(f)\le2^{-c'\log^2s}$ for every $c'$. Or a barrier for the method.

Prior routes not to repeat:
- the inverse theorem ([[S43020]]);
- Pauli-support counting by diameter ([[S42229]]);
- the Lipschitz transfer to WTE ([[S42227]]);
- the adversary searches of [[S43108]].

## Log

- 2026-12-07 run 95: claimed (draft PR 196). Attack agent dispatched.
- 2026-12-07 run 95: agent note `01-agent-walks`. SRE_qp is not settled. Cards:
  - S46620: rotation-walk embedding;
  - S46621: Q WALK_qp;
  - S46622: reduction WALK_qp implies SRE_qp, with the constant multiplied by $4$;
  - S46623: commuting walks are lists of full-support phases;
  - S46624: loop formula.

  Four referees dispatched (S46621 is a question card).
- 2026-12-07 run 95: the fresh referees `02` to `05` found S46620, S46622, S46623 and S46624 Correct. The fixes are recorded in each card's History; the proof-file fixes are marked "referee 02 fix" and "referee 05 fix". S46621 stays stated. SRE_qp stays open.

# 01-agent-walks

## Agent 01: walk reduction for SRE_qp (S42226)

### Goal

Target: S42226 (SRE_qp), $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ with $c<\frac1{8\log_215}$. This file does three things.
- (A) Reduces SRE_qp to spans of Pauli-rotation walks, with explicit constants (Theorem A): the constant is multiplied by $4$, and the converse holds with the same constant.
- (B) Identifies the commuting ($Z$-type) walks exactly with lists of full-support stabilizer states (Theorem B), writes their Gram matrices as a Kac-Murdock-Szego matrix plus one rank-two term per loop (Theorem C), and proves a quasi-polynomial bound in the loop rank.
- (C) Accounts for the constants: why frame recursions and the cohesive reduction cannot reach the threshold (Section Obstruction).

No statement below claims a positive or negative answer to S42226.

### Setting

Notation follows S46060 and S41400.
- $W(z,x)=i^{z\cdot x}Z(z)X(x)$ for $(z,x)\in\mathbb F_2^{2m}$; a signed Pauli is $P=\pm W(p)$, Hermitian; $R_P=(I-iP)/\sqrt2$.
- A unit stabilizer state $\psi$ on $m$ qubits has a signed stabilizer group $S_\psi$ ($2^m$ commuting Hermitian Paulis, $-I\notin S_\psi$) and Lagrangian $L_\psi\subset\mathbb F_2^{2m}$, its image modulo signs.
- $d(\psi,\phi)=m-\dim(L_\psi\cap L_\phi)$, the Lagrangian distance (S42229). It satisfies the triangle inequality, since $\dim(A\cap C)\ge\dim(A\cap B)+\dim(B\cap C)-m$ for Lagrangians $A,B,C$.
- Overlap rule (S44620, standard): $|\langle\psi|\phi\rangle|=2^{-d(\psi,\phi)/2}$ if $S_\psi$ and $S_\phi$ agree on $L_\psi\cap L_\phi$ (same sign over each common vector), and $0$ otherwise. (Referee 02 fix: the vanishing half is one line. If $h\in S_\psi$ and $-h\in S_\phi$, then $\langle\psi|\phi\rangle=\langle\psi|h|\phi\rangle=-\langle\psi|\phi\rangle$. The nonzero value is S44620.)
- A rotation walk (S46060) is $\psi_0,\dots,\psi_{L-1}$ with $\psi_0$ a unit stabilizer state and $\psi_{t+1}=R_{P_t}\psi_t$. Its length is $L$, the number of states. It is commuting if the $P_t$ pairwise commute.
- A stabilizer state on $r$ qubits is full-support if all its computational-basis amplitudes are nonzero. Equivalently, $L_\phi$ meets the $Z$-Lagrangian $\{(z,0)\}$ only in $0$, so that $L_\phi=\{(Mx,x):x\in\mathbb F_2^r\}$ for a symmetric $M\in\mathrm{Sym}_r(\mathbb F_2)$ (isotropy of a graph is symmetry of $M$).

**Rotation lemma (R).** Let $\psi$ be a stabilizer state and $P=\pm W(p)$.
1. If $p\in L_\psi$, then $P\psi=\pm\psi$ and $R_P\psi$ is a phase multiple of $\psi$ (a lazy step).
2. If $p\notin L_\psi$, let $T=\{h\in S_\psi:hP=Ph\}$, a subgroup of index $2$. Then $R_P\psi$ is the stabilizer state with group $\langle T,-iPg\rangle$ for any $g\in S_\psi\setminus T$. So $d(\psi,R_P\psi)=1$ and $\langle\psi|R_P\psi\rangle=2^{-1/2}$.

*Proof.* (1) is clear. (2): $T$ has index $2$ because $p\notin L_\psi=L_\psi^\perp$, so commutation with $P$ is a nontrivial character of $S_\psi$. For $h\in T$, $hR_P\psi=R_Ph\psi=R_P\psi$. For $g\notin T$, $-iPg$ is Hermitian because $P$ and $g$ anticommute, and
$$-iPg\,(I-iP)\psi=-iP(I+iP)g\psi=(-iP+P^2)\psi=(I-iP)\psi.$$
The group $\langle T,-iPg\rangle$ is abelian, has $2^m$ elements and does not contain $-I$, so it fixes a unique ray. Its Lagrangian contains $L_T$, of dimension $m-1$, so the distance is $1$. Finally $\langle\psi|R_P\psi\rangle=(1-i\langle\psi|P|\psi\rangle)/\sqrt2=2^{-1/2}$, because $P$ anticommutes with $g\in S_\psi$, so $\langle\psi|P|\psi\rangle=0$. $\square$

### Results

**Theorem 1 (walk embedding, no Pauli corrections).** Let $\psi,\phi$ be stabilizer states on $m$ qubits with $d=d(\psi,\phi)$.
1. If $\langle\psi|\phi\rangle\ne0$, there is a commuting rotation walk $\psi=\chi_0,\chi_1,\dots,\chi_d$ with $\chi_d=e^{i\theta}\phi$. Every step has distance $1$ and overlap $2^{-1/2}$. In particular ($d=1$), every non-orthogonal neighbour at distance $1$ is $e^{i\theta}R_Q\psi$ for a signed Pauli $Q$.
2. If $\langle\psi|\phi\rangle=0$, there is a signed Pauli $P$ with $\langle R_P\psi|\phi\rangle\ne0$ and $d(R_P\psi,\phi)\le\min(m,d+1)$.
3. Every list $\phi_1,\dots,\phi_k$ of stabilizer states on $m$ qubits is, up to a phase on each state, a sublist of one rotation walk starting at $\phi_1$, which is a concatenation of at most $2k-2$ commuting segments, of length
$$L\ \le\ 1+\sum_{i<k}\ell_i,\qquad \ell_i=d(\phi_i,\phi_{i+1})\ \text{if}\ \langle\phi_i|\phi_{i+1}\rangle\ne0,\qquad \ell_i\le1+\min(m,d(\phi_i,\phi_{i+1})+1)\ \text{otherwise}.$$
So $L\le1+(k-1)(m+1)$, and $L\le1+(k-1)(D+2)$ with $D$ the diameter of the list.

Item 3 is the embedding S46582 of run 94 (PR 195, not on this branch), re-proved here, with two additions: the walk is a genuine rotation walk, with no Pauli corrections (the corrections in the "does not cover" remark of S46060 are needed only for orthogonal steps, which item 2 avoids), and the segments are commuting.

**Hypothesis WALK$(A_1,c_1)$.** For every $m\ge1$, every rotation walk $\psi_0,\dots,\psi_{L-1}$ on $m$ qubits with $L\ge2$, and every unit vector $f\in\mathrm{span}\{\psi_t\}$, $\Psi_2(f)\ge A_1^{-1}2^{-c_1\log_2^2L}$.

**Theorem A (walk reduction).**
1. If WALK$(A_1,c_1)$ holds, then every unit vector $f$ (any $n$) with $\chi(f)\le s$, $s\ge2$, satisfies
$$\Psi_2(f)\ \ge\ \frac{1}{16\,s^4A_1}\,2^{-c_1\left(1+2\log_2s+\log_2\log_2(2s)\right)^2}.$$
Hence for every $c>4c_1$ there is $A=A(A_1,c_1,c)$ with SRE_qp$(A,c)$. In particular WALK with $c_1<\frac1{32\log_215}\approx0.0080$ answers S42226 positively, and gives S42080 and S41800 through S42227.
2. Conversely, SRE_qp$(A,c)$ implies WALK$(A,c)$, since a walk of length $L$ has rank at most $L$. So WALK_qp and SRE_qp are equivalent up to the factor $4$ in the constant.
3. For any $c_1>0$, WALK$(A_1,c_1)$ gives $\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ge\sqrt{(\lambda k-\log_2(13A))/c}$ for every $c>4c_1$ and $\lambda=\log_2\frac43$ (S42227(1)). This is superpolynomial approximate rank at exponentially small error, whatever the constant; it reaches WTE only below the threshold.

**Theorem B (commuting walks are full-support lists).**
1. Normal form. Let $\psi_0,\dots,\psi_{L-1}$ be a commuting rotation walk on $m$ qubits. Then there are $r\le L-1$, a Clifford $U$, a fixed stabilizer state $\eta$ on $m-r$ qubits, unit phases $\omega_t$, nonzero vectors $a_0,\dots,a_{L-2}\in\mathbb F_2^r$ (one per non-lazy step; lazy steps repeat a state up to phase and are dropped) spanning $\mathbb F_2^r$, and signs $\epsilon_u\in\{\pm1\}$ such that
$$U\psi_t=\omega_t\,|g_t\rangle\otimes\eta,\qquad g_t(y)=2^{-r/2}\,i^{N_t(y)},\qquad N_t(y)=\sum_{u<t}\epsilon_u[a_u\cdot y],$$
with $[a\cdot y]\in\{0,1\}$ read as an integer. Every $|g_t\rangle$ is full-support, and $\Psi_2(\sum_tc_t\psi_t)=\Psi_2(\sum_tc_t\omega_tg_t)$.
2. Distances. $L_{g_t}=\{(M_tx,x)\}$ with $M_t=\sum_{u<t}a_ua_u^T$ over $\mathbb F_2$, so $d(\psi_s,\psi_t)=\mathrm{rank}_{\mathbb F_2}\sum_{s\le u<t}a_ua_u^T$. The segment $[s,t]$ is geodesic iff $a_s,\dots,a_{t-1}$ are linearly independent.
3. Converse. Every list of $k$ full-support stabilizer states on $r$ qubits is, up to phases, a sublist of a commuting walk with $Z$-type steps of length at most $1+(k-1)(2r+2)$.

So the commuting case of WALK is the same question as SRE (or FID) on spans of lists of full-support phases, measured in $k$ and $r$: the setting of S4580. It is a strict subclass: $|0\rangle,|+\rangle,|{+i}\rangle$ (times $|0^a\rangle$, any $a$) have no common transversal Lagrangian (Remark B4).

**Theorem C (loop formula for commuting walks).** In the normal form of Theorem B put $\delta=L-1-r$, let $Y:\mathbb F_2^r\to\mathbb F_2^{L-1}$, $y\mapsto(a_u\cdot y)_u$, and $C=Y(\mathbb F_2^r)$, a code of codimension $\delta$ whose dual $C^\perp$ is the space of loops, $h\in\mathbb F_2^{L-1}$ with $\sum_uh_ua_u=0$. For a loop $h\ne0$ let $\ell_h=\min\mathrm{supp}\,h$ and $\rho_h=\max\mathrm{supp}\,h+1$. Then, with $\nu_u=i^{\epsilon_u}$, $\beta_u=\frac{1+\nu_u}2$ and the phases of Theorem B removed, the Gram matrix $G_{st}=\langle g_s|g_t\rangle$ is
$$G=K+\sum_{h\in C^\perp\setminus0}\big(E_h+E_h^*\big),\qquad K_{st}=\prod_{u\in[s,t)}\beta_u\ (s\le t),\quad K_{ts}=\overline{K_{st}},$$
$$E_h=\gamma_h\,p_{\ell_h}q_{\rho_h}^{T},\qquad \gamma_h=\prod_{u\in[\ell_h,\rho_h)}\frac{1+(-1)^{h_u}\nu_u}2,\quad p_\ell(s)=\mathbf 1[s\le\ell]\prod_{u\in[s,\ell)}\beta_u,\quad q_\rho(t)=\mathbf 1[t\ge\rho]\prod_{u\in[\rho,t)}\beta_u.$$
Here $|\gamma_h|=2^{-(\rho_h-\ell_h)/2}$, $\|p_\ell\|^2,\|q_\rho\|^2<2$, and $K$ is the Kac-Murdock-Szego matrix of S46060 up to a diagonal unitary, with spectrum in $[3-2\sqrt2,3+2\sqrt2]$. Moreover:
- (C1) Let $J$ be the number of distinct windows $(\ell_h,\rho_h)$ with nonzero summed coefficient. Then at most $J\le\min(2^\delta-1,\binom L2)$ eigenvalues of $G$ lie below $3-2\sqrt2$.
- (C2) Every unit $f$ in the span whose projection onto the good eigenspace (eigenvalues at least $3-2\sqrt2$) has squared norm at least $\eta$ satisfies $\Psi_2(f)\ge(3-2\sqrt2)^4\eta^4L^{-5}$.

So every ill-conditioned direction of a commuting walk comes from a loop: a linear dependence among the steps. By C1, there are at most as many of them as loop windows.

**Corollary D (loop rank).** Every unit $f$ in the span of a commuting walk of length $L$ with loop rank $\delta$ has $\Psi_2(f)\ge\frac1{81}K_1(2^\delta L)^{-3}$, where $K_1(k)=2^{24\log_2(2k)\log_2(6k\log_2(2k))}$ is the frame size of S44100 for product states. So $\Psi_2(f)\ge2^{-72(\delta+\log_2L)^2(1+o(1))}$, quasi-polynomial when $\delta=O(\log L)$. Together with the code floor $\Psi_2\ge2^{-r}$ (S41400(3); Proof of D; referee 05 fix: the citation of S46580, PR 195, dropped), a hard commuting walk must have both $r$ and $\delta$ at least of order $\log L$; but D's constant is far above the threshold.

### Proofs

#### Proof of Theorem 1

**Item 1.** Let $\Lambda=L_\psi\cap L_\phi$, of dimension $m-d$. Since the overlap is nonzero, $S_\psi$ and $S_\phi$ carry the same signs over $\Lambda$ (overlap rule). So they share a signed subgroup $\Sigma$ with $2^{m-d}$ elements.
- The pairing $(L_\psi/\Lambda)\times(L_\phi/\Lambda)\to\mathbb F_2$ given by the symplectic form is well defined, since $\Lambda$ pairs trivially with both. It is nondegenerate: if $x'\in L_\phi$ pairs trivially with all of $L_\psi$, then $x'\in L_\psi^\perp=L_\psi$, so $x'\in\Lambda$; symmetrically on the other side.
- Choose dual bases: $g_1,\dots,g_d\in S_\psi$ and $g'_1,\dots,g'_d\in S_\phi$ with $S_\psi=\langle\Sigma,g_1,\dots,g_d\rangle$, $S_\phi=\langle\Sigma,g'_1,\dots,g'_d\rangle$, and $g_j$ anticommuting with $g'_k$ iff $j=k$.
- Put $Q_j=i\,g'_jg_j$. It is a Hermitian signed Pauli, because $g'_j$ and $g_j$ anticommute.
- The $Q_j$ commute pairwise. The commutation sign of $g'_jg_j$ and $g'_kg_k$ ($j\ne k$) is the product of the signs of the four pairs $(g'_j,g'_k),(g'_j,g_k),(g_j,g'_k),(g_j,g_k)$, all $+1$.

Define $\chi_0=\psi$ and $\chi_j=R_{Q_j}\chi_{j-1}$. We show by induction that $S_{\chi_j}=\langle\Sigma,g'_1,\dots,g'_j,g_{j+1},\dots,g_d\rangle$.
- $Q_j$ commutes with $\Sigma$, with $g'_k$ for $k<j$, and with $g_k$ for $k>j$, and anticommutes with $g_j$.
- So in lemma (R) the index-two subgroup is $T=\langle\Sigma,g'_{<j},g_{>j}\rangle$, and the new generator is $-iQ_jg_j=-i\cdot i\,g'_jg_jg_j=g'_j$.

Hence $S_{\chi_d}=S_\phi$ and $\chi_d=e^{i\theta}\phi$. Every step is non-lazy, with distance $1$ and overlap $2^{-1/2}$ by (R). For $d=1$ this is the statement on neighbours. $\square$

**Item 2.** The states $W(x)\psi$, for $x$ running over coset representatives of $\mathbb F_2^{2m}/L_\psi$, form an orthonormal basis: they are the $2^m$ sign patterns of $S_\psi$. Since $\phi\ne0$, some $x$ has $\langle W(x)\psi|\phi\rangle\ne0$. Then $x\notin L_\psi$, because $W(x)\psi$ would otherwise be a phase multiple of $\psi$, which is orthogonal to $\phi$.
- Put $P=W(x)$, which is Hermitian. Then
$$\langle\phi|R_P\psi\rangle=\big(\langle\phi|\psi\rangle-i\langle\phi|P\psi\rangle\big)/\sqrt2=-i\langle\phi|W(x)\psi\rangle/\sqrt2\ne0.$$
- By (R), $d(\psi,R_P\psi)=1$, so by the triangle inequality $d(R_P\psi,\phi)\le d+1$. Trivially $d\le m$. $\square$

**Item 3.** Walk from $\phi_i$ to $\phi_{i+1}$ for $i=1,\dots,k-1$.
- If the overlap is nonzero, use item 1: $d_i$ new states.
- Otherwise use one step $R_P$ from item 2, then item 1 from $R_P\phi_i$: at most $1+\min(m,d_i+1)$ new states.

The current state is always a phase multiple of $\phi_i$. Since $R_P$ is linear, continuing the walk from $e^{i\theta}\phi_i$ produces phase multiples of the same states, so the concatenation is one rotation walk, with $\psi_0=\phi_1$ exactly. Each transition contributes at most two commuting segments: the single step and the item-1 segment. The bounds follow from $d_i\le\min(m,D)$. $\square$

#### Proof of Theorem A

**Item 1.** Let $f$ be a unit vector with $\chi(f)\le s$, $s\ge2$.
- By the qubit reduction S41400(5) with $q=2$, $\Psi_2(f)\ge\Psi_2^{\min}(s)\ge(2s)^{-4}\Psi_2^{\min}(s,m)$ with $m=m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$. So it suffices to bound $\Psi_2(f')$ from below, uniformly, for every unit $f'$ on $m$ qubits with $\chi(f')\le s$.
- Write $f'=\sum_{i\le s}c_i\phi_i$, a sum of stabilizer states. By Theorem 1(3), the $\phi_i$ lie, up to phases, on one rotation walk of length
$$L\le1+(s-1)(m+1)\le s+2(s-1)^2\log_2(2s)\le2s^2\log_2(2s).$$
The last inequality is $s\le2(2s-1)\log_2(2s)$, which holds for $s\ge1$. So $f'$ lies in the span of the walk.
- If $L=1$, $f'$ is a stabilizer state and $\Psi_2(f')=1$. Otherwise WALK gives $\Psi_2(f')\ge A_1^{-1}2^{-c_1\log_2^2L}$ with $\log_2L\le1+2\log_2s+\log_2\log_2(2s)$, which proves the display.
- Put $x=\log_2s\ge1$. Then $\log_2\log_2(2s)=\log_2(1+x)$, and $(1+2x+\log_2(1+x))^2=4x^2+O(x\log x)$. The prefactor costs $4+4x$ in the exponent. So for every $c>4c_1$ the exponent is at most $cx^2+\log_2A'$ for some $A'=A'(c_1,c)$, and $A=A_1A'$ works.
- The threshold: $4c_1<\frac1{8\log_215}$ iff $c_1<\frac1{32\log_215}$.

**Item 2.** A unit $f$ in the span of $L$ stabilizer states has $\chi(f)\le L$, and the SRE_qp bound is decreasing in $\chi$.

**Item 3.** Apply S42227(1) to the conclusion of item 1. That clause needs only the hypothesis of S42226 with some $c>0$, not the threshold. $\square$

The only loss is the walk length. The qubit reduction pins $m$ at $O(s\log s)$, and the transitions cost up to $m+1$ steps, so $\log L\approx2\log s$. The factor $4$ is the square of this $2$.

#### Proof of Theorem B

**Item 1.** Drop lazy steps; by (R)(1) they only repeat a state up to phase. Let $A=\mathrm{span}\{p_t\}$, an isotropic subspace since the $P_t$ commute, and $T=\{h\in S_{\psi_0}:hP_t=P_th\ \forall t\}$, with $L_T=L_{\psi_0}\cap A^\perp$.
- Every $h\in T$ fixes every $\psi_t$, by induction: $hR_{P_t}\psi_t=R_{P_t}h\psi_t$.
- Put $r=m-\dim L_T$. Then $r\le\dim A\le L-1$.
- Take a Clifford $U$ with $UTU^\dagger=\{I\otimes h':h'\in S_\eta\}$, for $\eta=|0^{m-r}\rangle$. The code of $T$ goes to $\mathbb C^{2^r}\otimes\eta$.
- A Pauli commuting with $T$ goes to $P'\otimes P''$ with $P''$ commuting with $S_\eta$. So $P''$ is a multiple of an element of $S_\eta$ and acts on $\eta$ by a sign.
- Hence $U\psi_t=\bar\psi_t\otimes\eta$, where $\bar\psi_{t+1}=R_{\bar P_t}\bar\psi_t$ is a commuting walk on $r$ qubits with steps $\bar p_t$ spanning $\bar A$.

No nonidentity element of $\bar S_{\bar\psi_0}$ commutes with every $\bar P_t$: its preimage in $S_{\psi_0}$ would lie in $T$, which acts trivially on the code. So the pairing $\bar L_0\times\bar A\to\mathbb F_2$ is nondegenerate on the left, and $\dim\bar A\ge r$. Since $\bar A$ is isotropic in $\mathbb F_2^{2r}$, $\dim\bar A=r$: it is a Lagrangian. It meets $\bar L_0$ only in $0$, because an element of the intersection pairs trivially with $\bar A$.
- The symplectic group acts transitively on pairs of transversal Lagrangians: a basis of $\bar A$ and its dual basis in $\bar L_0$ form a symplectic basis.
- So a Clifford $V$ maps $\bar A$ to $\{(z,0)\}$ and $\bar L_0$ to $\{(0,x)\}$. Then $V\bar\psi_0=e^{i\theta}Z^b|+^r\rangle$ and $V\bar P_tV^\dagger=\epsilon_tZ^{a_t}$.
- $Z^b$ commutes with all steps, so it factors out of every state; it is a Pauli and does not change $\Psi_2$.

Finally,
$$R_{\epsilon Z^a}|y\rangle=e^{-i\epsilon\pi/4}\,i^{\epsilon[a\cdot y]}|y\rangle,$$
because $(1\mp i\epsilon)/\sqrt2=e^{\mp i\epsilon\pi/4}$ and $e^{i\epsilon\pi/4}=e^{-i\epsilon\pi/4}i^\epsilon$. This gives the formula for $g_t$. The $a_t$ are nonzero because the steps are non-lazy, and they span $\mathbb F_2^r$ because the $\bar p_t$ span $\bar A$. The $\Psi_2$ identity follows from Clifford invariance and multiplicativity (S41400(1)) with $\Psi_2(\eta)=1$. $\square$

**Item 2.** Use (R) with the symplectic form $(z,x)\cdot(z',x')=z\cdot x'+z'\cdot x$. Take a state with Lagrangian $\{(Mx,x)\}$ and the step $P=\pm Z^a$, whose vector is $(a,0)$, which pairs with $(Mx,x)$ to $a\cdot x$.
- The vectors with $a\cdot x=0$ are kept.
- The others become $(Mx+a,x)$.
- In both cases the new vector is $((M+aa^T)x,x)$.

Starting from $|+^r\rangle$ ($M=0$) gives $L_t=\{(M_tx,x)\}$, so $L_s\cap L_t=\{(M_sx,x):(M_t-M_s)x=0\}$ and $d=\mathrm{rank}(M_t-M_s)$.

Write $\sum_{u\in[s,t)}a_ua_u^T=BB^T$, with $B$ the matrix of columns $a_s,\dots,a_{t-1}$.
- If the columns are independent, then $BB^Tx=0$ forces $B^Tx=0$, so $\mathrm{rank}\,BB^T=\mathrm{rank}\,B^T=t-s$.
- Otherwise $\mathrm{rank}\,BB^T\le\mathrm{rank}\,B<t-s$. $\square$

**Lemma S.** Every $M\in\mathrm{Sym}_r(\mathbb F_2)$ of rank $\rho$ is a sum of at most $2\rho$ matrices $aa^T$.

*Proof.* Induct on $\rho$; the case $\rho=0$ is empty.
- If $v^TMv=1$ for some $v$, put $a=Mv$. Then $(M-aa^T)v=a-a(a^Tv)=0$, since $a^Tv=v^TMv=1$. The range does not grow, and the kernel gains $v\notin\ker M$, so the rank drops by exactly one.
- If $M\ne0$ is alternating ($v^TMv=0$ for all $v$), take $a=Mw\ne0$ and $v$ with $a\cdot v=1$. Then $M+aa^T$ has rank at most $\rho$ (its range lies in that of $M$) and is non-alternating, so the first case applies to it at the cost of one extra term.

So each unit of rank costs at most two terms. (The classification of symmetric forms over $\mathbb F_2$ gives $\rho+1$, which is not needed.) $\square$

**Item 3.** Let $M_i$ be the matrix of $\phi_i$.
- By Lemma S, $M_{i+1}-M_i=\sum_{u\le\rho}a_ua_u^T$ with $\rho\le2r$. The steps $R_{Z^{a_u}}$ lead, by item 2, to a state $\phi''$ with $L_{\phi''}=L_{\phi_{i+1}}$.
- The states $Z^c\phi''$ realise all $2^r$ sign patterns on $\{(Mx,x)\}$, since $Z^c$ anticommutes with $(Mx,x)$ iff $c\cdot x=1$. So $\phi_{i+1}=e^{i\theta}Z^c\phi''$ for some $c$.
- If $c\ne0$, two steps $R_{Z^c}R_{Z^c}=-iZ^c$ finish.

All steps are $Z$-type, hence commuting, and each transition takes at most $2r+2$ steps. $\square$

**Remark B4 (strictness).** For any $a\ge0$ and any Clifford $U$ on $1+a$ qubits, the three states $U(|0\rangle|0^a\rangle)$, $U(|+\rangle|0^a\rangle)$, $U(|{+i}\rangle|0^a\rangle)$ are never all full-support.
- Full support of $U\phi$ means that $\Lambda=U^{-1}\{(z,0)\}$ is transversal to $L_\phi$.
- The three Lagrangians are $\ell\oplus Z_a$ for the three lines $\ell\subset\mathbb F_2^2$, and their union is the subspace $\mathbb F_2^2\oplus Z_a$, of dimension $a+2$.
- A Lagrangian $\Lambda$ of dimension $a+1$ transversal to all three meets $\mathbb F_2^2\oplus Z_a$ only in $0$. That is impossible in dimension $2a+2$.

So general lists do not become full-support lists after a Clifford, even with ancillas.

#### Proof of Theorem C

**The lift.**
- Extend $Y$ to an invertible linear map $\hat Y:\mathbb F_2^r\times\mathbb F_2^\delta\to\mathbb F_2^{L-1}$. Then $U_{\hat Y}|y,z\rangle=|\hat Y(y,z)\rangle$ is a CNOT-type Clifford, and $\tilde g:=U_{\hat Y}(g\otimes|0^\delta\rangle)=\sum_yg(y)|Yy\rangle$.
- Let $\sigma_t=\bigotimes_{u<t}|\nu_u\rangle\otimes\bigotimes_{u\ge t}|+\rangle$ on qubits $u=0,\dots,L-2$, with $|\nu\rangle=(|0\rangle+\nu|1\rangle)/\sqrt2$, the staircase product list. Then $\sigma_t(Yy)=2^{-(L-1)/2}\prod_{u<t}\nu_u^{[a_u\cdot y]}=2^{-(L-1)/2}i^{N_t(y)}$.
- With $\Pi_C$ the projector onto $\mathrm{span}\{|w\rangle:w\in C\}$,
$$\tilde g_t=2^{\delta/2}\,\Pi_C\sigma_t,\qquad \Pi_C=2^{-\delta}\sum_{h\in C^\perp}Z^h.$$
- Hence
$$G_{st}=\langle\tilde g_s|\tilde g_t\rangle=2^\delta\langle\sigma_s|\Pi_C|\sigma_t\rangle=\sum_{h\in C^\perp}\langle\sigma_s|Z^h|\sigma_t\rangle.$$

**The entries.** For $s\le t$, factor over qubits.
- For $u<s$, $\langle\nu_u|Z^{h_u}|\nu_u\rangle=\mathbf 1[h_u=0]$.
- For $u\ge t$, $\langle+|Z^{h_u}|+\rangle=\mathbf 1[h_u=0]$.
- For $s\le u<t$, $\langle+|Z^{h_u}|\nu_u\rangle=\frac{1+(-1)^{h_u}\nu_u}2$, of modulus $2^{-1/2}$ since $\nu_u=\pm i$.

So $h=0$ gives $K_{st}$. A loop $h\ne0$ contributes only when $s\le\ell_h$ and $t\ge\rho_h$. Then $h_u=0$ on $[s,\ell_h)\cup[\rho_h,t)$, and the term is $p_{\ell_h}(s)\gamma_hq_{\rho_h}(t)=(E_h)_{st}$. Entries with $s>t$ are the conjugates, which gives $E_h^*$. The supports $\{s<t\}$ of $E_h$ and $\{s>t\}$ of $E_h^*$ are disjoint from the diagonal. The norms satisfy $\|p_\ell\|^2=\sum_{j\ge0}2^{-j}\mathbf 1[j\le\ell]<2$, and the same for $q_\rho$.

Finally, $K_{st}=\prod_{u\in[s,t)}e^{i\epsilon_u\pi/4}2^{-1/2}=e^{i(\theta_t-\theta_s)}2^{-(t-s)/2}$ with $\theta_t=\frac\pi4\sum_{u<t}\epsilon_u$. So $K=D^*\,\mathrm{KMS}(2^{-1/2})\,D$ for a diagonal unitary $D$. $K$ is exactly the Gram matrix of the staircase list $(\sigma_t)$, a geodesic walk (S46060(1)). $\square$

**Addendum C1 (few small eigenvalues).** Group the loops by window, $\Gamma_{\ell\rho}=\sum_{h:\ell_h=\ell,\rho_h=\rho}\gamma_h$, and let $J$ be the number of windows with $\Gamma_{\ell\rho}\ne0$. Then $J\le\min(2^\delta-1,\binom L2)$, and at most $J$ eigenvalues of $G$ lie below $3-2\sqrt2$.

*Proof.* Each grouped term $B_{\ell\rho}=\Gamma_{\ell\rho}p_\ell q_\rho^T+\overline{\Gamma_{\ell\rho}}\,\bar q_\rho p_\ell^{*}$ is Hermitian of rank at most $2$. Its trace is $2\mathrm{Re}(\Gamma_{\ell\rho}\,q_\rho^Tp_\ell)=0$, because $p_\ell$ is supported on $[0,\ell]$ and $q_\rho$ on $[\rho,L)$ with $\rho>\ell$. So it has at most one negative eigenvalue. The sum $B$ of the $J$ terms therefore has at most $J$ negative eigenvalues, so $\lambda_{J+1}(B)\ge0$. Weyl's inequality $\lambda_{j+J}(K+B)\ge\lambda_j(K)+\lambda_{J+1}(B)$ at $j=1$ gives $\lambda_{J+1}(G)\ge\lambda_{\min}(K)\ge3-2\sqrt2$. $\square$

**Addendum C2 (the good part).** Let $V_{\rm good}$ be the image, under $c\mapsto\sum_tc_tg_t$, of the eigenvectors of $G$ with eigenvalue at least $\lambda_0=3-2\sqrt2$. Every unit $f$ in the span with $\|P_{V_{\rm good}}f\|^2\ge\eta$ has
$$\Psi_2(f)\ \ge\ \lambda_0^4\,\eta^4/L^5.$$

*Proof.* With $V$ the synthesis map and $\Phi=VV^*=\sum_t|g_t\rangle\langle g_t|$, an eigenvector $c$ of $G$ with eigenvalue $\mu$ gives $\Phi Vc=VGc=\mu Vc$, and images of different eigenspaces are orthogonal. So $\sum_t|\langle g_t|f\rangle|^2=\langle f|\Phi|f\rangle\ge\lambda_0\eta$. Apply S44140(1) to the family $(g_t)$, with $S=\sum_{s,t}|G_{st}|^2\le L^2$. $\square$

So a commuting walk span holding a vector with super-polynomially small $\Psi_2$ must hold it almost entirely in a subspace of dimension at most $J$ spanned by eigenvectors of the loop terms. Neither C1 nor C2 controls that subspace.

#### Proof of Corollary D

- By the lift, $\tilde f=2^{-\delta/2}\sum_{h\in C^\perp}\sum_tc_tZ^h\sigma_t$ lies in the span of the $k\le2^\delta L$ product stabilizer states $Z^h\sigma_t$, on $L-1$ qubits.
- S44100 with block size $b=1$ ($c_1=2^2+2=6$) gives a list $U$ of at most $K_1(k)$ unit stabilizer states whose span contains them, with Gram eigenvalues in $(\frac12,\frac32)$.
- On $\mathrm{span}\,U$ the frame operator has the eigenvalues of $G(U)$, so $\sum_{u\in U}|\langle u|\tilde f\rangle|^2\ge\frac12$, while $\|G(U)\|_F^2\le\frac94|U|$.
- S44140(1) gives $\Psi_2(\tilde f)\ge\frac{(1/2)^4}{|U|(9|U|/4)^2}=\frac1{81}|U|^{-3}$.
- Finally $\Psi_2(f)=\Psi_2(g)=\Psi_2(\tilde g)$, by Theorem B(1) and the Clifford invariance and multiplicativity of S41400(1).
- The code floor: $g$ lives on $r$ qubits, so $\Psi_2\ge2^{-r}$ by S41400(3) with $D=2^r$. $\square$

### Obstruction

**O1. Walks are the whole problem (proved, Theorem A(1)-(2)).** WALK_qp at constant $c_1$ gives SRE_qp at every $c>4c_1$, and SRE_qp at $c$ gives WALK_qp at $c$. A walk-specific proof must therefore use the rotation structure: KMS on geodesic segments, windows being single codes, loops. Generic span arguments gain nothing from passing to walks.

**O2. Frames cost a cube (proved, from S44140(1)).** A frame $U\supseteq$ span with Gram eigenvalues in $[\lambda,\Lambda]$ gives $\Psi_2\ge\lambda^4/(|U|^3\Lambda^4)$ on the span. With window $(\frac12,\frac32)$ this is $\frac1{81}|U|^{-3}$. Through frames:
- In the windowed form (frames of size $2^{A\log_2^a(2s)}$ with eigenvalues in $(\frac12,\frac32)$, as in S45301), exponent $a=2$ gives SRE_qp at $c=3A$ only. That reaches the threshold iff $A<\frac1{24\log_215}\approx0.0107$.
- In the form of S44101 ($\lambda_{\min}\ge2^{-A\log_2^a}$, and only $\lambda_{\max}\le|U|$), the bound is $\Psi_2\ge2^{-11A\log_2^a(2s)}$, so $c=11A$.
- With $a<2$, any $A$ gives S42226 for every $c>0$, since $11A\log_2^a(2s)\le c\log_2^2s+O_{A,a,c}(1)$.
- The cohesive reduction S45302 maps $(A,a)\mapsto(A+1,a)$. So frames for cohesive lists (S45301) at $a=2$ give at best $c=3(A+1)\ge3$, about $94$ times the threshold, whatever $A$ is (and $11(A+1)$ if only the S44101 form of the output is used).
- On walks, Theorem A multiplies by $4$: walk frames of size $2^{A\log_2^2L}$ give $c=12A$.

The frame program reaches S42226 only with exponent $a<2$, or with an implausibly small constant. Its existing route to the goal is through EXT_gamma (S44102), not through S42226.

**O3. Recursions must be nearly lossless (proved arithmetic; heuristic as a barrier).** Suppose a method bounds the minimum $B(L)$ of $\Psi_2$ over walk spans of length $L$ by halving, $B(2L)\ge B(L)L^{-C}$. Then $\log_2(1/B(L))\le\frac C2\log_2^2L+O(\log L)$, and through Theorem A this gives SRE_qp at $c=2C$ (plus $\epsilon$). The threshold needs $C<\frac1{16\log_215}\approx0.016$. A loss of a constant factor per level gives the polynomial bound S42221 instead.
- For the walk route, any halving argument that works for SRE_qp is within $L^{0.016}$ per level of one that proves SRE_poly.
- The quasi-polynomial target buys almost nothing over the polynomial one for recursive methods. (This is accounting, not an impossibility theorem: it does not exclude non-recursive arguments.)

**O4. Vector-blind splitting fails already on commuting walks (from existing cards).**
- The compressed chain of S40641 spans the same space as the list $\prod_{j\le k}i^{\ell_j}$ (attempt line on S39565, extent linear by S42820). That list is a commuting walk in the normal form of Theorem B, with $\epsilon=+1$ and $a_j$ the coefficient vector of $\ell_j$.
- S41402 floors every vector-blind multi-coset splitting recursion at $\log_2(1/\Psi_2)=\Omega(\sqrt s)$ on it.
- So such recursions are not even enough for commuting walks whose span is easy (linear extent).

**O5. What the commuting case still needs.**
- By C1 and C2, a commuting-walk vector with small $\Psi_2$ lives almost entirely in the at most $J$-dimensional "loop" subspace. $J$ is the number of loop windows.
- Corollary D bounds everything quasi-polynomially in the loop rank $\delta$, but with constant $72$ and only for $\delta=O(\log L)$. At $\delta=0$, C2 gives the polynomial bound $\lambda_0^4L^{-5}$ directly.
- The open case is many loops, $J$ large. This is the structure of the embedded lists of Theorem B(3), whose loop rank is about $k\,r$.

No counterexample was found. The candidates examined were T-type phases (not in short walk spans by exact rank), the $s^{-3}$ and $s^{-3.4}$ calibrations of S41480, and cyclic walks on a basis (product lists with a circulant KMS Gram). All are polynomial in the walk length, with degree at most about $3.4$ after the Gray-code embedding.

### Next

1. **The loop subspace.** $G-K$ has range in $\mathrm{span}\{p_\ell,q_\rho\}$. The synthesis images $\sum_{s\le\ell}p_\ell(s)g_s$ are explicit backward geometric averages along the walk. Decide whether they have stabilizer fidelity $\ge1/\mathrm{poly}(L)$. If they do, C2 plus a two-block S44140 argument would give a polynomial bound on commuting walks with $J=\mathrm{poly}(L)$.
2. **General rotation walks.** Extend Theorem C via the syndrome expansion of S46060's proof, where loops become subsets $S$ with $\sum_Sp_s\in L_i$. The window factorisation used the product structure of the lift; for non-commuting steps the lift is a Clifford circuit, not a product.
3. **Shorter embeddings.** Cut the factor $4$ to $1+o(1)$ by walking only inside cohesive classes ($\tau=2\log_2s+O(1)$, DFS over a spanning tree of close pairs, length $O(s\log s)$). This needs a gluing lemma for $\Psi_2$, or frames, across far classes. Frames cost the cube (O2), so a direct $\Psi_2$ gluing is the missing piece: for $f=\sum f_j$ with $f_j$ in sector sums of codes pairing with rank $\ge\log_2(64k^5)$, is $\Psi_2(f)\ge\mathrm{poly}(k)^{-1}\min_j\Psi_2(\hat f_j)$?
4. **Adversary.** Search commuting walks with many short loops (large $J$) on $r\le12$ qubits for small $\Psi_2$ on the loop subspace. Compute exactly via the $U^3$ form $\Psi_2(g)=\|g\|_{U^3}^8$ for full-support $g$ with $\mathbb E|g|^2=1$ (S41165).

### Proposed cards

The ids are suggestions from the run block S46620-S46659; the coordinator assigns the final ids. None of these was found in `ledger/cards` under the gram, conditioning and stabilizer-Renyi indexes. Card 1 overlaps S46582 (PR 195, not merged): if S46582 lands, card 1 should be stated as its strengthening, and its clause 3 dropped.

1. **S46620**, theorem. *Unit steps are Pauli rotations, geodesics are commuting rotation walks, and every list embeds in a rotation walk without Pauli corrections.*
   - Statement: for stabilizer states on $m$ qubits, (1) if $\langle\psi|\phi\rangle\ne0$ there is a commuting rotation walk $\psi=\chi_0,\dots,\chi_d=e^{i\theta}\phi$ with $d=d(\psi,\phi)$; (2) if $\langle\psi|\phi\rangle=0$ some $R_P\psi$ has $\langle R_P\psi|\phi\rangle\ne0$ and $d(R_P\psi,\phi)\le\min(m,d+1)$; (3) every list $\phi_1,\dots,\phi_k$ is, up to phases, a sublist of a rotation walk from $\phi_1$ made of at most $2k-2$ commuting segments, of length $L\le1+\sum_{i<k}\ell_i$ with $\ell_i=d_i$ for non-orthogonal neighbours and $\ell_i\le1+\min(m,d_i+1)$ otherwise; so $L\le1+(k-1)(m+1)$.
   - uses: S46060, S44620, S42229. Proof: section "Proof of Theorem 1".
2. **S46621**, question. *Q WALK_qp: is $\Psi_2$ quasi-polynomial in the length on spans of rotation walks?*
   - Statement: are there $A_1\ge1$ and $0<c_1<\frac1{32\log_215}$ such that for every $m$, every rotation walk $\psi_0,\dots,\psi_{L-1}$ ($L\ge2$) on $m$ qubits, and every unit $f\in\mathrm{span}\{\psi_t\}$, $\Psi_2(f)\ge A_1^{-1}2^{-c_1\log_2^2L}$?
   - uses: S41400, S46060.
3. **S46622**, reduction. *WALK_qp (S46621) gives SRE_qp (S42226) with constant $4c_1$; conversely SRE_qp at $c$ gives the walk bound at $c$.*
   - Statement: if WALK$(A_1,c_1)$ holds, then every unit $f$ with $\chi(f)\le s$, $s\ge2$, has $\Psi_2(f)\ge(16s^4A_1)^{-1}2^{-c_1(1+2\log_2s+\log_2\log_2(2s))^2}$. So SRE_qp holds with every $c>4c_1$, and with the threshold of S42226 when $c_1<\frac1{32\log_215}$. For any $c_1>0$, $\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ge\sqrt{(\lambda k-O(1))/c}$ for every $c>4c_1$.
   - assumes: S46621; concludes: S42226; uses: S41400, S46620, S42227. Proof: "Proof of Theorem A".
4. **S46623**, theorem. *Commuting rotation walks are exactly lists of full-support stabilizer phases: normal form $i^{\sum_{u<t}\epsilon_u[a_u\cdot y]}$, distance $\mathrm{rank}\sum a_ua_u^T$, converse embedding of length $1+(k-1)(2r+2)$, and strictness.*
   - Statement: Theorem B items 1-3, Lemma S, and Remark B4, as in Results and Proofs.
   - uses: S46060, S41400, S46620; related: S4580, S40641, S42820. Proof: "Proof of Theorem B".
5. **S46624**, theorem. *Loop formula: the Gram matrix of a commuting walk is a Kac-Murdock-Szego matrix plus one trace-free rank-two term per loop window. So at most $J$ eigenvalues lie below $3-2\sqrt2$; vectors with a good component have polynomial $\Psi_2$; and loop rank $\delta$ gives $\Psi_2\ge\frac1{81}K_1(2^\delta L)^{-3}$.*
   - Statement: Theorem C with C1 and C2, and Corollary D, as in Results.
   - uses: S46623, S46060, S44140, S44100, S41400. Proof: "Proof of Theorem C" and "Proof of Corollary D".

Not proposed as cards: the accounting O2 and O3 (one-line consequences of S44140 and of Theorem A; worth a sentence in the Description of S46622).

### Methods tried

One line per method, for `ledger/attempts/S42226-2026-12-07-walk-reduction.md`:
- Walk embedding plus qubit reduction S41400(5): **reduced**. SRE_qp follows from WALK_qp with the constant multiplied by $4$; the converse holds with constant $1$ (S46622).
- Geodesic (non-unit) steps to avoid the factor $m$ in the walk length: **stalled**. Any list is a chain of non-orthogonal geodesic pairs with no length loss, but a bound in the number of pieces alone loses the rotation structure, and a single geodesic piece already has $\Psi_2$ depending on its length.
- Far-class gluing to shorten the walk to $O(s\log s)$ (factor $1+o(1)$): **stalled**. It needs a direct $\Psi_2$ gluing across codes far in pairing rank; frames would do it, but cost the cube (O2).
- Frames to Rényi via S44140 (HF_qp, S45301, S45302): **barrier**. Exponent $a=2$ reaches the threshold only for $A<0.0107$ (windowed form), and the cohesive route gives $c\ge3$.
- Dyadic halving recursions on walks: **barrier** (accounting). The per-level loss must be at most $L^{0.016}$, which is essentially what SRE_poly needs.
- Commuting walks as full-support phase lists (normal form, distances, converse embedding): **reduced**. The commuting case of WALK_qp is SRE on spans of full-support lists, measured in $(k,r)$ (S46623).
- Loop decomposition of commuting-walk Gram matrices: **partial**. KMS plus one rank-two term per loop window; at most $J$ bad eigenvalues; polynomial on the good part; quasi-polynomial in the loop rank with constant $72$ (S46624). The loop subspace itself is not controlled.
- Adversary candidates (T-type phases, the S41480 calibrations, cyclic basis walks): **stalled**. All are polynomial in the walk length.
