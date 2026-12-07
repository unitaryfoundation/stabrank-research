# auto-S43106-one-witness

## Claim

[[S43106]] (Conj FID_3: $F(v)\ge A^{-1}\chi(v)^{-3}$ for every unit vector $v$). One refereed hop to the goal [[S43105]] through [[S43107]] ($c_T\ge0.07615$), with no dependence on the unchecked S43101. Agent B, run 92, 2026-12-07. Reserved ids: S46500-S46539. The other open blocks are PR 190 with S46380-S46419 and PR 192 with S46460-S46499; S46420-S46459 stay unused. No open PR claims S43106. Agent D stated the card, not agent B. It has no recorded attempts. The related attempts on FID_poly [[S43021]] are:
- the rank-2 floor $3/8$ ([[S43190]]);
- the product floor $C\ge\log_2(8/3)$ ([[S43191]]);
- multiplicativity of aligned fidelity ([[S43780]]);
- a rank-3 search on 5 qubits.

## Why this card, and the method

The frame conjecture HF ([[S43742]], claimed by PR 190) asks for a whole well-conditioned frame. FID_3 asks for less: one stabilizer state with overlap $k^{-3}$. Write $v=\sum_{i\le k}c_is_i$ (minimal, unit) with Gram matrix $G$.
- **In-list witness.** $1=c^*Gc\le\|c\|_1\max_i|\langle s_i|v\rangle|$, so $F(v)\ge\|c\|_1^{-2}$. FID_3 fails only if every decomposition cancels heavily, with $\|c\|_1^2>k^3$.
- **Code witness.** If a stabilizer code $\mathcal C$ of dimension $D$ has $\|P_{\mathcal C}v\|^2\ge\theta$, then one state of the code's stabilizer basis has overlap at least $\theta/D$.
- **Plan: one-witness dichotomy.** Heavy cancellation is a near-linear dependence among the $s_i$. Stabilizer overlaps are $0$ or $2^{-d/2}$, so this rigidity should force many $s_i$ into one small code carrying much of $v$ (compare the clustering dichotomy S2300 behind [[S2301]], which loses $2^{\sqrt k}$ only because it needs a full decomposition). Aim: a polynomial one-witness version, fidelity degree at most 3.
- **Also.**
  - Find the exact floor at rank 3 if it falls out.
  - Look for an adversary with fidelity below $\chi^{-3.27}$, which would refute FID_3 (a negative result counts).

NORM-BASED throughout.

## Log

- 2026-12-07 run 92: claimed.
- 2026-12-07 run 92: agent 01 done, partial; FID_3 is still open. Three referees (02-04) returned Correct.
  - W3 (proposed S46500) duplicates the coefficient lemma of S45420 in substance and is not carded; id S46500 stays unused.
  - SC is carded as the lemma S46501, citing S45420 and S44860.
  - R3 is carded as the theorem S46502.
  - The Dicke remark (proposed S46503) is not carded, because Dicke routes are parked.
  - Ids S46503-S46539 are unused.

# 01-agent-witness

## Agent 01: one-witness dichotomy for FID_3 (S43106)

Status: finished. Outcome: partial. Proved: three witness lemmas, a separated-cluster frame theorem, and the uniform rank-3 floor $F\ge 1/22$. FID_3 itself is not settled. Everything here is NORM-BASED.

### 0. Setup and notation

- $v\in(\mathbb C^2)^{\otimes n}$ has $\|v\|=1$. $F(v)=\max_s|\langle s|v\rangle|^2$ over stabilizer states ([[S0040]]), and $\chi$ is the rank ([[S0001]]).
- Each stabilizer state $s$ has a **Lagrangian** $L(s)\subset\mathbb F_2^{2n}$: its stabilizer group modulo phases, an $n$-dimensional isotropic subspace.
- The distance is $d(L,L')=n-\dim(L\cap L')$.
- Write a decomposition as $v=\sum_{i\le k}c_is_i$, with synthesis map $S:\mathbb C^k\to(\mathbb C^2)^{\otimes n}$, $Se_i=s_i$, and Gram matrix $G=S^*S$. Put $L_i=L(s_i)$ and $d_{ij}=d(L_i,L_j)$.

