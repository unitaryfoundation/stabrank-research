# Route 48: fresh-eyes idea round on the lower bound

Agent log, 2026-09-26 (routes 19/30/34 agent). Pure reasoning; one literature query (below). Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

**Constraints from the synthesis (`41` §3).** A valid method must:
- (Q) use phase quantisation (route 10: the border rank of $D^n_2$ is 1);
- (W6) see weights $\ge6$ (route 31: on weights $\le4$, $D$ equals the rank-2 sieve);
- (C) not be a congruence/inertia invariant;
- (T) allow the known decompositions: $K_5$, $K_6$ sieves, the $120/19$ tile, and $\chi(D^n_2)\le0.079n^2$.

Excluded families: restriction/projection potentials, flattenings/inertia, 2-adic/ultrametric hitting, Gram conditioning of (W)/(W$_5$) type, junk counting.

## Plan
Five ideas, each with a quick feasibility test:
1. The stabilizer fourth moment (Pauli-spectrum $\ell^4$, i.e. stabilizer Rényi-2 purity) as a rank certificate.
2. Random-Clifford sketches and anti-concentration.
3. Torus (weight-grading) degeneration: initial forms.
4. Multiplicative (Hadamard-product) symmetries of $D$.
5. Symmetric / Young-subgroup shell profiles.

Idea 1 is the one I develop.

## Idea 1: the stabilizer fourth moment

For a unit vector $\psi$ put $\Xi_\psi(P)=\langle\psi|P|\psi\rangle$ over the $4^n$ Pauli strings, and
$$\mathsf M(\psi)=2^{-n}\sum_P\Xi_\psi(P)^4\in(0,1],$$
the "stabilizer purity"; $-\log_2\mathsf M$ is the stabilizer Rényi-2 entropy.
- Stabilizer states have $\mathsf M=1$: $\Xi=\pm1$ on a Lagrangian subgroup $L$, $0$ elsewhere. **This is exactly phase quantisation (Q).** Complex-Gaussian "border" states are not stabilizer states, so $\mathsf M$ is not semicontinuous along route 10's family.
- $\mathsf M$ is Clifford-invariant but is a quartic, not a congruence (inertia) invariant (C).

**Conjecture $\mathsf M_C$.** $\mathsf M(\psi)\ge c\,\chi(\psi)^{-C}$ for all $\psi$.

### 1.1 The value for $D^n_2$ (Proved, leading order; hand computation)

Write $P=X^aZ^b$. Then $\Xi_D(P)$ (unnormalised) is $\sum_{x\in\Lambda_2,\,x+a\in\Lambda_2}(\pm1)^{b\cdot x}$, which is nonzero only for $\lvert a\rvert\in\{0,2,4\}$.
- $a=0$: $\Xi=K_2(\lvert b\rvert)=\tfrac12((n-2\lvert b\rvert)^2-n)\approx\tfrac n2(g^2-1)$ with $g$ standard normal. So $\sum_b\Xi^4\approx2^n\frac{n^4}{16}E(g^2-1)^4=2^n\cdot\tfrac{60}{16}n^4=3.75\cdot2^nn^4$.
- $a=e_i+e_j$: the pairs $(x,x+a)$ are $\{e_i+e_k,e_j+e_k\}$, so $\Xi=((-1)^{b_i}+(-1)^{b_j})\sum_{k\ne i,j}(-1)^{b_k}$. Its fourth moment is $\tfrac12\cdot16\cdot3n^2=24n^2$. Summed over $\binom n2$ choices of $a$: $12\cdot2^nn^4$.
- $\lvert a\rvert=4$: $\Xi=((\sum_ts_t)^2-4)/2$ over the 4 signs, taking the value $6$ with probability $2/16$ and $-2$ with probability $6/16$ (else 0). So $E\Xi^4=162+6=168$. Times $\binom n4$: $7\cdot2^nn^4$.
- **Check:** the same bookkeeping for $\sum\Xi^2$ gives $2^n(\tfrac{n^2}2+n^3+\tfrac{n^4}4)\approx2^nN^2$, which is purity.

Hence, with $N=\binom n2$ and normalising by $N^4$:
$$\mathsf M(D^n_2)\approx\frac{22.75\cdot16}{n^4}=\frac{364}{n^4}=\frac{91}{N^2}.$$

