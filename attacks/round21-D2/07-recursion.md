# Route 7 (round 21): recursive inequalities for $\chi(D^n_2)$

Pure reasoning only; labels **Proved / Sketch / Conjecture / False**. Notation: $D^n=D^n_2=\mathbf 1_{\Lambda_2}$, $\Lambda_2=\{\lvert x\rvert=2\}\subseteq\mathbb F_2^n$, $E=\{\lvert x\rvert\text{ even}\}$, $W_m=\mathbf 1_{\{\lvert y\rvert=1\}}$, $h$-type states $D^m+\gamma\delta_p$. For a stabilizer state $s$: $L_s$ its Lagrangian, $V_s$ its support (affine), $U_s=\pi_X(L_s)$ the direction space of $V_s$. Pauli action (P4): $(W_{(a,b)}\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$. "Cost" of a step = number of coordinates deleted.

## Plan
1. Slice/twist formalism at one vertex and at a set $S$ (exact reformulation of $\chi(D^n)$).
2. Normal form of optimal decompositions (lossless operations).
3. The Lemma-A recursion done *relatively* (no absolute bound): identify exactly what one projection costs; aim for $\chi(D^{n+c})\ge\chi(D^n)+1$ with $c$ small.
4. Straddler efficiency and multi-kill: when does one projection kill two terms; rank-metric obstruction.
5. Super-additive route via parity classes: wedge sums $D_A\oplus_0D_B$ and a straddle dichotomy.
6. The cap: why every single-kill recursion has rate $\le1/2$; the sieve barrier for "straddlers are inefficient".
7. Summary.

## 1. Slices and twists

**Lemma 1.1 (coupling; Proved).** Let $s$ be a stabilizer state on $\mathbb F_2^n$ whose support meets both $\{x_n=0\}$ and $\{x_n=1\}$. Then there is a Pauli $P$ on $n-1$ qubits (phase in $\{\pm1,\pm i\}$ included) with $s(\cdot,1)=P\,s(\cdot,0)$; its $X$-part $\bar a$ satisfies $V_s\cap\{x_n=1\}=(V_s\cap\{x_n=0\})+(\bar a,1)$. $P$ is determined modulo $\mathrm{Stab}(s(\cdot,0))$.

*Proof.* $Z_n\notin\pm L_s$, so some $Q=W_{(\bar a,1),b}\in\mathrm{Stab}(s)$ anticommutes with $Z_n$; $Qs=s$ and (P4) give $s(y,1)=\text{unit}\cdot(-1)^{b'\cdot y}s(y+\bar a,0)$, which is a Pauli applied to $s(\cdot,0)$. Two choices of $Q$ differ by an element of $\mathrm{Stab}(s)$ commuting with $Z_n$, which restricts to $\mathrm{Stab}(s(\cdot,0))$. $\square$

**Proposition 1.2 (twist formulation; Proved).** $\chi(D^n)$ is the minimum of $r_0+r_1+r_{01}$ over stabilizer states $a_l$ ($l\le r_0$), $b_l$ ($l\le r_1$), $t_l$ ($l\le r_{01}$) on $n-1$ qubits, Paulis $P_l$ and scalars with
$$D^{n-1}=\sum_{l\le r_0}\alpha_la_l+\sum_{l\le r_{01}}c_lt_l,\qquad W_{n-1}=\sum_{l\le r_1}\beta_lb_l+\sum_{l\le r_{01}}c_lP_lt_l .$$
*Proof.* Slice a decomposition by Lemma 1.1; conversely $\lvert0\rangle t+\lvert1\rangle Pt=\mathrm{C}P(\lvert+\rangle\otimes t)\sqrt2$ is a stabilizer state ($\mathrm{C}P$ is Clifford). $\square$

Hence $r\ge\chi(D^{n-1})+r_1$ and $r\ge\chi(W_{n-1})+r_0$; a recursion with gain needs the straddlers to be "inefficient". The same holds for a set $S$ of coordinates: a term is alive on an affine set $B_l\subseteq\mathbb F_2^S$ of patterns and its slices are $s_l\lvert_{x_S=\beta}=P_l(\beta)t_l$ with $\beta\mapsto P_l(\beta)$ a projective homomorphism $B_l\to$ Paulis; slices of $D^n$ are $D^{n-s}$ ($\beta=0$), $W_{n-s}$ ($\lvert\beta\rvert=1$), $\delta_0$ ($\lvert\beta\rvert=2$), $0$ otherwise (**Proved**, same proof).

**Remark 1.3 (pure counting is empty; Proved).** Any inequality using only *which* slices a term is alive on (for all $S,\beta$) and the ranks of the slices is satisfied by $r=\chi(D^{n-1})$ full-support terms: a term with $V_l=E$ is alive on every slice. Also the $X$-basis contractions $\langle\pm|^{\otimes S}$ (each term alive on a set $\Gamma_l$ of $\gamma$'s, with $\dim B_l+\dim\Gamma_l\ge s$ since the symplectic projection of $L_l$ to the $S$-qubits has dimension $\ge s$) only give $r\ge\min_\gamma\chi(D^{n-s}+\sigma_1W+\sigma_2\delta_0)$, again satisfied by full-support terms. So every gain must come from *killing* terms by non-diagonal projections (Lemma A type) — this is where the cap lives (§6).

## 2. Normal form of optimal decompositions

**Lemma 2.1 (lossless projections; Proved).** If $R\psi=\psi$ for a Pauli $R$ and $Q$ is a Hermitian Pauli anticommuting with $R$, then $\chi(\Pi_{\epsilon Q}\psi)\ge\chi(\psi)$ for both signs.

*Proof.* $Q\psi$ lies in the $-1$ eigenspace of $R$, so $\Pi_{+R}\Pi_{\epsilon Q}\psi=\tfrac12\psi$, and $\Pi_{+R}$ does not increase $\chi$. $\square$

**Corollary 2.2 (Proved).** In every optimal decomposition $D^n=\sum_{l\le r}c_ls_l$, $r=\chi(D^n)$: (a) every $s_l$ is supported in $E$, so $U_l$ consists of even vectors; (b) no $L_l$ contains a $q$ with odd $X$-weight; (c) for every coordinate $i$ no term is of the form $t\otimes\lvert\pm\rangle_i$ or $t\otimes\lvert\pm i\rangle_i$.

*Proof.* If $Z^{\otimes n}\notin\pm L_l$ pick $q\in L_l$ anticommuting with $Z^{\otimes n}$ (odd $X$-weight); the sign killing $s_l$ gives $\chi(\Pi D^n)\le r-1$, contradicting Lemma 2.1 with $R=Z^{\otimes n}$. If $s_l$ is a $-1$ eigenvector of $Z^{\otimes n}$, $\Pi_{+Z^{\otimes n}}$ kills it and fixes $D^n$. (b),(c) are restatements. $\square$

**Lemma 2.3 (Proved).** (i) $\chi(D^m+\sigma)\ge\chi(D^m)$ for any $\sigma$ supported on odd weights (restrict to $E$). (ii) $\chi(D^{m+1})=\chi(D^m+uW_m)$ for every unit $u\in\{\pm1,\pm i\}$.

*Proof of (ii).* $D^{m+1}$ lives on $E\subseteq\mathbb F_2^{m+1}$; the CNOT change of coordinates dropping $x_{m+1}$ identifies $E$ with $\mathbb F_2^m$ and $\Lambda_2(m+1)$ with $\Lambda_2(m)\cup\Lambda_1(m)$; stabilizer states supported in $E$ are exactly zero-extensions of stabilizer states on $E$. So $\chi(D^{m+1})=\chi(D^m+W_m)$. The Cliffords $Z^{\otimes m}$ and $(S^\dagger)^{\otimes m}$ (phase $(-i)^{\lvert x\rvert}$) move $u$ through all four units. $\square$

So the $X$-basis contractions $\langle\pm|_n,\langle\pm i|_n$ of $D^n$ are lossless, and the only lossy single-qubit contractions are the slices $\langle0|_n$ ($D^{n-1}$) and $\langle1|_n$ ($W_{n-1}$).

## 3. The relative Lemma-A recursion

**Lemma 3.1 (one projection = two coordinates + one junk point; Proved).** Let $Q=\pm i^{a\cdot b}X^aZ^b$ with $\lvert a\rvert$ even, $\lvert a\rvert\ge2$, and $k\ne k'$ in $\operatorname{supp}a$. Restricting $\Pi_{\epsilon Q}D^N$ to $x_k=x_{k'}=0$ gives
$$\tfrac12\big(D^{N-2}+u\,\delta_p\big),\qquad p=a+e_k+e_{k'}\ (\lvert p\rvert=\lvert a\rvert-2),\ u\in\{\pm1,\pm i\}.$$
*Proof.* $(QD)(x)=\text{unit}\cdot D(x+a)$ by (P4). On $x_k=x_{k'}=0$, $x+a\in\Lambda_2$ with $(x+a)_k=(x+a)_{k'}=1$ forces $x+a=e_k+e_{k'}$, i.e. $x=p$. $\square$

So $\lvert a\rvert=2$ leaves $D^{N-2}+u\delta_0$ (this is the Bell identity of round 4-D), $\lvert a\rvert=4$ leaves a reweighted edge, $\lvert a\rvert\ge6$ a far point. In the last two cases one more restriction $x_j=0$, $j\in\operatorname{supp}p$, removes the junk: **cost 3, clean $D^{N-3}$.**

**Lemma 3.2 (removing $\delta_0$-junk costs 2 per unit; Proved).** For $\gamma\in\mathbb C$ and a unit $v$: $\chi(D^M+\gamma\delta_0)\ge\chi(D^{M-2}+(\gamma+v)\delta_0)$. Hence $\chi(D^M+\gamma\delta_0)\ge\chi(D^{M-2t})$ for $\gamma\in\mathbb Z[i]$, $t=\lvert\operatorname{Re}\gamma\rvert+\lvert\operatorname{Im}\gamma\rvert$.

*Proof.* Contract qubits $M-1,M$ with the stabilizer bra $\langle00|+v\langle11|$ (a stabilizer functional; contraction maps stabilizer states to stabilizer states or $0$). From $D^M+\gamma\delta_0=\lvert00\rangle(D^{M-2}+\gamma\delta_0)+(\lvert01\rangle+\lvert10\rangle)W_{M-2}+\lvert11\rangle\delta_0$ one gets $D^{M-2}+(\gamma+v)\delta_0$. $\square$

A single-qubit contraction can never cancel $\delta_0$ (the only points projecting to $0$ are $0$ and $e_i\notin\Lambda_2$), so two coordinates per unit is the best a local contraction can do.

**Theorem 3.3 (relative recursion, rate $1/3$; Proved).** For every $N\ge3$:
$$\chi(D^N_2)\ \ge\ \min\Big(\Big\lceil\tfrac13\tbinom N2\Big\rceil,\ 1+\chi(D^{N-3}_2)\Big),$$
and if some optimal decomposition has a term with support inside some $\{x_j=1\}$, then $\chi(D^N)\ge1+\chi(D^{N-1})$.

*Proof.* Take an optimal decomposition, normalized by Corollary 2.2 (all $V_l\subseteq E$, all $U_l$ even).
*Case 1: some $V_l\subseteq\{x_j=1\}$.* Restricting $x_j=0$ kills $s_l$ and maps $D^N$ to $D^{N-1}$: $r-1\ge\chi(D^{N-1})$.
*Case 2: some $U_l$ contains a vector $a$ of weight $\ge4$.* Pick $b$ with $(a,b)\in L_l$ (exists since $U_l=\pi_X(L_l)$) and the sign $\epsilon$ killing $s_l$; then $r-1\ge\chi(\Pi_{\epsilon Q}D^N)\ge\chi(D^{N-3})$ by Lemma 3.1 plus one restriction.
*Case 3: otherwise.* Every $U_l$ has only weight-2 nonzero vectors, so $U_l\in\{0,\langle e_i+e_j\rangle,\langle e_i+e_j,e_j+e_k\rangle\}$ (three independent weight-2 vectors either contain two disjoint pairs, whose sum has weight 4, or form a star $e_1+e_2,e_1+e_3,e_1+e_4$ with sum of weight 4). No term is confined, so $V_l=p+U_l$ with $p_m=0$ off the at most three active coordinates and $p$ even; hence $V_l\in\{\{0\},\{0,e_i+e_j\},\{0,e_i+e_j,e_j+e_k,e_i+e_k\}\}$, each containing at most 3 points of $\Lambda_2$. Every point of $\Lambda_2$ lies in some $V_l$, so $r\ge\binom N2/3$. $\square$

**Corollary 3.4 ($\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$ for all $n\ge1$; Proved).** It suffices that $\chi(D^n)\le\tfrac13\binom{n+3}2-1$. Hand upper bound: split $[n]$ into $g=\lceil n/6\rceil$ blocks of size $\le6$; $D^n=\sum_iD_{B_i}\otimes\delta_0+\sum_{i<j}W_{B_i}\otimes W_{B_j}\otimes\delta_0$ with $\chi(D^s)\le3$ ($s\le6$) and $\chi(W_s\otimes W_t)\le\lceil s/2\rceil\lceil t/2\rceil\le9$, so $\chi(D^n)\le(9g^2-3g)/2\le(n+5)(n+3)/8$. Then $(n+5)(n+3)/8\le(n+3)(n+2)/6-1\iff(n-9)(n+5)\ge0$, fine for $n\ge9$. For $n\le8$: $\chi(D^n)\le3$ for $n\le6$ and $\le8$ for $n=7,8$ (blocks $4+3$, $4+4$: $2+2+4$), against thresholds $\ge7/3$ ($n=2$), $4$, $6,\dots,14$, $17.3$. $\square$

Hence $\chi(D^n)\ge\chi(D^{n_0})+\lfloor(n-n_0)/3\rfloor$ for all $n\ge n_0$. **Honest assessment:** rate $1/3<1/2$, so today it improves no number (e.g. from $\chi(D^7)\ge4$ it gives $\chi(D^{10})\ge5$, which the absolute bound $\lceil9/2\rceil$ already gives). Its value is that it is *relative*: any future small-$n$ value far above $(n-1)/2$ propagates. It is new as far as I can see (previously only monotonicity $\chi(D^{n+1})\ge\chi(D^n)$ was relative).

**Where the $1/3$ comes from.** Case 2 costs 3 because Lemma 3.1 leaves one junk point. Removing it for free is exactly:

**Point stability $\mathrm P(p)$:** $\chi(D^M+u\delta_p)\ge\chi(D^M)$ for all units $u$.

**Proposition 3.5 (False in general; Proved).** $\mathrm P(p)$ fails for $M=6$, $p=1^6$: $D^6+\delta_{1^6}=\mathbf 1_{\{\lvert x\rvert\equiv2\ (4)\}}$ has rank $\le2$ (mod-4 sieve) while $\chi(D^6)=3$. More generally, whenever some optimal decomposition of $D^M$ contains a term proportional to a point mass $\delta_p$, $p\notin\Lambda_2$ (e.g. a $K_6$-block $B$ tiled as $D_B=\text{sieve}-\delta_{1_B}$, 3 terms), $\chi(D^M+c\,\delta_p)\le\chi(D^M)-1$ for the matching $c$. So a far junk point of weight $\equiv2\pmod4$, $\ge6$, can genuinely *lower* the rank, and Lemma 3.1 with $\lvert a\rvert=8$ (junk weight 6) cannot be run at cost 2 in general.

**Conjecture P$_{\le2}$.** $\mathrm P(p)$ holds for $p=0$ and $p\in\Lambda_2$ (one extra origin mass, or one reweighted edge, never helps). Checked by hand for $M\le6$: for $p=0$ the slice $x_1=1$ gives $\chi\ge\chi(W_{M-1})=\lceil(M-1)/2\rceil=\chi(D^M)$; for $p=e_i+e_j$ the slice $x_m=1$, $m\notin\{i,j\}$, gives the same.

**Proposition 3.6 (Proved, conditional).** Under P$_{\le2}$, killing a term whose direction space contains a vector of weight $2$ or $4$ costs 2 coordinates; weight $\ge6$ costs 3 (clean). So P$_{\le2}$ gives $\chi(D^N)\ge1+\chi(D^{N-2})$ *unless* every non-confined, non-small term of every optimal decomposition has $U_l$ of minimum weight $\ge6$. It does not by itself give rate $1/2$.

Why P$_{\le2}$ looks hard: no local contraction cancels a point for fewer than two coordinates (remark after 3.2), and no restriction separates $\delta_0$ from a copy of $D^{M-1}$ (an affine hyperplane avoiding $0$ meets $\Lambda_2$ in a bipartite edge set, i.e. the $W_A\otimes W_B$ reduction). P$_{\le2}$ fails iff some optimal decomposition of $D^M+u\delta_0$ is shorter than $\chi(D^M)$, i.e. iff $\delta_0$ can be a "free correction" term; Proposition 3.5 shows that such free corrections do exist for far points.

**Even point stability would stop at rate $1/2$**: the Bell identity $\Pi_{-X_jX_l}D^N=\tfrac12(\lvert00\rangle-\lvert11\rangle)\otimes(D^{N-2}-\delta_0)$ says that for that $Q$ the projected state has rank *exactly* $\chi(D^{N-2}-\delta_0)$, so one kill per two coordinates is all this route can produce against a decomposition whose cheapest killing projections are of this type (§6).

## 4. Straddler efficiency = multi-kill

The twist picture and Lemma A are the same thing: straddlers at $x_n$ with a common twist, $P_lt_l=-\epsilon Pt_l$, are exactly the terms killed by $\Pi_{\epsilon Q}$, $Q=P^{-1}\otimes X_n$ (up to phase). So "straddlers are inefficient" means "one projection kills several terms". General form:

**Lemma 4.1 (group kill; Proved).** Let $Q_1,\dots,Q_t$ be commuting Hermitian Paulis with $Q_k\in-\mathrm{Stab}(s_k)$ for $t$ distinct terms of a decomposition of $\psi$ (signs absorbed), and $G=\langle Q_k\rangle$, $\Pi_G=\prod_k\tfrac12(1+Q_k)$. Then $\chi(\psi)\ge t+\chi(\Pi_G\psi)$. $\square$

**Lemma 4.2 (clean restriction; Proved).** For $D^N$: if the $X$-parts $a_k$ of the $Q_k$ are linearly independent, supported in a set $T$ of size $\tau$, and their span $U$ contains no vector of weight $2$, then $(\Pi_GD^N)\lvert_{x_T=0}=2^{-t}D^{N-\tau}$. Hence $\chi(D^N)\ge t+\chi(D^{N-\tau})$.

*Proof.* $\Pi_G=2^{-t}\sum_{g\in G}g$; $g$ has $X$-part $a_g\in U$, and $a_g=0$ only for $g=1$ (independence). For $g\ne1$, $(gD)(x)\ne0$ needs $x+a_g\in\Lambda_2$; on $x_T=0$ this forces $(x+a_g)\lvert_T=a_g$, of weight $\ge4$ — impossible. $\square$

So a *group* of $t$ killers costs $\tau$ coordinates with no junk at all; the one-term cap is not a cap for Lemma 4.1. The question is how large $t/\tau$ can be forced. Commutation is the only constraint: for a term with $U_k\supseteq\mathrm{Even}(T)$ choose a linear section $a\mapsto(a,\beta_ka)\in L_k$; $\beta_k$ is a symmetric form on $\mathrm{Even}(T)$ (isotropy of $L_k$), and
$$\omega(Q_i,Q_j)=a_i^{\mathsf T}(\beta_i+\beta_j)a_j .$$

**Theorem 4.3 (greedy isotropic kill; Proved).** Call a term $T$-rich if $U_l\supseteq\mathrm{Even}(T)$, and let $R_T$ be the number of $T$-rich terms in an optimal decomposition of $D^N$. Put $t^\ast(\tau)=\big\lfloor\tfrac12\big(\tau-\log_2(1+\binom\tau2)\big)\big\rfloor$. Then
$$\chi(D^N)\ \ge\ \min\big(R_T,\,t^\ast(\tau)\big)+\chi(D^{N-\tau}).$$
*Proof.* Choose $a_1,a_2,\dots$ for rich terms $1,2,\dots$ greedily. At step $k$ the $k-1$ commutation conditions are linear in $a_k$, leaving a subspace $S_k\subseteq\mathrm{Even}(T)$ of size $\ge2^{\tau-k}$. Forbidden: $a_k\in\mathrm{span}(a_1..a_{k-1})+(\{0\}\cup\{\text{weight }2\})$, at most $2^{k-1}(1+\binom\tau2)$ vectors. Possible while $\tau-k>k-1+\log_2(1+\binom\tau2)$, in particular for $k\le t^\ast$. Apply Lemmas 4.1, 4.2. $\square$

Examples: $\tau=64$ gives $t^\ast=26$ (rate $0.41$), $\tau=1024$ gives $502$ (rate $0.49$). Full-support terms ($V_l=E$) are $T$-rich for every $T$. **So in the regime "an optimal decomposition has $\gtrsim\tau/2$ full-support terms" the relative rate improves from $1/3$ (Thm 3.3) to $1/2-O(\log\tau/\tau)$** — but not beyond $1/2$.

**Remark 4.4 (the $1/2$ reappears as isotropy; Proved for the greedy count).** The loss of half the dimension is exactly the commutation constraint: $t$ independent vectors pairwise orthogonal for nondegenerate symmetric forms on a $(\tau-1)$-space; for a single form $M=\beta_i+\beta_j$ (all pairs) the maximum is the Witt index $\approx\tau/2$. To beat $1/2$ one needs rich terms whose forms $\beta_i$ *agree* on $\mathrm{Even}(T)$ (more generally, whose conditions $a\mapsto a_j^{\mathsf T}(\beta_j+\beta_k)a$ are linearly dependent): with identical blocks commutation is automatic and $t$ can be the dimension of a length-$\tau$ even code of minimum distance 4 (extended Hamming), $\tau-\log_2\tau-O(1)$: **rate $\to1$**.

**Proposition 4.5 (no counting forces agreement; Proved).** (i) Two rich terms $i,j$ can be killed by one Pauli with $X$-part in $\mathrm{Even}(T)$ iff $\ker(\beta_i+\beta_j)\cap\ker\sigma_{ij}\ne0$, where $\sigma_{ij}$ is the sign character on the common stabilizer elements (the ratio of eigenvalues of $s_i,s_j$ on $\{(a,\beta_ia)=(a,\beta_ja)\}$ is multiplicative because both are eigenvalues of the same Pauli group elements); so a double kill by one Pauli needs $\dim\ker(\beta_i+\beta_j)\ge2$. (ii) There are $2^{m}$ symmetric forms on $\mathbb F_2^m$ with pairwise nondegenerate differences ($(x,y)\mapsto\mathrm{Tr}(\alpha xy)$ on $\mathbb F_{2^m}$). (iii) Pigeonhole on $T$-blocks needs $r>2^{\tau(\tau-1)/2}$. So nothing *counting-based* forces two terms to share a killer or a block; whether real decompositions of $D^N$ can realise pairwise-nondegenerate Hessian differences on every $T$ is the open point.

**Conjecture 4.6 (Hessian clustering).** For every optimal decomposition of $D^N$ there are $T$ with $\tau=\lvert T\rvert\le\epsilon N$ and $\ge(\tfrac12+\delta)\tau$ $T$-rich terms admitting commuting killers (Lemma 4.1) with $X$-span of minimum weight $\ge4$ in $T$. This would give $\chi(D^{n+\tau})\ge\chi(D^n)+(\tfrac12+\delta)\tau$, i.e. rate $>1/2$, and by iterating, nothing better than linear — so for a quadratic bound one needs $t\gg\tau$, which Lemma 4.2 forbids ($t\le\dim U<\tau$). **Consequence (Proved):** Lemma 4.1+4.2 recursions are capped at rate $<1$, hence at linear bounds; a quadratic bound must use junk-carrying projections or a non-restriction final step.

## 5. Super-additivity via parity classes: wedge sums

Split $[N]=A\sqcup B$, $\lvert A\rvert=a$, $\lvert B\rvert=b$, $R=Z^{\otimes A}$. Then $D^N=\psi_++\psi_-$ with
$$\psi_+=D_A\otimes\delta_0+\delta_0\otimes D_B=:D_A\oplus_0D_B\ (\text{wedge}),\qquad\psi_-=W_A\otimes W_B .$$
Let $w(a,b)=\chi(D_A\oplus_0D_B)$, $\gamma(a,b)=\chi(W_A\otimes W_B)$.

**Proposition 5.1 (Proved).** $\max(\chi(D^a),\chi(D^b))\le w(a,b)\le\chi(D^{a+b})\le w(a,b)+\gamma(a,b)$ (restrict to $\lvert x_A\rvert,\lvert x_B\rvert$ even; restrict further to $x_B=0$; add the two parts). Also $w(a,b)$ is $\chi$ of a vertex-disjoint union of graph tiles: $\Psi_{G\sqcup H}=\Psi_G\oplus_0\Psi_H$.

**Proposition 5.2 (straddle dichotomy; Proved).** 
$$\chi(D^{a+b})\ \ge\ \min\Big\{\,w(a,b)+\gamma(a,b),\ \ 1+\min_{Q,\epsilon}\chi\big(\psi_++\epsilon Q\psi_-\big)\Big\},$$
the inner min over Paulis $Q$ with $X$-weight odd on $A$ and odd on $B$.

*Proof.* Take an optimal decomposition (terms in $E$, Cor. 2.2). If every term is an $R$-eigenvector, $\Pi_{\pm R}$ split the decomposition into decompositions of $\psi_\pm$: $r\ge w+\gamma$. Otherwise some $s_l$ has $R\notin\pm L_l$, so some $Q\in\mathrm{Stab}(s_l)$ anticommutes with $R$; $\Pi_{-Q}$ kills $s_l$ (after fixing the sign), and $\Pi_{+R}\Pi_{\epsilon Q}D=\tfrac12(\psi_++\epsilon Q\psi_-)$ because $Q\psi_\pm$ lies in the $\mp$ eigenspace of $R$ (the lossless trick of Lemma 2.1, run on the two eigencomponents). $Q$ commutes with $Z^{\otimes N}$ (so even $X$-weight) and anticommutes with $Z^{\otimes A}$. $\square$

In the second branch, $Q\psi_-$ lives on $(\alpha_A+e_i,\alpha_B+e_j)$; restricting $x_k=0$ ($k\in\alpha_A$), $x_m=0$ ($m\in\alpha_B$) leaves $D_{A-k}\oplus_0D_{B-m}+u\delta_p$, $p=(\alpha_A+e_k,\alpha_B+e_m)$ — again "two coordinates + one junk point", exactly Lemma 3.1. So the dichotomy is: **either no term straddles the $A|B$ parity split, and then $\chi$ is super-additive with the cross term $\gamma(a,b)$, or one Lemma-A step at cost 2**. With $w(a,b)$ additive this first branch would give $\chi(D^{2n})\ge2\chi(D^n)+\gamma(n,n)$, hence (with $\gamma(n,n)\ge n-1$) $\chi(D^n)=\Omega(n\log n)$; but the adversary straddles.

**Conjecture 5.3 (wedge additivity for Dicke tiles).** $w(a,b)\ge\chi(D^a)+\chi(D^b)-C$.

Consequences (Proved from 5.1): $\chi(D^{ks})\ge k\chi(D^s)-(k-1)C$, so rate $\ge(\chi(D^s)-C)/s$; with $C=0$ and $\chi(D^7)\ge4$ this is rate $4/7>1/2$ — the kind of statement this route asks for. With $C=0$, Fekete gives $\lim\chi(D^n)/n=\sup_s\chi(D^s)/s$: every proved small value becomes a proved linear slope, but superlinearity is not implied (it is equivalent to it); a superlinear conclusion needs the cross term, i.e. the first branch of 5.2.

**Proposition 5.4 (wedge additivity fails for general states; Proved).** For $\phi=\mathbf 1_{\mathbb F_2^A}-\delta_0$, $\psi=\mathbf 1_{\mathbb F_2^B}-\delta_0$ ($a,b\ge2$): $\chi(\phi)=\chi(\psi)=2$ (supports not affine) but $\phi\oplus_0\psi=\mathbf 1_{U_A}+\mathbf 1_{U_B}-2\delta_0$ has rank $\le3$. The saving comes from pooling the origin corrections; any such saving needs terms whose support contains $0$ and meets both axes, i.e. contains off-axis points that must cancel. For Dicke tiles I cannot bound the pooling: the same obstruction as Proposition 3.5 (point masses as free corrections). **Sketch-level expectation:** $C=O(1)$ per wedge, which suffices for rate $>1/2$ once some $\chi(D^s)>s/2+C$ is known; $\chi(D^7)\ge4$ is not enough unless $C=0$.

## 6. Caps and barriers for recursions

**6.1 (Proved, trivial but worth stating).** Any recursion $\chi(D^{n+c})\ge\chi(D^n)+k$ with constant $k,c$ gives only $\chi(D^n)\ge(k/c)n-O(1)$. The route's target $k/c>1/2$ is a better *linear* constant; a quadratic bound needs $k=\Omega(n)$ at $c=O(1)$, i.e. $\Theta(n)$ terms killed per $O(1)$ coordinates. By Lemma 4.2 a clean group kill has $t\le\dim U\le\tau-1$, so kill-then-restrict-to-$D^{N-\tau}$ arguments are capped at rate $<1$ even with arbitrarily clever groups. A quadratic argument must end at a state other than a smaller Dicke state (e.g. keep the junk and prove the junk costs $\Theta(n)$), or count globally.

**6.2 (the single-kill cap applies; Proved).** Theorem 3.3 and Proposition 3.6 kill one term per projection; the Bell identity shows that the projected state for $Q=X_jX_l$ has rank exactly $\chi(D^{N-2}-\delta_0)$, so against terms whose only cheap killers are of this type the per-step gain is 1 per 2 coordinates at best, and our clean version pays 3 (the junk). Lemma 4.1 is the circumvention: it is not a single-kill argument, and against Bell-matching terms (killers $X^{a}$ with $a$ a union of matched pairs, all pure $X$-type, hence pairwise commuting) it kills one term per independent min-weight-4 vector that the matchings provide inside $T$ — up to $\dim U\approx\tau-\log_2\tau$ if the matchings are rich inside $T$. So the Bell adversary, as a *model*, does not cap group kills. The cap resurfaces only through the Hessian commutation constraint (Remark 4.4), whose greedy bound is again $1/2$.

**6.3 (sieve barrier for "straddlers are inefficient"; Proved).** Let $S_n=\mathbf 1_{\{\lvert x\rvert\equiv2\ (4)\}}$, $\chi(S_n)\le2$. Everything in §1–2 holds verbatim for $S_n$ with $W_{n-1}$ replaced by $S'_{n-1}=\mathbf 1_{\{\lvert y\rvert\equiv1\ (4)\}}$ (rank $\le2$), and the Bell identity becomes $\Pi_{-X_jX_l}S_n=\tfrac12(\lvert00\rangle-\lvert11\rangle)\otimes(S_{n-2}-\mathbf 1_{\{\lvert y\rvert\equiv0\ (4)\}})$. For $n\le5$, $S_n=D^n$, and the optimal 2-term decomposition of $D^5$ has $r_0(i)=r_1(i)=0$, $r_{01}(i)=2$ at every vertex: **straddlers can be perfectly efficient**, and $\chi(D^5)=\chi(D^4)$. So a valid "straddlers are inefficient" lemma must use (a) the growth of $\chi(W_m)$ and (b) points of weight $\ge6$. Theorem 3.3 passes this test: its Case 3 counts edges (fails for $S_n$, whose small-support terms would have to cover $\binom n2+\binom n6+\dots$ points — no contradiction) and Lemma 3.1 leaves a single junk point for $D$ but a whole mod-4 class for $S_n$. Proposition 3.5 is the sieve biting back: far junk points of weight $\equiv2\pmod4$ are exactly what the sieve eats.

**6.4 (vertex additions can be free; Proved from the repo).** The record tile $K_6$ plus a pendant edge has $\chi=3=\chi(K_6)$ (`thm:tile16`): adding a vertex with a star of size 1 costs nothing. So a recursion in the number of vertices must use the star size ($n-1$ for $D^n$): a graph-level statement like $\chi(\Psi_{G+v})\ge\chi(\Psi_G)+f(\deg v)$ can only hold with $f(1)=0$; $f(d)\ge\lceil d/2\rceil-\chi(\Psi_G)$ is the trivial bound (restrict $x_v=1$).

## Summary

**Proved.**
1. Twist formulation (Prop 1.2): $\chi(D^n)$ = min of $r_0+r_1+r_{01}$ with $D^{n-1}=\sum_{R_0}+\sum c_lt_l$, $W_{n-1}=\sum_{R_1}+\sum c_lP_lt_l$ (Paulis $P_l$); multi-vertex version. Pure alive/dead counting over slices or $X$-basis contractions gives nothing (full-support terms) (Rem 1.3).
2. Normal form (Cor 2.2): optimal decompositions have all terms in the even-weight hyperplane, no odd-$X$ stabilizers, no $\lvert\pm\rangle,\lvert\pm i\rangle$ product factors; $\chi(D^{m+1})=\chi(D^m+uW_m)$ for units $u$ (Lemma 2.3).
3. Lemma 3.1: every killing projection of $D^N$ with even $X$-weight $\lvert a\rvert\ge2$ costs 2 coordinates plus one junk point of weight $\lvert a\rvert-2$; Lemma 3.2: $\delta_0$-junk costs 2 coordinates per unit.
4. **Theorem 3.3 / Cor 3.4: $\chi(D^N_2)\ge\min(\lceil\binom N2/3\rceil,1+\chi(D^{N-3}_2))$, hence $\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$ for all $n\ge1$** (relative rate $1/3$; new as a relative statement; improves no current number). Case split: confined term (cost 1), direction with a weight-$\ge4$ vector (cost 3, clean), else all supports inside 3-sets through $0$ ($\le3$ edges each).
5. **False:** point stability $\chi(D^M+u\delta_p)\ge\chi(D^M)$ fails ($M=6$, $p=1^6$: sieve). Far junk of weight $\equiv2\pmod4$ can lower rank, so the cost-2 version of Lemma 3.1 cannot be used in general.
6. Group kill (Lemmas 4.1–4.2): $t$ commuting killers with independent $X$-parts spanning a min-weight-4 space inside $T$ give $\chi(D^N)\ge t+\chi(D^{N-\tau})$, junk-free — this is *not* subject to the one-term-per-step cap. **Theorem 4.3:** $\chi(D^N)\ge\min(R_T,t^\ast(\tau))+\chi(D^{N-\tau})$, $t^\ast\approx\tau/2-\log_2\tau$, $R_T$ = number of terms whose direction space contains $\mathrm{Even}(T)$ (e.g. full-support terms). The obstruction to going beyond $1/2$ is exactly commutation of the killers, $a_i^{\mathsf T}(\beta_i+\beta_j)a_j=0$ (Hessian differences); no counting argument forces agreement (Prop 4.5).
7. Parity-split dichotomy (Prop 5.2): either no term straddles the $A|B$ parity split, and then $\chi(D^{a+b})\ge w(a,b)+\gamma(a,b)$ (super-additive with the $W\otimes W$ cross term), or a Lemma-A step at cost 2 + junk. Wedge additivity fails for general states (Prop 5.4).
8. Barriers: constant-rate recursions are linear (6.1); clean kill-and-restrict is capped at rate $<1$; the sieve shows straddlers can be perfectly efficient at $n\le5$ and any inefficiency lemma must use $\chi(W_m)\to\infty$ and weight-$\ge6$ points (6.3); adding a pendant vertex can be free (6.4).

**Conjectures.** P$_{\le2}$ (one extra $\delta_0$ or reweighted edge never helps) — would give cost 2 for directions with weight-2/4 vectors. 4.6 (Hessian clustering) — would give rate $>1/2$. 5.3 (wedge additivity $w(a,b)\ge\chi(D^a)+\chi(D^b)-C$) — with $C=0$ and $\chi(D^7)\ge4$ gives rate $4/7$.

**What failed and why.** No recursion with $k/c>1/2$ was proved. Single-kill recursions are capped at $1/2$ by the Bell identity and in the clean version pay $3$ per kill because the junk point cannot be removed for free (and sometimes genuinely lowers rank, item 5). Group kills circumvent the single-kill cap, but a generic-Hessian greedy count lands back at $1/2$ (isotropy / Witt index).

**Most promising next step.** Structure of Hessians in optimal decompositions: show that among the $\Theta(n^2)$ terms, many $T$-rich terms have *equal* (or aligned low-rank-difference) Hessian blocks on some small $T$ — then Theorem 4.3's greedy upgrades to rate $\to1$ locally. Caveat and test case: in the known tilings every term lives on one block (all other coordinates frozen at $0$), so for any $T$ only the $\le3$ terms of blocks containing $T$ are $T$-rich, and their Hessians take only the two values $0$ and $\mathrm{Hess}(e_2)$; Theorem 4.3 is weak there because $R_T$ is small, not because of commutation. A useful sub-question is therefore the trade-off: small $R_T$ for all small $T$ forces terms with small or block-confined supports, which should be attackable by the edge-covering count of Theorem 3.3 (Case 3) upgraded from "supports in 3-sets" to "supports in $s$-sets" (each covers $\le\binom s2$ edges, and rank-$r$ tiles on $s$-sets cover $\le f(r)$ edges — route 5's bound).