**Standard facts used.**
- (F1) For stabilizer states $s,s'$, $|\langle s|s'\rangle|\in\{0,2^{-d(L(s),L(s'))/2}\}$ (Aaronson-Gottesman; Garcia-Markov-Cross).
- (F2) For each Lagrangian $L$, the $2^n$ stabilizer states with Lagrangian $L$ (all sign patterns) form an orthonormal basis $B_L$. In particular, two distinct rays with the same Lagrangian are orthogonal.
- (F3) $d$ is a metric on Lagrangians. Proof: $\dim(L_1\cap L_3)\ge\dim(L_1\cap L_2\cap L_3)\ge\dim(L_1\cap L_2)+\dim(L_2\cap L_3)-n$, so $d_{13}\le d_{12}+d_{23}$.
- (F4) By (F1) and (F2), a stabilizer state $s'$ expanded in $B_L$ has exactly $2^{d(L,L(s'))}$ nonzero coefficients, each of modulus $2^{-d/2}$: the squared moduli are $0$ or $2^{-d}$ and they sum to $1$.

### 1. Witness lemmas (NORM-BASED)

**Lemma W1 (list witness).** Let $t_1,\dots,t_K$ be any stabilizer states with Gram matrix $G_T\succ0$, and let $v\in\mathrm{span}\{t_j\}$ be a unit vector. Then
$$F(v)\ \ge\ \max_j|\langle t_j|v\rangle|^2\ \ge\ \frac{\|T^*v\|^2}{K}\ \ge\ \frac{\lambda_{\min}(G_T)}{K}.$$
*Proof.* The first two inequalities are trivial. For the third, write $v=Ta$. Then $T^*v=G_Ta$ and $1=\|v\|^2=a^*G_Ta$. So $\|T^*v\|^2=a^*G_T^2a=(G_T^{1/2}a)^*G_T(G_T^{1/2}a)\ge\lambda_{\min}(G_T)\,a^*G_Ta=\lambda_{\min}(G_T)$. $\square$

At $T=$ a minimal decomposition of $v$, whose terms are linearly independent, this is the in-list witness in the form $F(v)\ge\lambda_{\min}(G)/k$. The README form $F\ge\|c\|_1^{-2}$ follows from $1=c^*Gc=\sum_i\bar c_i\langle s_i|v\rangle$.

**Lemma W2 (code witness).** Let $\mathcal C$ be a stabilizer code of dimension $D=2^{n-r}$, the joint eigenspace of $r$ independent commuting signed Paulis. If $\|P_{\mathcal C}v\|^2\ge\theta$, then $F(v)\ge\theta/D$.
*Proof.* Complete the $r$ generators to a Lagrangian $L$ with $n-r$ more commuting Paulis. The states of $B_L$ whose signs on the first $r$ generators match those of $\mathcal C$ form an orthonormal basis of $\mathcal C$ of $D$ stabilizer states. Then $\theta\le\|P_{\mathcal C}v\|^2=\sum_{b}|\langle b|v\rangle|^2\le D\max_b|\langle b|v\rangle|^2$. $\square$

**Lemma W3 (Lagrangian-support witness).** For every Lagrangian $L$ and every decomposition $v=\sum_ic_is_i$ (not necessarily minimal),
$$F(v)\ \ge\ \frac{\|v\|^2}{|\mathrm{supp}_{B_L}v|}\ \ge\ \frac{\|v\|^2}{\sum_{i}2^{d(L,L_i)}}.$$
*Proof.* By (F4), $\mathrm{supp}_{B_L}v\subseteq\bigcup_i\mathrm{supp}_{B_L}s_i$, which has at most $\sum_i2^{d(L,L_i)}$ elements. Then $\|v\|^2=\sum_{b\in\mathrm{supp}}|\langle b|v\rangle|^2$ is at most the size of the support times $F(v)$. $\square$

**Corollary W3'.** If $v$ has a decomposition with $k$ terms and a Lagrangian $L$ (not necessarily one of the $L_i$) with $d(L,L_i)\le 2\log_2k+a$ for all $i$, then $F(v)\ge2^{-a}k^{-3}$. So FID_3 holds, with $A=2^a$, on every vector whose decomposition has Lagrangian radius at most $2\log_2k+a$. More generally it holds whenever $\sum_i2^{d(L,L_i)}\le Ak^3$. (Referee 02 fix: the FID_3 clause needs $k=\chi(v)$, i.e. a minimal decomposition; for a longer one the bound is in terms of $k$. Referee 02 novelty: W3 is in substance the coefficient lemma in the proof of [[S45420]], and the radius form follows from [[S45420]] item 2 at $L=1$; it is not carded separately.)

*Novelty note.* W3 is elementary, and the radius case is close in spirit to the Pauli-support count [[S42229]], which proves the analogous statement for $\Psi_2$ via the diameter. I did not find W3 for $F$ as a card, but the referee should check.

### 2. Separated clusters: one frame per cluster (NORM-BASED)

**Theorem SC.** Let $s_1,\dots,s_k$ be stabilizer states, partitioned into clusters $C_1,\dots,C_p$. Each cluster has a centre $i_a\in C_a$ with Lagrangian $\Lambda_a=L_{i_a}$, and $d(\Lambda_a,L_i)\le R$ for every $i\in C_a$. Assume the centres are separated:
$$d(\Lambda_a,\Lambda_b)\ \ge\ D\quad(a\ne b),\qquad 2^{D/2}\ \ge\ 2k2^R.$$
Then the span $V=\mathrm{span}\{s_i\}$ lies in the span of a set $T$ of at most $K\le k2^R$ stabilizer states with $\lambda_{\min}(G_T)\ge\frac12$. Consequently every unit $v\in V$ has
$$F(v)\ \ge\ \frac1{2k2^R},\qquad \xi(v)\ \le\ 2k2^R.$$
*Proof.*
- Put $T_a=\bigcup_{i\in C_a}\mathrm{supp}_{B_{\Lambda_a}}s_i\subseteq B_{\Lambda_a}$ and $T=\bigsqcup_aT_a$. The union is disjoint because $\Lambda_a\ne\Lambda_b$, so the states differ.
- By (F4), $|T_a|\le|C_a|2^R$, hence $K=|T|\le k2^R$. Each $s_i$ with $i\in C_a$ lies in $\mathrm{span}\,T_a$, so $V\subseteq\mathrm{span}\,T$.
- $G_T$ is the identity on each block $T_a$, since $B_{\Lambda_a}$ is orthonormal. For $b\in T_a$ and $b'\in T_b$ with $a\ne b$, (F1) gives $|\langle b|b'\rangle|\le2^{-d(\Lambda_a,\Lambda_b)/2}\le2^{-D/2}$.
- By Gershgorin, $\lambda_{\min}(G_T)\ge1-K2^{-D/2}\ge1-\frac{k2^R}{2k2^R}=\frac12$.
- Lemma W1 then gives $F(v)\ge\lambda_{\min}(G_T)/K\ge1/(2K)$.
- For the extent, write $v=Ta$. Then $\|a\|_2^2\le\|v\|^2/\lambda_{\min}\le2$, so $\xi(v)\le\|a\|_1^2\le K\|a\|_2^2\le2K$. $\square$

**Corollary SC'.** If $R\le2\log_2k+a$ and the centres are $D\ge2R+2\log_2k+2$ apart, then $F(v)\ge2^{-a-1}k^{-3}$ for all unit $v\in V$. So FID_3, and EXT_3 ([[S43110]]), hold on this class, read with $k=\chi(v)$ for a minimal decomposition (referee 03 fix). Referee 03 novelty: SC follows from the frame of [[S45420]](1) plus the far-pair Gershgorin step of [[S44860]]; what it adds is the separation hypothesis $2^{D/2}\ge2k2^R$ on centres only, with no dependence on the number of clusters.

**Remarks.**
- Only the centres need to be separated. Non-centre members of different clusters may be close.
- SC is the one-scale case of the merging in [[S44860]] and [[S44620]](1). I state it because it is exactly the "small code" branch of the plan: each $T_a$ spans a subspace of a code, namely the support of a few sign classes in $B_{\Lambda_a}$.
- What SC does *not* give is the multi-scale version. Iterating it needs $D_{j+1}\ge2R_j+2\log_2k$ while $R_{j+1}\approx R_j+D_j$, so the scales grow geometrically and $2^R$ becomes $k^{\Theta(\#\text{scales})}$. This is the stall already recorded on [[S43742]] (few-Lagrangians, single-scale merging). It is the same obstruction, not a new one.

### 3. Rank three: a uniform floor (NORM-BASED)

**Theorem R3.** Every unit vector $v$ with $\chi(v)\le3$, on any number $n$ of qubits, has $F(v)>0.0466>1/22$.

*Proof.* If $\chi(v)\le2$, then $F(v)\ge3/8$ by [[S43190]]. Otherwise take a minimal decomposition $v=c_1s_1+c_2s_2+c_3s_3$.
- The terms are pairwise distinct rays and linearly independent, or the length could be shortened. So $G\succ0$.
- By (F1)–(F2), every off-diagonal entry has $|G_{ij}|\in\{0\}\cup\{2^{-d_{ij}/2}:d_{ij}\ge1\}$; in particular $|G_{ij}|\le2^{-1/2}$.
- Define the close graph $H$ on $\{1,2,3\}$ by joining $i$ and $j$ when $d_{ij}\le3$.

*Case 1: $H$ is connected.* Some vertex $j$ is adjacent to both others. Lemma W3 with $L=L_j$ gives
$$F(v)\ \ge\ \frac1{1+2^{3}+2^{3}}\ =\ \frac1{17}.$$

*Case 2: $H$ is disconnected.* Some vertex, say $3$, has $d_{13},d_{23}\ge4$. Then $|G_{13}|,|G_{23}|\le\frac14$, while $|G_{12}|\le2^{-1/2}$.
- Write $G=I+H_0$, with $H_0$ Hermitian with zero diagonal and entries $x=G_{12}$, $y=G_{13}$, $z=G_{23}$.
- Its characteristic polynomial is $t^3-pt-q$, with $p=|x|^2+|y|^2+|z|^2\le\frac12+\frac18=0.625$ and $q=\det H_0=2\,\mathrm{Re}(xz\bar y)\le2\cdot2^{-1/2}\cdot\frac1{16}<0.08839$.
- Put $t_1=0.86\ge\sqrt{0.625/3}$. For every $t\ge t_1$,
  $$t^3-pt-q\ \ge\ t^3-0.625t-0.08839,$$
  and the right side is increasing on $[t_1,\infty)$. Its value at $t_1$ is $0.636056-0.5375-0.08839=0.010166>0$.
- So $\lambda_{\max}(H_0)<0.86$. The bound proved is $|q|\le2|x||y||z|<0.08839$, and $-H_0$ has characteristic polynomial $t^3-pt+q$, so the same computation gives $\lambda_{\max}(-H_0)<0.86$. Hence $\lambda_{\min}(G)>0.14$ (referee 04 fix).
- Lemma W1 with $T=\{s_1,s_2,s_3\}$ gives $F(v)>0.14/3>0.0466$.

Both cases exceed $1/22=0.04545$. $\square$

**Remarks.**
- The constant does not depend on $n$. Before this, the only uniform floor at rank 3 was [[S2305]]: $2^{-12\sqrt{3\log_2 6}}\approx2^{-33}$.
- The bound is far from sharp. The exact search on 5 qubits recorded under [[S43021]] found nothing below $0.349$ (the least aligned fidelity seen there). So the true rank-3 floor is probably near $0.35$, and the method (threshold plus Gershgorin) wastes a factor of about 7.
- Normal form not found. The pair normal form of [[S43190]] does not extend: three states have three pairwise distances, and no Clifford fixes all three at once. A sharp floor would need casework over the configurations of $(L_1\cap L_2,L_1\cap L_3,L_2\cap L_3)$. I did not do it.
- Rank 4 by the same method. The close graph on 4 vertices can have a 3-vertex component, which is not orthogonal to the rest. Case 2 then needs a Gram floor for triples, and the floor of R3's proof is only for a pair plus a far singleton. A triple floor exists uniformly in $n$ by [[S44621]], but it is not explicit, so I stopped at rank 3.

### 4. Where adversaries can live, and where the dichotomy stalls

**Proposition DK (FID_C forces Dicke rank; NORM-BASED).** Suppose $F(v)\ge A^{-1}\chi(v)^{-C}$ for all unit $v$. Then for $n\ge2$ and $1\le k\le n-1$, with $k_*=\min(k,n-k)$,
$$\chi(D^n_k)^C\ \ge\ A^{-1}\binom nk(3+2\sqrt2)^{-k_*}.$$
*Proof.* By [[S4300]](2), $F(D^n_k)\le(3+2\sqrt2)^{k_*}/\binom nk$. Substitute this into the hypothesis. $\square$

**Consequences.**
- At $C=3$ and fixed $k$, FID_3 gives $\chi(D^n_k)\gtrsim n^{k/3}$, which is superquadratic for $k\ge7$.
- At $k=\lfloor cn\rfloor$ it gives $\chi\ge2^{\gamma(c)n/3-O(1)}$, with $\gamma$ the rate of [[S4300]](3). At the peak, $\gamma=\log_2(1/\cos^2(\pi/8))$, the same scale as [[S43107]].
- So a natural adversary is a family $D^n_k$ with fixed $k$ and $\chi(D^n_k)=O(n^{a})$ for some $a<k/3.27$. Such a family would refute FID_3 at the threshold of [[S43105]].
- Dicke states cannot be such adversaries at $k=2$. There, $\chi(D^n_2)\ge n^{6/5-o(1)}$ ([[S37385]]) and $F(D^n_2)\ge c\,n^{-2}$ (lower bound in [[S4300]](2)), so $D^n_2$ forces degree at most about $5/3$.
- At $k=3$ the round-57 bound $n^{32/25}$ gives degree at most about $2.35$. I did not check its card id.
- For $k\ge4$ no Dicke rank bound beyond these is recorded, so this is where an adversary, or a proof obligation, sits.

**Why a fixed decomposition cannot carry the dichotomy (stalled, not a proof of impossibility).**
- Step 1 of the plan reads: for the given decomposition, either $\lambda_{\min}(G)\ge k^{-a}$, or a large subfamily lies in a code of dimension at most $k^b$.
- The product lists of [[S44580]] (rays $|{+}\rangle,|{+}i\rangle,|{-}i\rangle$, $N$ independent states, $\lambda_{\min}\le1/(2^N-1)$) are ill-conditioned with Lagrangian radius of order $N$. So W1, W3 and SC all fail on the given list.
- Yet their span has a product stabilizer basis with Gram floor $3-2\sqrt2$. This gives $F\ge(3-2\sqrt2)/N$ by W1 applied to that basis.
- So the witness has to come from a re-decomposition, here a frame not generated by the Lagrangians of the list.
- I did not check whether a large subfamily of the [[S44580]] list lies in a small code, so I do not claim that the fixed-list dichotomy is false. I claim only that W1, W3 and SC, which are its two branches as I could prove them, do not cover this list.

**Multi-scale iteration (stalled).** Iterating SC over a hierarchy of scales (Section 2, last remark) costs $k^{\Theta(\#\text{scales})}$. Chains with unit steps need $\Theta(\log k)$ scales, which gives only quasi-polynomial bounds, in line with [[S44101]] and [[S44100]].

**Using minimality (stalled).**
- Minimality gives independence, hence $G\succ0$. Among length-$k$ decompositions one can minimise $\|c\|_1$; the minimum is attained because there are finitely many lists at fixed $n$.
- The exchange condition only constrains stabilizer states lying in the span. The refutation of IN-FID ([[S46340]], [[S44540]]) shows that in-span stabilizer states can all be poor witnesses.
- I found no way to turn minimality plus exchange into a polynomial witness. This is an observation, not a barrier.

### Proposed cards (ids S46500-S46503; none added to the ledger)

- **S46500** (lemma): Lemma W3 and Corollary W3'. Uses S0001, S0040. Proofs: this file, Section 1.
- **S46501** (theorem): Theorem SC and Corollary SC' (separated clusters: frame of size $k2^R$ with floor $\frac12$, $F\ge1/(2k2^R)$, $\xi\le2k2^R$). Uses S0040, S2301 for $\xi$. Related: S44860, S44620, S43742. Proofs: this file, Section 2.
- **S46502** (theorem): Theorem R3 (rank $\le3$ gives $F>0.0466$ for every $n$). Uses S43190, S0040. Proofs: this file, Section 3.
- **S46503** (proposition): Proposition DK (FID_C gives a Dicke rank lower bound). Uses S4300. Related: S43106, S43021. Proofs: this file, Section 4. Optional: it has a one-line proof.

### Hand-back

(a) **Proved**, all NORM-BASED, with full proofs above:
- **W1.** For any stabilizer list $T$ with $G_T\succ0$ and unit $v\in\mathrm{span}\,T$: $F(v)\ge\lambda_{\min}(G_T)/|T|$.
- **W2.** Code witness: $F\ge\theta/D$.
- **W3** (S46500). $F(v)\ge\|v\|^2/\sum_i2^{d(L,L_i)}$ for every Lagrangian $L$. Hence FID_3 holds on decompositions of Lagrangian radius at most $2\log_2k+a$, with $A=2^a$.
- **SC** (S46501). Clusters of radius $R$ whose centres are at least $D$ apart, with $2^{D/2}\ge2k2^R$, give a frame of size at most $k2^R$ with Gram floor $\frac12$. So $F\ge1/(2k2^R)$ and $\xi\le2k2^R$, and FID_3 and EXT_3 hold when $R\le2\log_2k+O(1)$.
- **R3** (S46502). $\chi(v)\le3$ implies $F(v)>0.0466>1/22$, uniformly in $n$. The proof cites only S43190.
- **DK** (S46503). FID_C implies $\chi(D^n_k)^C\ge A^{-1}\binom nk(3+2\sqrt2)^{-k_*}$, via S4300.

(b) **Counterexamples and barriers:** none proved.
- DK locates candidate adversaries: $D^n_k$ with fixed $k\ge4$ and rank $O(n^{a})$, $a<k/3.27$. At $k=2$ they are excluded by S37385; at $k=3$ by the round-57 bound, whose card id I did not check.
- FID_3 itself remains open, and so does a polynomial bound of any degree (S43021).

(c) **Methods tried:**
- In-list witness via Gram floor (W1): proved. It reduces FID_3 to frames, which is HF (S43742).
- Lagrangian-support witness (W3), radius classes: proved / partial.
- Separated clusters, one scale (SC): proved / partial.
- Multi-scale cluster iteration: stalled. Scales grow geometrically, and the bound is quasi-polynomial, the same as the S43742 stall.
- Rank-3 floor by close-graph threshold plus a cubic Gershgorin bound: proved ($1/22$, not sharp; the search suggests about $0.35$).
- Rank-3 normal form for an exact floor: stalled. There is no pair-style normal form.
- Rank 4 by the same method: stalled. It needs an explicit triple Gram floor; S44621 gives one only implicitly.
- Fixed-decomposition dichotomy (plan step 1): stalled. The S44580 lists defeat W1, W3 and SC on the given list; whether a small code holds a large subfamily was not checked.
- Minimality plus ell_1 exchange: stalled. In-span witnesses can be poor (S46340).
- Dicke adversary: reduced to Dicke rank exponents (DK). No adversary found.