**Consequence.** Under $\mathsf M_C$, $\chi(D^n_2)\ge(c\,n^4/364)^{1/C}$. **This is super-linear iff $C<4$**, e.g. $n^{4/3}$ for $C=3$.

### 1.2 Tests

- **(T) known decompositions.** $\chi\le0.079n^2$ needs $364/n^4\ge c(0.079n^2)^{-C}$, which holds for $C\ge2$ with moderate $c$.
  - The $120/19$ tile state (120 edges, rank $\le19$) has $\mathsf M\approx\alpha/120^2$ with $\alpha=O(10^2)$ by the same bookkeeping, far above $19^{-3}$.
  - $W_n$: $\mathsf M(W_n)\approx7/n^2$ (same bookkeeping: $a=0$ gives $3/n^2$, $\lvert a\rvert=2$ gives $4/n^2$) and $\chi=n/2$. Fine for $C\ge2$.
- **(W6) sees weights $\ge6$ (Sketch).** Consider the full sieve state $S=\mathbf 1_{V\cap\{e_2\text{ odd}\}}\propto\hat s_1-\hat s_2$ (rank 2), where the two terms are nearly orthogonal (Gauss-sum overlap $\approx2^{-(n-1)/2}$) and have different Lagrangians. It has $\mathsf M(S)\approx\tfrac1{16}(1+1)=\tfrac18$. $D$ and $S$ agree on weights $\le4$, but $\mathsf M(D)\approx364/n^4\ll\mathsf M(S)$. **$\mathsf M$ detects the junk at weights $\ge6$.**
- **Necessary exponent (Sketch).** Let $\psi_r=r^{-1/2}\sum_{l\le r}\hat s_l$ with pairwise nearly orthogonal terms and pairwise nearly disjoint Lagrangians. Then $\Xi\approx\tfrac1r\sum_l\pm\mathbf 1_{L_l}$ plus cross terms, which are spread thin ($\ell^2$ mass $2^n$ over $\ge2^{2n-d}$ Paulis). So $\mathsf M(\psi_r)\approx r\cdot r^{-4}=r^{-3}$. If $\chi(\psi_r)=r$ (true generically; not proved), then **$C\ge3$ is necessary**.

So the useful window is $3\le C<4$, giving $\chi(D^n_2)\ge n^{4/C}$ up to constants, between $n^{1+\epsilon}$ and $n^{4/3}$.

### 1.3 The first obstacle: $\mathsf M_C$ implies exponential $T$-rank (Proved implication)

$\mathsf M(T)=\tfrac12(1+\tfrac14+\tfrac14)=\tfrac34$ for $\lvert T\rangle=\lvert0\rangle+e^{i\pi/4}\lvert1\rangle$, and $\mathsf M$ is multiplicative. So $\mathsf M(T^{\otimes k})=(3/4)^k$, and $\mathsf M_C$ gives $\chi(T^{\otimes k})\ge c'(4/3)^{k/C}$. This is exponential, even when restricted to states of polynomial rank (take $k=\log n$).

**Any constant-exponent version of $\mathsf M_C$, even restricted to poly-rank states, settles the exponential $T$-rank problem.** No general proof is to be expected from within this project.

**Literature check.** I found no known inequality bounding $\mathsf M_2$ above by a multiple of $\log\chi$. A search snippet cited "SRE $\le2\log$(robustness)" (Leone et al.), which is about robustness, not rank. **Unverified**; one query only.

### 1.4 Partial results toward a decomposition-specific version

Since the general $\mathsf M_C$ is out of reach, the realistic target is $\mathsf M(\psi)\ge r^{-C}$ for the given decomposition, using its structure.

**Lemma 1.4a (collision identity; Proved).** For a Lagrangian $L$ with stabilizer basis $\{s_\sigma\}$,
$$\sum_{P\in L}\Xi_\psi(P)^2=2^n\,\mathrm{Coll}_L(\psi),\qquad\mathrm{Coll}_L(\psi)=\sum_\sigma\lvert\langle s_\sigma|\psi\rangle\rvert^4,$$
by Parseval on the group $L$. Hence $\mathsf M(\psi)\ge\mathrm{Coll}_L(\psi)^2$ (Cauchy–Schwarz on $L$). In particular $\mathsf M\ge F(\psi)^4$ ($F$ = stabilizer fidelity). For $D$ this gives only $\mathsf M\ge(7/N)^4$, far below $91/N^2$: $D$'s large fourth moment is spread over many Lagrangians.

