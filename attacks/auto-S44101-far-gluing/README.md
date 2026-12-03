# auto-S44101-far-gluing (agent E, run 50, 2026-12-03)

**Claim.** Card S44101 (Conj HF_qp). Goal chain S44102 -> S39565 -> S41811 -> S41800.

**Method.** Combine the two routes now on main. S45180 merges classes of Lagrangians and controls cross Gram blocks by sector counts (its Lemma B); S45220 frames geodesic chains. Here: classes that are pairwise far in the pairing rank $a(K_P,K_{P'})$ of their common intersections glue additively, with frames inside each class built sector by sector on logical qubits. Aim: localise HF_qp to cohesive families of Lagrangians, and frame far unions of geodesic chains.

**Card ids reserved:** S45300-S45339.

## Log

- Run 50 start: S45180 and S45220 merged to main; PR 162 (S43742) holds S45260-S45299.
- The two routes glue without multiplying sizes: the codimension of a merged class costs nothing if its frame is built sector by sector on logical qubits instead of as a full basis of the sector sum. What is left is the cohesive core (section 01).
- Referee `01-referee-S45300`: Correct with minor fixes; required fix (classes of codimension 0) applied after Lemma 4. S45300 and S45302 refereed.

# 01-gluing

## Far classes glue additively; HF_qp localises to cohesive families (S45300, S45302)

**Notation** (as in [[S45180]]). Paulis modulo phases are vectors of $\mathbb F_2^{2n}$ with the symplectic form $\omega$. For a unit stabilizer state $\phi$, $L_\phi$ is its stabilizer group modulo phases, a Lagrangian ([[S44620]]). For isotropic $K$ of dimension $n-c$, the $K$-sectors are the $2^{n-c}$ joint eigenspaces of commuting Hermitian Paulis over a basis of $K$, each of dimension $2^c$. For isotropic $K_1,K_2$, $a(K_1,K_2)$ is the rank of the pairing $\omega:K_1\times K_2\to\mathbb F_2$. $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$; for Lagrangians $a(\Lambda,\Lambda')=D(\Lambda,\Lambda')$ (the kernel of $\Lambda'\to\Lambda^*$ is $\Lambda'\cap\Lambda^\perp=\Lambda'\cap\Lambda$).

A *frame* for a list $X$ of vectors is a finite set $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$; its *window* is an interval containing every eigenvalue of the Gram matrix of $U$.

**Definitions.** Let $X=(s_1,\dots,s_t)$ be unit stabilizer states on $n$ qubits and $\mathcal L(X)$ the set of distinct $L_{s_i}$. For $\emptyset\ne P\subseteq\mathcal L(X)$ put $K_P=\bigcap_{\Lambda\in P}\Lambda$ (isotropic). For $\tau>0$:
- a partition $\mathcal P$ of $\mathcal L(X)$ is *$\tau$-far* if $a(K_P,K_{P'})\ge\tau$ for all distinct $P,P'\in\mathcal P$;
- $X$ is *$\tau$-cohesive* if the only $\tau$-far partition of $\mathcal L(X)$ is the one with a single class.

Every list with one Lagrangian is cohesive. If the graph on $\mathcal L(X)$ with edges $D(\Lambda,\Lambda')<\tau$ is connected, $X$ is $\tau$-cohesive: for a partition into $P_1,P_2,\dots$ some edge $\Lambda\in P_1$, $\Lambda'\notin P_1$ joins two classes, and $a(K_{P_1},K_{P'})\le a(\Lambda,\Lambda')<\tau$ by Lemma 1(a).

Put $\tau_k=\log_2(64k^5)$.

**Lemma 1.** (a) If $K_1'\subseteq K_1$ then $a(K_1',K_2)\le a(K_1,K_2)$. (b) A $\tau$-far partition with the largest number of classes has every class $\tau$-cohesive (as the sublist of the members whose Lagrangian is in that class).

*Proof.* (a) The pairing on $K_1'\times K_2$ is a restriction of the pairing on $K_1\times K_2$; restricting a bilinear form does not raise its rank. (b) If a class $P$ had a $\tau$-far partition $P=Q_1\sqcup\dots\sqcup Q_r$ with $r\ge2$, replace $P$ by $Q_1,\dots,Q_r$. Pairs $Q_i,Q_j$ are far by assumption. For another class $P'$: $K_{Q_i}\supseteq K_P$, so $a(K_{Q_i},K_{P'})\ge a(K_P,K_{P'})\ge\tau$ by (a). The new partition is $\tau$-far with more classes, a contradiction. $\square$ (The induction below uses only the case of one class, which is the definition of cohesive; (b) explains why the leaves of the recursion are exactly the cohesive pieces.)

**Lemma 2 (logical lists).** Let $K$ be isotropic of dimension $n-c$ and $\Pi_\sigma$ one $K$-sector. There is a Clifford unitary $E$ and a computational basis state $|b\rangle$ on $n-c$ qubits with $E\,\mathrm{ran}\,\Pi_\sigma=\mathbb C^{2^c}\otimes|b\rangle$. A unit stabilizer state $\phi$ in $\mathrm{ran}\,\Pi_\sigma$ has $L_\phi\supseteq K$ and $E\phi=\phi'\otimes|b\rangle$ (up to phase) with $\phi'$ a unit stabilizer state on $c$ qubits; conversely $E^\dagger(\phi'\otimes|b\rangle)$ is a unit stabilizer state in $\mathrm{ran}\,\Pi_\sigma$ for every stabilizer $\phi'$. For $\phi,\psi$ in the sector, $D(L_{\phi'},L_{\psi'})=D(L_\phi,L_\psi)$, and for $K\subseteq K_1,K_2$ isotropic, $a$ is unchanged on passing to $K_i'$, the images of $E(K_i)$ on the first $c$ qubits.

*Proof.* The symplectic group acts transitively on isotropic subspaces of a given dimension and every symplectic map is the action of a Clifford, so some Clifford $E_0$ sends $K$ to $\langle Z_{c+1},\dots,Z_n\rangle$; it maps the sector to a joint eigenspace of $\pm Z_{c+1},\dots,\pm Z_n$, which is $\mathbb C^{2^c}\otimes|b\rangle$; put $E=E_0$. A stabilizer state in the sector is a $\pm1$ eigenvector of every Pauli over $K$, so $K\subseteq L_\phi$; then $E(L_\phi)\supseteq\langle Z_{>c}\rangle$, and a Lagrangian containing $\langle Z_{>c}\rangle$ is $\Lambda'\oplus\langle Z_{>c}\rangle$ with $\Lambda'$ Lagrangian on the first $c$ qubits; so $E\phi=\phi'\otimes|b\rangle$ with $L_{\phi'}=\Lambda'$. The converse is clear. Intersections split the same way, so $\dim(L_\phi\cap L_\psi)=\dim(L_{\phi'}\cap L_{\psi'})+(n-c)$ and $D$ is unchanged. For isotropic $K_i\supseteq K$ we have $K\subseteq K_i\subseteq K^\perp$, and $E(K^\perp)=\mathbb F_2^{2c}\oplus\langle Z_{>c}\rangle$, so $E(K_i)=K_i'\oplus\langle Z_{>c}\rangle$; $\langle Z_{>c}\rangle$ pairs trivially with both, so $a(K_1,K_2)=a(K_1',K_2')$. $\square$

**Lemma 3 (gluing step).** Let $k\ge1$, $\varepsilon=\frac1{8k}$, and let $X$ be a list of at most $k$ unit stabilizer states with a $\tau_k$-far partition $\mathcal P$. For $P\in\mathcal P$ let $X_P$ be the members with Lagrangian in $P$, $S_P$ the set of $K_P$-sectors that contain a member of $X_P$, $s_P=|S_P|$, and $V_P=\sum_{\sigma\in S_P}\mathrm{ran}\,\Pi^{K_P}_\sigma$. If each $X_P$ has a frame $W_P\subseteq V_P$ with window $[\alpha,\beta]$, $\beta\ge\alpha>0$, then the list $W$ obtained by concatenating the $W_P$ is a frame for $X$ with window $[\alpha-\varepsilon\beta,\ \beta(1+\varepsilon)]$.

*Proof.* Spans: $\mathrm{span}\,X=\sum_P\mathrm{span}\,X_P\subseteq\mathrm{span}\,W$. Write $W_P$ also for the synthesis map $c\mapsto\sum_{u\in W_P}c_uu$; then $\|W_P\|^2=\lambda_{\max}(W_P^*W_P)\le\beta$. The Gram matrix of $W$ is $G=B+E$ with $B$ block diagonal, blocks $W_P^*W_P$, and $E$ the off-diagonal blocks $E_{PP'}=W_P^*W_{P'}$. Since $W_P=\Pi_{V_P}W_P$,
$$\|E_{PP'}\|=\|W_P^*\Pi_{V_P}\Pi_{V_{P'}}W_{P'}\|\le\beta\,\|\Pi_{V_P}\Pi_{V_{P'}}\|\le\beta\sqrt{s_Ps_{P'}}\,2^{-a(K_P,K_{P'})/2}\le\beta\sqrt{s_Ps_{P'}}\,2^{-\tau_k/2},$$
by Lemma B of [[S45180]] (`attacks/auto-S44101-codimension-merges/README.md#01-codimension`), which holds for any two isotropic subspaces and sector sets. Each member lies in exactly one class and, being a stabilizer state with $K_P\subseteq L_s$, in exactly one $K_P$-sector, so $\sum_Ps_P\le|X|\le k$; also $|\mathcal P|\le k$. By Cauchy–Schwarz,
$$\sum_{P'\ne P}\sqrt{s_Ps_{P'}}\le\sqrt{s_P}\sqrt{|\mathcal P|}\Big(\sum_{P'}s_{P'}\Big)^{1/2}\le k^{3/2},$$
and $2^{-\tau_k/2}=\frac18k^{-5/2}$, so every block row sum $\sum_{P'\ne P}\|E_{PP'}\|$ is at most $\beta/(8k)=\varepsilon\beta$. For a Hermitian block matrix, $\|E\|$ is at most the norm of the symmetric nonnegative matrix $(\|E_{PP'}\|)$ (bound $|\langle x,Ey\rangle|\le\sum\|E_{PP'}\|\|x_P\|\|y_{P'}\|$), which is at most its largest row sum. By Weyl's inequality every eigenvalue of $G$ lies within $\varepsilon\beta$ of the spectrum of $B$, which lies in $[\alpha,\beta]$. $\square$

**Lemma 4 (frames sector by sector).** Let $P$ be a class as in Lemma 3, $c=\mathrm{codim}\,K_P$, and for $\sigma\in S_P$ let $X'_{P,\sigma}$ be the logical list on $c$ qubits (Lemma 2) of the members of $X_P$ in sector $\sigma$. If each $X'_{P,\sigma}$ has a frame $W'_\sigma$ with window $[\alpha,\beta]$, then $W_P=\bigcup_\sigma E_\sigma^\dagger(W'_\sigma\otimes|b_\sigma\rangle)$ is a frame for $X_P$, contained in $V_P$, with window $[\alpha,\beta]$.

*Proof.* By Lemma 2 each $E_\sigma^\dagger(u'\otimes|b_\sigma\rangle)$ is a unit stabilizer state in $\mathrm{ran}\,\Pi_\sigma$, and $E_\sigma^\dagger(\cdot\otimes|b_\sigma\rangle)$ is an isometry, so the members in sector $\sigma$ lie in the span of the image of $W'_\sigma$, with the same Gram matrix. Distinct sectors are orthogonal, so the Gram matrix of $W_P$ is block diagonal with these blocks. $\square$

*The case $c=0$* (referee fix 1). If $\mathrm{codim}\,K_P=0$, then $K_P$ is a Lagrangian, $P$ has one Lagrangian, and each sector $\sigma\in S_P$ is a ray, spanned by one unit stabilizer state $u_\sigma$; every member in that sector is a multiple of $u_\sigma$. Then $W_P=\{u_\sigma:\sigma\in S_P\}$ is an orthonormal frame for $X_P$ inside $V_P$, with window $[1,1]$, and no logical list on $0$ qubits is formed. Below, Lemma 4 and the hypotheses are used only for classes with $c\ge1$, and classes with $c=0$ are framed this way; since $[1,1]\subseteq[\alpha_j,\beta_j]$ for every $j$ and $|W_P|=s_P\le|X_P|\le|X_P|F$, the induction and item 2 go through unchanged.

**Theorem (S45300).** Let $k\ge1$ and $F\ge1$.
1. Suppose every $\tau_k$-cohesive list of at most $k$ unit stabilizer states, on any number of qubits, has a frame of at most $F$ states with window $[\frac12,\frac32]$. Then every list $X$ of at most $k$ unit stabilizer states, on any number of qubits, has a frame of at most $|X|\,F$ states with window $[\frac14,2]$.
2. If $|X|\le k$ and $\mathcal L(X)$ has a $\tau_k$-far partition each of whose classes can be ordered as a geodesic chain ($D(\Lambda_1,\Lambda_r)=\sum_{i<r}D(\Lambda_i,\Lambda_{i+1})$), then $X$ has a frame of at most $k\cdot2^{24\log_2(2k)\log_2(6k\log_2(2k))}$ unit stabilizer states with window $[\frac5{16},\frac{27}{16}]$.

*Proof of 1.* Put $\varepsilon=\frac1{8k}$, $\beta_j=\frac32(1+\varepsilon)^j$, $\alpha_0=\frac12$, $\alpha_j=\alpha_{j-1}-\varepsilon\beta_{j-1}$; $\alpha_j$ decreases and $\beta_j$ increases. We show by induction on $\ell\ge1$: every list $X$ of at most $k$ unit stabilizer states with $|\mathcal L(X)|\le\ell$ has a frame of at most $|X|F$ states with window $[\alpha_{\ell-1},\beta_{\ell-1}]$.
- Take a $\tau_k$-far partition $\mathcal P$ of $\mathcal L(X)$ with the most classes. If $|\mathcal P|=1$, $X$ is $\tau_k$-cohesive and the hypothesis gives $F\le|X|F$ states with window $[\frac12,\frac32]\subseteq[\alpha_{\ell-1},\beta_{\ell-1}]$. This covers $\ell=1$.
- If $|\mathcal P|\ge2$, every class has at most $\ell-1$ Lagrangians. Classes with $\mathrm{codim}\,K_P=0$ are framed by the case $c=0$ after Lemma 4. For the other $P\in\mathcal P$ and $\sigma\in S_P$, the logical list $X'_{P,\sigma}$ has at most $k$ members and, by Lemma 2 ($\Lambda\mapsto\Lambda'$ is injective on Lagrangians containing $K_P$), at most $\ell-1$ distinct Lagrangians. By induction it has a frame of at most $|X'_{P,\sigma}|F$ states with window $[\alpha_{\ell-2},\beta_{\ell-2}]$. Lemma 4 gives frames $W_P\subseteq V_P$ with that window and $\sum_{P}|W_P|\le\sum_{P,\sigma}|X'_{P,\sigma}|F=|X|F$; Lemma 3 gives the window $[\alpha_{\ell-2}-\varepsilon\beta_{\ell-2},\beta_{\ell-2}(1+\varepsilon)]=[\alpha_{\ell-1},\beta_{\ell-1}]$.

Since $\ell\le|X|\le k$: $\beta_{\ell-1}\le\frac32e^{1/8}<1.70$ and $\alpha_{\ell-1}\ge\frac12-(k-1)\varepsilon\cdot1.70>\frac12-0.2125>\frac14$. $\square$

*Proof of 2.* Apply Lemma 3 once to the given partition; classes with $\mathrm{codim}\,K_P=0$ are framed by the case $c=0$ after Lemma 4, the others as follows. In a metric space, if $D(x_1,x_r)=\sum_{i<r}D(x_i,x_{i+1})$ then $D(x_i,x_j)=\sum_{i\le m<j}D(x_m,x_{m+1})$ for $i<j$ (otherwise the triangle inequality makes $D(x_1,x_r)$ smaller), so every subsequence of a geodesic chain is a geodesic chain. By Lemma 2 the distinct Lagrangians of a logical list $X'_{P,\sigma}$ are images of a subsequence of the chain of $P$, with the same distances; so they form a geodesic chain, and [[S45220]](3) gives a frame of at most $2^{24\log_2(2t)\log_2(6t\log_2(2t))}$ states, $t=|X'_{P,\sigma}|\le k$, with window $(\frac12,\frac32)$. The bound increases with $t$ and there are at most $\sum_Ps_P\le k$ logical lists. Lemmas 4 and 3 give the window $[\frac12-\frac3{16k},\frac32(1+\frac1{8k})]\subseteq[\frac5{16},\frac{27}{16}]$. $\square$

**Reduction (S45302).** Conjecture HF_qp^coh (S45301): there are constants $A\ge1$, $a\ge1$ such that for every $k\ge1$, every $\tau_k$-cohesive list of at most $k$ unit stabilizer states, on any number of qubits, has a frame of at most $2^{A\log_2^a(2k)}$ unit stabilizer states with window $[\frac12,\frac32]$. It implies HF_qp ([[S44101]]) with constants $(A+1,a)$.

*Proof.* Given $t$ stabilizer states (nonzero by definition), normalise them (spans do not change) and put $k=t$. Item 1 with $F=2^{A\log_2^a(2k)}$ gives a frame of at most $k\,2^{A\log_2^a(2k)}\le2^{(A+1)\log_2^a(2k)}$ states, since $\log_2k\le\log_2^a(2k)$, and $\lambda_{\min}\ge\frac14\ge2^{-(A+1)\log_2^a(2k)}$, since $(A+1)\log_2^a(2k)\ge2$. $\square$

**What it gives.**
- Frame sizes add over far classes, with no factor for the codimension of the merged codes. In [[S45180]] a class with common code of codimension $c$ paid $2^c$ (a full basis of its sectors), and that is what made long chains cost $k^{\Theta(k)}$. Here the class is framed on its logical qubits.
- HF_qp localises: it is enough to frame $\tau_k$-cohesive lists, $\tau_k=\log_2(64k^5)=5\log_2(2k)+1$. A list whose close-pair graph (edges $D<\tau_k$) is connected is cohesive, so the core is the obstruction of the stalled attempt of run 48 (a family with small common intersection held together by close pairs), now stated as a conjecture (S45301) with a proved reduction to the goal chain.
- Item 2 frames far unions of geodesic chains, of any lengths. Example: $n\ge m+\tau_k$; class $A$ consists of the product Lagrangians that are $X$-type on qubits $1..j$ and $Z$-type elsewhere ($j=0..m$), so $K_A\supseteq\langle Z_{m+1},\dots,Z_n\rangle$; class $B$ is the image of such a chain under a Clifford on qubits $1..m$, with $X$-type on qubits $m+1..n$, so $K_B\supseteq\langle X_{m+1},\dots,X_n\rangle$ and $a(K_A,K_B)\ge n-m\ge\tau_k$. With $2m+2$ distinct Lagrangians and $m$ of order $k$, [[S45180]] gives only $k^{\Theta(k)}$, and [[S45220]] needs the whole family on one geodesic or in one interval with a common adapted basis, which this example need not satisfy (not checked for any particular $C$).

**What it does not give.**
- Nothing about cohesive lists beyond what is already known: one Lagrangian (trivial), at most $\log_2^{a-1}(2k)$ Lagrangians ([[S45180]]), or a geodesic chain ([[S45220]]).
- The threshold is in terms of the pairing rank of the common codes $K_P$, which can be much smaller than the pairwise distances; two classes of pairwise far Lagrangians need not be far as classes.
- The window hypothesis $[\frac12,\frac32]$ in S45301 is stronger than the bare $\lambda_{\min}$ bound of HF_qp; the gluing needs an upper bound on the Gram spectrum of the pieces.