**Lemma 1.4b (Proved, conditional on inputs).** Let $\psi=\sum_{l\le r}c_ls_l$ with term Lagrangians $L_l$.
- (i) If $\sum_l\mathrm{Coll}_{L_l}(\psi)\ge1/r$ ("collision hypothesis"), then $\mathsf M(\psi)\ge r^{-4}$ (each Pauli is counted at most $r$ times).
- (ii) If in addition the $L_l$ are pairwise almost disjoint (all overlaps a negligible fraction), then $\mathsf M(\psi)\ge r^{-3}$.

*Proof.* $\sum_P\Xi^4\ge\frac1{\mathrm{mult}}\sum_l\sum_{P\in L_l}\Xi^4\ge\frac{2^n}{\mathrm{mult}}\sum_l\mathrm{Coll}_l^2\ge\frac{2^n}{\mathrm{mult}\cdot r}\big(\sum_l\mathrm{Coll}_l\big)^2$. Here $\mathrm{mult}\le r$ in (i) and $\approx1$ in (ii). $\square$

Both hypotheses are tight on the orthogonal sums $\psi_r$ of 1.2. **But (i) alone gives exponent 4, exactly the linear threshold for $D$** ($\chi\ge(N^2/91)^{1/4}\approx0.37n$). And (ii) fails for the relevant decompositions. In sieve tilings all terms' Lagrangians contain the large common subgroup $\langle Z_j:\ j\notin S_l\rangle$, so a typical $Z$-type Pauli lies in almost every $L_l$.

**Test against the tiling (hand check).** The tiling decomposition has $r\approx0.079n^2$ and $\mathsf M(D)\approx364/n^4\approx2.3\,r^{-2}$. Real decompositions sit at exponent **2**, well inside the window. So the fourth moment is not tight on them, and a proof has to cope with the heavy overlap of Lagrangians (shared $Z$-subgroups) that real decompositions exhibit.

**Verdict on Idea 1.**
- It is genuinely outside the capped families: quartic, Clifford-invariant, uses quantisation, sees weights $\ge6$.
- **It is super-linear for $D$ iff an $\mathsf M$–rank inequality with exponent $C<4$ holds**, and $C\ge3$ is forced.
- Its general form implies exponential $T$-rank lower bounds (1.3), so it is a reformulation into the central open problem of magic theory, not a shortcut.
- A decomposition-specific proof would need Lemma 1.4b(ii) without disjointness, i.e. control of the cross terms $\langle s_l|P|s_m\rangle$ on the shared $Z$-subgroups. That is Gram-type information again, now at fourth order.
- **Status: open, promising as a reformulation, no proof.**

## Idea 2: random-Clifford sketches and anti-concentration

Apply a uniformly random diagonal Clifford $i^{q}$ and read one amplitude of $H^{\otimes n}$: $X(q)=\sum_xi^{q(x)}D(x)$.
- For $D$: $q(e_i+e_j)=a_i+a_j+2b_{ij}$ with independent bits $b_{ij}$. So $X$ is a sum of $N$ independent random signs times fixed units, and by Erdős–Littlewood–Offord every atom has probability $O(N^{-1/2})$.
- For a decomposition: $X=\sum_lc_lG_l(q)$, where $G_l$ is a Gauss sum of a random stabilizer phase on $A_l$. Each $G_l$ takes at most $8(n+1)+1$ values (8 phases, quantised moduli $2^{j/2}$, and 0). This is quantisation (Q).

**First obstacle (Proved).** $X$ takes at most $(8n+9)^r$ values, so some atom has probability $\ge(8n+9)^{-r}$. Comparing with $O(N^{-1/2})$ gives only $r\ge\log N/(2\log(8n+9))=O(1)$. The entropy version gives the same. Using many sketches jointly recovers the full identity. **This is the coefficient-blind/pointwise ceiling (route 6, $O(\log n)$); abandoned.** It allows all tiles trivially.

## Idea 3: torus (weight-grading) degeneration

The torus $T_t:\delta_x\mapsto t^{\lvert x\rvert}\delta_x$ fixes the line of $D$ ($T_tD=t^2D$). Taking initial forms along $t\to0$ gives a degenerate dictionary.

**First obstacle (Proved).** $T_t\mathbf 1_V=\delta_0+t^2D+t^4D_4+\cdots$, so $D=\lim_{t\to0}(T_t\mathbf 1_V-\delta_0)/t^2$. **$D$ has torus-border rank $\le2$**, so every semicontinuous invariant along the torus is capped at 2. It violates (Q) for the same reason route 10's Gaussian family does: the torus leaves the quantised set. Abandoned.

## Idea 4: multiplicative (Hadamard-product) symmetries

Stabilizer vectors are closed under entrywise product ($i^{q}\mathbf 1_A\odot i^{q'}\mathbf 1_{A'}=i^{q+q'}\mathbf 1_{A\cap A'}$). Idea: exploit $D\odot\phi=D$ for the phases $\phi$ that equal 1 on $\Lambda_2$.

**First obstacle (Proved).**
- Those phases are $i^{q}$ with $a_i+a_j+2b_{ij}\equiv0\pmod4$ for all $i<j$, i.e. all $a_i$ of one parity and $b_{ij}=(a_i+a_j)/2$. This is a group $\Phi$ of order $2^{n+1}$.
- Its average is $\mathbf 1_{\{x:\ \phi(x)=1\ \forall\phi\}}=\mathbf 1_V$: on $V$ every such phase is $i^{c\lvert x\rvert^2}$ or $(-1)^{(u\cdot x)\lvert x\rvert}$, which is trivial for even $\lvert x\rvert$.
- So averaging only returns the known "terms may be taken even" reduction (route 2 Lemma 1.1). The idempotence $D\odot D=D$ only produces rank-$r^2$ decompositions. No counting leverage.

## Idea 5: symmetric and Young-subgroup shell profiles

Average over $S_n$ (or $S_a\times S_b$ for $\gamma(a,b)$) and compare phased weight enumerators $\sum_xs(x)z^{\lvert x\rvert}$.

**First obstacle (Proved).** The $S_n$-average of the single point $\delta_{e_1+e_2}$ is $D/N$. Likewise the $S_a\times S_b$-average of $\delta_{e_1+e_{a+1}}$ is $W_a\otimes W_b/(ab)$. **Every group-averaged invariant collapses the target to rank 1.** More generally, any linear rank-nonincreasing map that sends some stabilizer state onto the target is useless. Abandoned.

## Summary

Five ideas outside the capped families. Four die at a proved first obstacle; one survives as a reformulation.

| idea | uses (Q)? | sees weights $\ge6$? | first obstacle | status |
|---|---|---|---|---|
| 1. Stabilizer fourth moment $\mathsf M(\psi)=2^{-n}\sum_P\Xi_\psi(P)^4$ | yes ($\mathsf M=1$ exactly on stabilizer states) | yes ($\mathsf M(\text{sieve})\approx\tfrac18$ vs $\mathsf M(D)\approx364/n^4$) | general form implies exponential $T$-rank | **open; developed** |
| 2. Random-Clifford sketch, anti-concentration | yes | yes | value-count ceiling $r\ge O(1)$ | dead (pointwise cap) |
| 3. Torus / initial-form degeneration | no | — | $D=\lim(T_t\mathbf 1_V-\delta_0)/t^2$, torus-border rank 2 | dead |
| 4. Multiplicative symmetries ($D\odot\phi=D$) | yes | — | the group averages to $\mathbf 1_V$; nothing new | dead |
| 5. Symmetric / Young shell profiles | yes | — | averaging a single point gives the target | dead |

**Idea 1, main results.**
- **Proved (hand, leading order):** $\mathsf M(D^n_2)\approx364/n^4=91/N^2$. The contributions from $\lvert a\rvert=0,2,4$ are $3.75,12,7$ (times $2^nn^4$), and the purity check passes. Also $\mathsf M(W_n)\approx7/n^2$ and $\mathsf M(\text{full sieve})\approx1/8$.
- **Consequence:** an inequality $\mathsf M(\psi)\ge c\,\chi(\psi)^{-C}$ gives $\chi(D^n_2)\gtrsim n^{4/C}$. It is **super-linear iff $C<4$**. Orthogonal sums force $C\ge3$ (Sketch), so the window is $3\le C<4$, up to $n^{4/3}$. Known tilings sit at exponent 2 ($\mathsf M\approx2.3r^{-2}$), consistent.
- **Obstacle (Proved implication):** $\mathsf M(T^{\otimes k})=(3/4)^k$, so any constant-exponent version, even restricted to poly-rank states, gives $\chi(T^{\otimes k})\ge(4/3)^{k/C}$: the open exponential $T$-rank problem. No known SRE–rank inequality found (one literature query; the cited "SRE $\le2\log$" bound is for robustness, not rank; Unverified).
- **Partial (Proved):** $\mathsf M\ge\mathrm{Coll}_L(\psi)^2$ for every Lagrangian $L$ (hence $\mathsf M\ge F^4$). The collision hypothesis $\sum_l\mathrm{Coll}_{L_l}\ge1/r$ gives $\mathsf M\ge r^{-4}$, exactly the linear threshold. Adding disjointness of the term Lagrangians gives $r^{-3}$, but real decompositions violate disjointness: all sieve Lagrangians share large $Z$-subgroups. The missing step is fourth-order control of cross terms on shared subgroups.

**Assessment.** No idea in this round beats $n/2$ unconditionally. The one with content is Idea 1, a clean target-free inequality with a quantitative window, $\mathsf M_C$ for $C<4$. It links $c^\ast$-type questions to the stabilizer-Rényi-entropy / $T$-rank theory, but it is at least as hard as exponential $T$-rank lower bounds in general.

**Next step:** seek a decomposition-specific fourth-moment bound for **coherent, depth-$\le2$, monomial** decompositions (all known ones, route 30). There the coefficients are $1$ or $\tfrac12$, so the cross terms on the shared $Z$-subgroups are explicit Gauss sums. Aim for exponent $C<4$ in that class, which would give a super-linear bound for all decompositions of that shape.

---

# Part 2: the fourth moment inside the coherent, depth-$\le2$, monomial class

Class $\mathcal K$: $\psi=\mathbf 1_E$, $E\subseteq\Lambda_2$ (a graph state $\Psi_G$, $m=\lvert E\rvert$), written as $\sum_{l\le r}c_ls_l$ with $c_l\in\{\pm1,\pm i\}\cdot\{1,\tfrac12\}$ and every term positive on its edges.

**$T$-exclusion (Proved).** Every target in $\mathcal K$ is a $\{0,1\}$-vector, and $T^{\otimes k}$ is not (its entries have modulus $2^{-k/2}$ with phases $\omega^{\lvert x\rvert}$). So the $T$-rank obstacle of 1.3 does not apply inside $\mathcal K$. But it reappears in another form, as follows.

## 6. For $\{0,1\}$-vectors the fourth moment is an edge count

**Lemma 6.1 (Proved).** For any set $S\subseteq\mathbb F_2^n$ with $\lvert S\rvert=m$,
$$\mathsf M(\mathbf 1_S/\sqrt m)\ \ge\ \frac{E_4(S)}{m^4}\ \ge\ \frac{3m^2-2m}{m^4},$$
where $E_4(S)=\#\{(x_1,\dots,x_4)\in S^4:\ x_1+x_2+x_3+x_4=0\}$ is the additive energy.
*Proof.* Restrict the sum to the $Z$-subgroup: $\Xi(Z^b)=\frac1m\sum_{x\in S}(-1)^{b\cdot x}$, so $\sum_b\Xi^4=2^nE_4(S)/m^4$. The trivial solutions (pairings) number $3m^2-2m$. $\square$

**Lemma 6.2 (Proved, leading order; §1.1).** For $E\subseteq\Lambda_2$, $2^n\mathsf M\cdot m^4$ counts the closed configurations of 4 edges: pairings, 4-cycles, and the $\lvert a\rvert=2,4$ patterns of §1.1. For the complete graph this gives $\mathsf M(D^n_2)\approx91/N^2$. For every graph, $\mathsf M(\Psi_G)\ge3/m^2-O(m^{-3})$.

**Consequence (Proved).** Inside $\mathcal K$ (indeed for all $\{0,1\}$-targets), the fourth-moment inequality $\mathsf M\ge c\,r^{-C}$ is implied by an edge bound $m\le c'r^{C/2}$, via Lemma 6.1. For $D^n_2$ ($\mathsf M\approx91/N^2$) it is **equivalent** to $N\le c''r^{C/2}$, i.e. to $\chi\ge c'''N^{2/C}$.
- **$C=4$ is exactly the known quadratic edge bound $f(r)\le12r^2$** (route 6 Prop 7.1, via $\nu$ and $\Delta$). It gives $\chi(D^n_2)=\Omega(n)$: the known linear bound, and nothing more.
- **$C<4$ in $\mathcal K$ is equivalent to $f_{\mathcal K}(r)=O(r^{2-\epsilon})$**, a polynomial improvement of the edge-per-rank bound in the class. That is the $c^\ast$-question itself (weakened from $O(r)$ to $O(r^{2-\epsilon})$).

**So for $\{0,1\}$ targets the fourth moment carries no information beyond the number of edges.** The cross terms on the shared $Z$-subgroups, which the next-step plan wanted to control, are exactly what makes $\mathsf M(\mathbf 1_E)=\Theta(1/m^2)$ regardless of the decomposition. Controlling them decomposition by decomposition is equivalent to bounding $m$ by $r$.

## 7. Can $f_{\mathcal K}(r)=O(r^{2-\epsilon})$ be proved directly? (Sketch, negative)

In $\mathcal K$, every edge is covered either by exactly one integral term or by exactly one half-pair (route 30 Lemma 3.1). So $m\le\sum_l e(a_l)$: big supports carry up to $\binom{a+1}2$ edges.
- A half-pair on $V_S$ with $\lvert S\rvert=s$ (the full sieve on $S$) carries $\binom s2$ edges. Its junk $\Lambda_6\cup\Lambda_{10}\cup\cdots$ on $S$ must then be cancelled by terms avoiding $\Lambda_2(S)$ (coherence).
- Deciding whether that cancellation costs $\Omega(s^{2-\epsilon})$ terms is route 26's self-similar junk question, since $\chi(\text{junk}_s)=\chi(D^s_2)\pm2$ (route 26 Prop 8.1).
- So a direct proof of $f_{\mathcal K}(r)=O(r^{2-\epsilon})$ is the junk-cost problem restricted to $\mathcal K$. **No new leverage.**

## Summary 2

- **Negative result (Proved).** For every $\{0,1\}$-vector $\mathbf 1_S$, $\mathsf M\ge E_4(S)/m^4\ge(3m^2-2m)/m^4$, and for $D^n_2$, $\mathsf M=\Theta(1/N^2)$. Hence, inside the coherent, depth-$\le2$, monomial class $\mathcal K$, the inequality $\mathsf M\ge c\,r^{-C}$ is equivalent (for $D$) to $\chi(D^n_2)\ge cN^{2/C}$, and follows from edge bounds $m\le c'r^{C/2}$.
  - $C=4$ is the known $f(r)\le12r^2$, i.e. the linear bound.
  - $C<4$ is the statement $f_{\mathcal K}(r)=O(r^{2-\epsilon})$, i.e. the $c^\ast$-problem itself.
  - **The fourth moment is a faithful reformulation of the edge-per-rank question for $\{0,1\}$ targets, not a new mechanism.**
- **$T$-exclusion.** $\mathcal K$ excludes $T^{\otimes k}$, so the Part 1 obstacle does not apply literally. It is replaced by the self-similar junk question (route 26): proving $f_{\mathcal K}(r)=O(r^{2-\epsilon})$ requires bounding the junk-cancellation cost of large sieves.
- **Status of Idea 1.** Closed as a lever for $\chi(D^n_2)$. Its only independent content is for non-$\{0,1\}$ targets, where it is equivalent in difficulty to exponential $T$-rank. It remains a clean *diagnostic*: $\mathsf M(D^n_2)\approx91/N^2$, and known decompositions sit at $\mathsf M\approx2.3r^{-2}$, so any $o(n^2)$ construction must realise $\mathsf M\ll r^{-2}$ relative to its rank, i.e. sit at an exponent above 2.
- **No first super-linear result from this route.** Fresh-idea round 48 ends with all five ideas capped or reduced to known open problems.

