# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s32941

## Referee report on S32941 (refined bra count; $\chi(W_3\otimes\phi)=2\iff\chi(\phi)=1$)

### 1 Verdict

Verdict: Correct

Every step of the card's Statement checks: a $Z_L$-odd term of Schmidt rank $1$ is killed by at least $12$ of the $56$ bras and one of rank $2$ by at least $5$, so the double count of [[S32800]] gives $12n_1+5n_2\le56(|T|-\chi(\phi))$, the product bounds $\frac{14}{11}\chi(\phi)$ and $\frac{14}{11}\lceil b/2\rceil$ follow, and both directions of (2) hold. The only problems are wording issues: $\mathcal D(3,b)$ and $\psi_{3,b}$ are used without citing [[S0326]] and [[S0301]], [[S0316]] gives $Z_Ls=\pm s$ and the sign $-$ needs one extra line, and [[S32800]] assumes $|R|=m\ge1$ while the card does not say so (the case $R=\emptyset$ is true anyway).

Sources read: the card S32941; `attacks/round52-first-rungs/06-referee-01.md` (all, in particular Sections 1.2–1.4, 2, 3.2); `attacks/round52-first-rungs/01-lambda3-entangled.md` Sections 0–1.5 (conventions, Lemmas 1, 2, 4, Theorem A); cards S0001, S0004, S0030, S0301, S0316, S0326, S32800, S32803. No shell or computation was used; all counts below are redone by hand.

### 2 Setup and notation fixed

- $L=\{1,2,3\}$ carries $W_3$, $R$ carries $\phi\ne0$, $Z_L=Z_1Z_2Z_3$. $\mathcal O=\operatorname{span}\{|e_1\rangle,|e_2\rangle,|e_3\rangle,|111\rangle\}$ is the $(-1)$-eigenspace of $Z_L$; $W_3\in\mathcal O$. A term $s$ is $Z_L$-odd if $Z_Ls=-s$.
- $L$-range: $\operatorname{ran}_L(s)$ is the span of the columns $(\mathbb 1\otimes\langle y|)s$, $y\in\mathbb F_2^R$; its dimension is the Schmidt rank across $L\mid R$, which equals the rank of the reduced state on $L$ (the card's $n_1,n_2$ are therefore the numbers of terms of Schmidt rank $1$ and $2$). For $Z_L$-odd stabilizer $s$, Lemma 1 of the route file (proof pointer of [[S32800]], refereed) gives $\operatorname{ran}_L(s)\subseteq\mathcal O$ equal to the joint eigenspace of the $L$-marginal group $S^L_s\ni-Z_L$, of dimension $2^{3-k}\in\{1,2,4\}$, $k=\dim S^L_s$. I rechecked the partial-trace computation $\rho_L=2^{k-3}\Pi$: correct.
- The bras: $\mathcal B$ is the set, up to phase, of stabilizer states $\beta$ on $L$ with $\beta\in\mathcal O$ and $\langle\beta|W_3\rangle\ne0$. A bra kills $s$ iff $(\langle\beta|\otimes\mathbb 1)s=0$ iff $\beta\perp\operatorname{ran}_L(s)$ (the components of the image are the inner products of $\beta$ with the columns).
- Compressed picture: the CNOT circuit $U_3|x\rangle=|x_1+x_2+x_3,x_2,x_3\rangle$ maps $\mathcal O$ onto $|1\rangle\otimes\mathbb C^4$ with $e_1,e_2,e_3,111\mapsto00,10,01,11$ and $W_3\mapsto|1\rangle\otimes g_2$, $g_2=|00\rangle+|10\rangle+|01\rangle$. It is unitary, and stabilizer states in $\mathcal O$ correspond bijectively to two-qubit stabilizer states $\beta'$ via $|1\rangle\otimes\beta'$ (one direction: Clifford image of a stabilizer state; other: restriction of a stabilizer state to a coordinate value, [[S0373]] (1)). So inner products and counts in $\mathcal O$ are those of the $60$ two-qubit stabilizer states.
- $\mathcal D(3,b)$ is the set of stabilizer states on $3+b$ qubits with $Z_Ls=Z_Rs=-s$ ([[S0326]]), and $\psi_{3,b}=W_3\otimes W_b$ ([[S0301]]).
- A decomposition $T$ of $W_3\otimes\phi$ is any finite family of stabilizer states with $W_3\otimes\phi\in\operatorname{span}T$; no optimality is assumed in (1).

### 3 Part (1)

#### 3.1 The 56 bras

Two-qubit stabilizer states: $36$ products, $8$ entangled of support $\{00,11\}$ or $\{01,10\}$, $16$ entangled of full support; $60$ in all. Orthogonality to $g_2$ means $\beta'(00)+\beta'(10)+\beta'(01)=0$ (up to conjugation).
- Basis states: only $|11\rangle$ (the other three have exactly one nonzero value among the three points).
- Support $2$: the six lines of $\mathbb F_2^2$. The lines $\{00,11\},\{10,11\},\{01,11\}$ meet $\{00,10,01\}$ in one point, so fail. Each of $\{00,10\},\{00,01\},\{10,01\}$ works for exactly one of its $4$ relative phases (relative phase $-1$): $3$ states.
- Full support: the three values are a common modulus times fourth roots of unity; a vanishing sum needs the real ones and the imaginary ones to cancel separately, hence an even number of each, impossible with $3$ terms.

So exactly $4$ stabilizer states of $\mathcal O$ are orthogonal to $W_3$: $|111\rangle$ and $(|e_i\rangle-|e_j\rangle)/\sqrt2$, and $|\mathcal B|=60-4=56$. Confirmed.

#### 3.2 Rank-1 terms: at least 12 killing bras

Let $s$ be $Z_L$-odd of Schmidt rank $1$. Then $k=3$ in Lemma 1, $S^L_s$ is a maximal isotropic signed group on $L$ containing $-Z_L$, and $\operatorname{ran}_L(s)=\mathbb C\lambda$ with $\lambda$ its stabilizer state, $\lambda\in\mathcal O$. (Equivalently $s=\lambda\otimes r$ with $\lambda,r$ stabilizer states.)

Count of stabilizer states of $\mathcal O$ orthogonal to $\lambda$. The Clifford group of two qubits acts transitively on stabilizer states and preserves inner products, so the count is that for $|00\rangle$: states vanishing at $00$. Their supports are affine subspaces avoiding $00$: the points $01,10,11$ ($3$ states) and the lines $\{10,11\},\{01,11\},\{01,10\}$, each with $4$ relative phases ($12$ states); a plane contains $00$. Total $15$. Cross-check by a direct count in $\mathcal O$ for $\lambda=|111\rangle$: states supported in $\{e_1,e_2,e_3\}$, i.e. $3$ points and $3$ lines times $4$ phases, $15$. Cross-check of the whole distribution for $|00\rangle$: overlap $1$: $1$ state; $0$: $15$; $\frac12$: lines through $00$, $3\cdot4=12$; $\frac14$: $32$ full-support states; $1+15+12+32=60$. So $15$ is right in $\mathcal O$, and $56$ is the right number of bras there.

At most $3$ of these $15$ lie outside $\mathcal B$. The states outside $\mathcal B$ are the $4$ of 3.1. They span $K=\mathcal O\cap W_3^\perp$: $e_1-e_2,e_1-e_3,e_2-e_3$ span the sum-zero plane of $\operatorname{span}\{e_1,e_2,e_3\}$, and $|111\rangle$ adds the third dimension; $\dim K=3$. If $\lambda$ were orthogonal to all four, then $\lambda\perp K$, so $\lambda\in\mathcal O\cap K^\perp=\mathbb CW_3$. But $W_3$ has support of size $3$, not a power of $2$, so it is not a multiple of a stabilizer state. Hence at most $3$ of the $4$ are orthogonal to $\lambda$ (if $\lambda$ is itself one of the four, it is not orthogonal to itself, which only helps), and at least $15-3=12$ elements of $\mathcal B$ are orthogonal to $\lambda$, i.e. kill $s$. Confirmed.

Examples: $\lambda=|e_1\rangle$ is orthogonal to $|111\rangle$ and $e_2-e_3$ only, so it has $13$ killers; $\lambda=\frac12(e_1+e_2+e_3+|111\rangle)$ (compressed $|{+}{+}\rangle$) is orthogonal to the three differences and not to $|111\rangle$, so exactly $12$. The bound $12$ is attained.

#### 3.3 Rank-2 terms: at least 5 killing bras

This is Lemma 2 (b) of the route file, inside the proof of the refereed [[S32800]]; I rechecked it. $V=\operatorname{ran}_L(s)$ is the joint eigenspace of $S^L_s$, $\dim S^L_s=2$, $S^L_s\ni-Z_L$ and some $g$ with $L$-part $P$, eigenvalue $\eta$, $g\notin\{0,(0,\mathbf 1_L)\}$. Then $V=V_1=\{\xi\in\mathcal O:P\xi=\eta\xi\}$ and $V_1'=\{\xi\in\mathcal O:P\xi=-\eta\xi\}$ is the orthogonal $2$-dimensional complement in $\mathcal O$. Stabilizer states in $V_1'$ are exactly those whose group contains $-Z_L$ and $-\eta P$ (a stabilizer state's group contains every signed Pauli fixing it); such a group is $\langle-Z_L,-\eta P,\pm Q\rangle$ with $Q$ in one of the $3$ nontrivial classes of the commutant modulo $\langle Z_L,P\rangle$ (commutant of a $2$-dimensional isotropic subspace of $\mathbb F_2^6$ has dimension $4$): $6$ states, pairwise non-proportional, any two spanning $V_1'$. Two of them orthogonal to $W_3$ would give $W_3\perp V_1'$, so $W_3\in V_1$ and $PW_3=\eta W_3$. A Pauli $X^uZ^v$ (times a phase) fixing the line $\mathbb CW_3$ must preserve $\{e_1,e_2,e_3\}$, which forces $u=0$ (a translation by $u\ne0$ has no fixed point, and a fixed-point-free involution cannot preserve a set of odd size $3$), and then $(-1)^{v_i}$ is independent of $i$, so $v\in\{000,111\}$; that puts $g\in\{0,(0,\mathbf 1_L)\}$. Contradiction. So at least $5$ of the $6$ lie in $\mathcal B$, and each is orthogonal to $V$. Confirmed.

Rank-4 terms ($\operatorname{ran}_L=\mathcal O$) are killed by no bra; they enter the count with weight $0$.

#### 3.4 The double count

Fix $\beta\in\mathcal B$. Applying $\langle\beta|\otimes\mathbb 1$ to $W_3\otimes\phi=\sum_{s\in T}c_ss$ gives $\langle\beta|W_3\rangle\phi=\sum_sc_s(\langle\beta|\otimes\mathbb 1)s$ with $\langle\beta|W_3\rangle\ne0$. Each image is $0$ or a nonzero multiple of a stabilizer state on $R$ (write $\beta=C|000\rangle$, $C$ Clifford on $L$; the image is the restriction of the stabilizer state $(C^\dagger\otimes\mathbb 1)s$ to $x_L=000$, [[S0373]] (1)). So $\phi$ is a combination of the $|T|-k_\beta$ nonzero images, and $k_\beta\le|T|-\chi(\phi)$, where $k_\beta$ is the number of $s\in T$ killed by $\beta$. Summing over $\beta$ and counting the pairs $(\beta,s)$ with $\beta\perp\operatorname{ran}_L(s)$ by $s$ instead:
$$12\,n_1+5\,n_2+0\cdot n_4\ \le\ \sum_{s\in T}\#\{\beta\in\mathcal B:\beta\perp\operatorname{ran}_L(s)\}\ =\ \sum_{\beta\in\mathcal B}k_\beta\ \le\ 56\,(|T|-\chi(\phi)).$$
The classes $n_1,n_2,n_4$ partition $T$ by Lemma 1. Repeated terms in $T$ are harmless (count with multiplicity). Part (1) is proved.

Hand check (block decomposition of $\psi_{3,3}$, $\frac12(u\otimes u+v\otimes v)-|111\rangle|111\rangle$ with $u=e_1+e_2+e_3+|111\rangle$, $v=e_1+e_2+e_3-|111\rangle$; I expanded it: the coefficient at $(e_i,e_j)$ is $1$, at $(111,e_j)$ and $(e_i,111)$ is $0$, at $(111,111)$ is $1-1=0$, so it is $W_3\otimes W_3$). Compressed, $u\mapsto2|{+}{+}\rangle$, $v\mapsto|00\rangle+|10\rangle+|01\rangle-|11\rangle$, $|111\rangle\mapsto|11\rangle$. Each is orthogonal to exactly the three states $|0\rangle|{-}\rangle$, $|{-}\rangle|0\rangle$, $|01\rangle-|10\rangle$ among the four non-bras, so each has exactly $12$ killers: $36\le56\cdot1$. Consistent.

### 4 The consequences

**Product decompositions.** "Every term is a product across the cut" means every term is $\lambda\otimes r$, i.e. has Schmidt rank $1$ across $L\mid R$, which is rank $1$ of the reduced state on $L$. So $n_1=|T|$ and $n_2=0$ (the hypothesis of (1), $Z_L$-oddness, is kept). Then $12|T|\le56|T|-56\chi(\phi)$, i.e. $44|T|\ge56\chi(\phi)$, i.e. $|T|\ge\frac{56}{44}\chi(\phi)=\frac{14}{11}\chi(\phi)$. Correct; $n_1$ means exactly what is needed.

**$\psi_{3,b}$.** A decomposition over $\mathcal D(3,b)$ consists of $Z_L$-odd stabilizer states ([[S0326]], definition), and $\psi_{3,b}=W_3\otimes W_b$ with $\phi=W_b\ne0$, $b\ge1$. By [[S0030]], $\chi(W_b)=\lceil b/2\rceil$. So every product decomposition over $\mathcal D(3,b)$ has $|T|\ge\frac{14}{11}\lceil b/2\rceil$. Correct.

Arithmetic in the Description (not part of the Statement, checked anyway): slope $\frac12\cdot\frac{14}{11}=\frac7{11}$; $\frac{14}{11}\approx1.273>\frac54>\frac{56}{51}\approx1.098>\frac{27}{25}=1.08$, so the claimed improvements are right; at $b=3$, $\frac{14}{11}\cdot2=\frac{28}{11}\approx2.55$, so $|T|\ge3$, attained by the all-product block decomposition of 3.4 (and $\gamma(3,3)=3$). At $b=6$: $\lceil\frac{42}{11}\rceil=4\le5$. No arithmetic slip.

### 5 Part (2)

#### 5.1 "If": $\chi(\phi)=1\Rightarrow\chi(W_3\otimes\phi)=2$

Write $\phi=c\,r$, $c\ne0$, $r$ a stabilizer state.
- Upper bound: by [[S0030]] at $n=3$, $\chi(W_3)=\lceil3/2\rceil=2$, say $W_3=a_1\sigma_1+a_2\sigma_2$. Then $W_3\otimes\phi=ca_1\,\sigma_1\otimes r+ca_2\,\sigma_2\otimes r$, and tensor products of stabilizer states are stabilizer states. So $\chi\le2$. (Explicitly: $W_3=(|100\rangle+|010\rangle)+|001\rangle$.)
- Lower bound: $\chi(W_3\otimes\phi)\ne1$. If $W_3\otimes r=\kappa\sigma$ with $\sigma$ a stabilizer state, the supports agree; the support of $\sigma$ is an affine subspace, of size a power of $2$, while $W_3\otimes r$ has support $\{e_1,e_2,e_3\}\times\operatorname{supp}r$, of size $3\cdot2^j$. Contradiction. (Equivalently, contracting $R$ with a basis bra $\langle y|$, $r(y)\ne0$, would make $W_3$ a multiple of a stabilizer state.) And $\chi\ne0$ since $\phi\ne0$.

So $\chi(W_3\otimes\phi)=2$. The source's one-line justification ("not a stabilizer state and $\chi(W_3)=2$") is right; the support argument above fills in "not a stabilizer state". The edge case $\chi(W_3\otimes\phi)=1$ is thereby excluded. More generally, for every $\phi\ne0$, $\chi(W_3\otimes\phi)\ge2$ by the same contraction argument.

#### 5.2 "Only if": $\chi(W_3\otimes\phi)=2\Rightarrow\chi(\phi)=1$

Let $T=\{s_1,s_2\}$, $W_3\otimes\phi=c_1s_1+c_2s_2$, be optimal. Then $c_1,c_2\ne0$ and $s_1,s_2$ are not proportional (else $\chi\le1$).

Step 1 ($Z_L$-odd terms). Apply [[S0316]] to the target $W_3\otimes\phi\ne0$ with $P=Z_L$ (indeed $Z_L(W_3\otimes\phi)=-W_3\otimes\phi$) and $Q=X_1$ (Hermitian, anticommutes with $Z_L$). Every term of every optimal decomposition satisfies $Z_Ls_i=\pm s_i$. The sign is $-$: if $Z_Ls_1=+s_1$, apply $\Pi^-=\frac12(\mathbb 1-Z_L)$, which fixes the target and kills $s_1$, giving $W_3\otimes\phi=c_2\Pi^-s_2$ with $\Pi^-s_2\in\{0,s_2\}$ by the dichotomy just proved, so $\chi\le1$, contradiction. The statement of [[S0316]] gives only $\pm$ for a general target (its "Consequently" clause fixes the sign only for $\psi_{a,b}$ and Dicke states), so this extra line is needed; the route file gives it in Section 1.5 (A3). Wording issue only.

Step 2 (Theorem A). [[S32800]] applies to $T$ (it needs no optimality): $51\cdot2\ge56\chi(\phi)-5t_4\ge56\chi(\phi)-10$, so $\chi(\phi)\le\frac{112}{56}=2$. If $\chi(\phi)=2$: $102\ge112-5t_4$ forces $t_4\ge2$, so $t_4=2$: both terms have Schmidt rank $4$. (Part (1) gives the same: $12n_1+5n_2\le56(2-2)=0$.)

Step 3 ([[S32803]]). Its hypotheses hold: $s_1,s_2$ stabilizer states on $L\cup R$, $Z_Ls_i=-s_i$, reduced states of rank $4$ on $L$, $c_1,c_2\ne0$, $c_1s_1+c_2s_2=W_3\otimes\phi$. It gives $\phi=0$, contradicting $\phi\ne0$. Hence $\chi(\phi)\ne2$, so $\chi(\phi)\le1$, and $\chi(\phi)=1$ because $\phi\ne0$.

The source's remark that both coefficients are nonzero "since one term of Schmidt rank $4$ cannot equal a product" is also valid; optimality already gives it.

#### 5.3 Edge cases

- $\chi(W_3\otimes\phi)=1$ never happens (5.1), so "$=2$" in (2) is the same as "$\le2$".
- $R=\emptyset$ ($\phi$ a nonzero scalar): $\chi(\phi)=1$ and $\chi(W_3)=2$, so (2) holds trivially; (1) also holds (each $k_\beta\le|T|-1$ because the scalar image is nonzero; with all terms of rank $1$ it reads $|T|\ge\frac{56}{44}$, i.e. $|T|\ge2$). But [[S32800]] is stated for $m\ge1$ and Schmidt rank $2$ or $4$ needs $R\ne\emptyset$; see Problem 3.
- The Description's "So $W_3\otimes\phi$ needs at least $\chi(\phi)+1$ terms when $\chi(\phi)=2$" follows: $\chi(W_3\otimes\phi)\ge\chi(\phi)=2$ by contraction with any $\beta\in\mathcal B$, and $\ne2$ by (2).

### 6 Problems found

No fatal problem and no gap. Four wording issues.

1. **Missing citations (wording issue).** The Statement uses $\psi_{3,b}$ (defined in [[S0301]]) and $\mathcal D(3,b)$ (defined in [[S0326]]), neither of which is in `uses`. Fix: add [[S0301]] and [[S0326]] to `uses`. The $15$-count uses the compressed-picture bijection (stabilizer states of $\mathcal O$ = two-qubit stabilizer states), which rests on [[S0373]] (1) and appears only inside the proof of [[S32800]] (Lemma 2 (a)), not in its Statement. Fix: add [[S0373]] to `uses` as well.

2. **Sign of the terms in (2) (wording issue).** The Description says the optimal $|T|=2$ decomposition "is $Z_L$-odd by [[S0316]]". [[S0316]]'s Statement gives $Z_Ls=\pm s$ for a general target; the sign $-$ needs the one line of 5.2, Step 1 (project by $\frac12(\mathbb 1-Z_L)$; an even term would be dropped, contradicting optimality). Fix: add "(a $Z_L$-even term would be removed by $\frac12(\mathbb 1-Z_L)$)" to the Description.

3. **Number of $R$-qubits (wording issue).** [[S32800]] assumes $|R|=m\ge1$; S32941 says only "a vector on qubits $R$". The statement is true for $R=\emptyset$ (5.3), so nothing breaks, but the cited theorem does not literally cover it. Fix: either add "$m\ge1$ qubits $R$" or note that the case $R=\emptyset$ is the trivial $\chi(W_3)=2$.

4. **"If" direction justification (wording issue).** "$W_3\otimes\phi$ is not a stabilizer state" (route file 3.2 (b)) should say "not a multiple of a stabilizer state" and give the reason (support of size $3\cdot2^j$, 5.1). Fix: one clause in the Description.

Not a problem, but worth recording: the bound $12$ is attained (by $\lambda=\frac12(e_1+e_2+e_3+|111\rangle)$, the product terms of the $\psi_{3,3}$ block decomposition), and the product bound $\frac{14}{11}\chi(\phi)$ is attained at $\psi_{3,3}$, so the per-term counts are sharp; the only loss is in the double count, as the source says.

Recommended status change: `proved` to `refereed`, with this file in `referees`, the four fixes applied to `uses` and the Description (the `## Statement` needs no change).

# 02-referee-s35470

## Referee report on S35470 (matching lemma, polynomial support ceiling)

Verdict: Correct

### 1. Summary

All four clauses (a)-(d) of the Statement of S35470 follow from the proof in `attacks/round53-pg/02-support-rank-adversary.md` (Lemma R, Lemma 1.2, Lemma 1.3, Theorem 1.4, Corollary 1.5), from [[S33171]] and from [[S0030]]; I re-derived every step and every constant ($384=3!\cdot2^6=3!\cdot4^3$) myself. The only issues are wording and card hygiene: $S_1(K)=2K$ needs $K$ an integer, and the Description's adoption condition points the other way from what happened.

Sources read: the card; its predecessor S35260 (`ledger/cards/S35260-support-ceiling-matching-and-links.md`); Sections 1.1 and 1.3 of the proof file; cards S0001, S0004, S0030, S33171; `attacks/round53-pg/08-referee-02.md` Sections 1.1, 2, 3. I treated referee 08 as non-independent and checked each step from scratch.

### 2. Definitions fixed

- $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$. "On a layer" means $g\ne0$ and $\operatorname{supp}g\subseteq\Lambda_k$ (a $\Lambda_k$-vector, coefficients arbitrary nonzero on the support).
- $\chi$ is the stabilizer rank of [[S0001]] (least number of stabilizer states in a linear combination; $\chi(0)=0$).
- $S_k(K)=\sup_n\sup\{|\operatorname{supp}g|:g\text{ a }\Lambda_k\text{-vector},\ \chi(g)\le K\}\in[1,\infty]$. Since $\Lambda_0=\{0\}$, $S_0\equiv1$. A priori $S_k(K)$ may be $+\infty$; (b) shows it is finite.
- $\beta_k=\limsup_{K\to\infty}\log S_k(K)/\log K$.
- $\nu(g)$: the largest number of points of $\operatorname{supp}g$ with pairwise disjoint supports. Since $x\mapsto\operatorname{supp}x$ is injective, this is the matching number of the $k$-uniform support hypergraph $H(g)=\{\operatorname{supp}x:x\in\operatorname{supp}g\}$.
- $W_n=D^n_1$ ([[S0004]]); $\chi(W_n)=\lceil n/2\rceil$ ([[S0030]]).
- Weighted $W$ ([[S33171]]): for $m\ge1$, any $\zeta$ and nonzero $\alpha_t$, $\chi(\zeta|0^m\rangle+\sum_t\alpha_t|e_t\rangle)\ge\lceil m/2\rceil$.
- (d): $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$, $M=\{x:|x|\equiv3\ (4)\}=\Lambda_3\sqcup E_n$ (disjoint union, since the weights $\equiv3$ mod 4 are $3,7,11,\dots$).

### 3. Clauses

#### Lemma R (used by (a) and (b))

Claim: for an injective affine $\phi:\mathbb F_2^m\to\mathbb F_2^n$, $\phi(y)=c+Ly$, and any stabilizer state $s$, $s\circ\phi$ is a stabilizer state (up to scale) or $0$. Then by linearity $\chi(f\circ\phi)\le\chi(f)$.

Check. (i) $\operatorname{im}\phi$ is an affine subspace, an intersection of hyperplanes $\{a\cdot x=b\}$. So $s\mapsto s\mathbf 1_{\operatorname{im}\phi}$ is a product of Pauli projectors $\frac12(1+(-1)^bZ^a)$; each sends a stabilizer state to a stabilizer state or $0$. (ii) Extend $L$ to an invertible $\hat L$ with $\hat L(y,0)=Ly$. The map $h(z)=f(c+\hat Lz)$ is the permutation $|z\rangle\mapsto|c+\hat Lz\rangle$ applied in reverse: a CNOT circuit followed by $X^c$, which is Clifford. (iii) $h$ is supported on $z_{m+1}=\dots=z_n=0$, because $\operatorname{im}\phi=c+\hat L(\mathbb F_2^m\times0)$. Applying $\langle0|$ to those qubits (a post-selected $Z$-measurement) keeps a stabilizer state a stabilizer state or $0$. (iv) The result is $y\mapsto f(c+Ly)=(f\circ\phi)(y)$.

Correct. The special case $\phi(y)=e_u+\iota_u(y)$, where $\iota_u$ inserts a $0$ at coordinate $u$, is $\langle1|_u$.

#### (a) Matching lemma: $\chi(g)\ge\lceil\nu(g)/2\rceil$ for $k\ge1$

Let $m=\nu(g)$ and let $x^1,\dots,x^m\in\operatorname{supp}g$ have pairwise disjoint supports $X_t$. Since $g\ne0$ and $k\ge1$, $m\ge1$ and each $X_t$ is nonempty with $|X_t|=k$. Put $\phi(y)=\sum_ty_t\mathbf 1_{X_t}$. It is linear, and injective because the $X_t$ are nonempty and disjoint. Its weight is $|\phi(y)|=k|y|$. Hence $(g\circ\phi)(y)\ne0$ forces $k|y|=k$, i.e. $|y|=1$; and $(g\circ\phi)(e_t)=g(x^t)\ne0$. So
$$g\circ\phi=0\cdot|0^m\rangle+\sum_{t=1}^mg(x^t)|e_t\rangle .$$
This is exactly the form of [[S33171]] with $\zeta=0$ and $\alpha_t=g(x^t)\ne0$. The origin term is $g(0)=0$ because $0\notin\Lambda_k$ for $k\ge1$. Lemma R then [[S33171]] give $\chi(g)\ge\chi(g\circ\phi)\ge\lceil m/2\rceil$.

How S0030 and S33171 enter. Only [[S33171]] is used, applied to the restriction of $g$ to the $m$-dimensional linear flat $\operatorname{span}\{x^t\}$, a sub-configuration. No projection beyond the Pauli projectors inside Lemma R is needed. [[S0030]] alone would not suffice, because the coefficients $g(x^t)$ are arbitrary; [[S33171]] covers them.

Small cases. $k=1$, $g=W_5$: $\nu=5$, bound $3=\chi(W_5)$; sharp. $k=2$, $g=(|01\rangle+|10\rangle)^{\otimes2}$: support $\{0101,0110,1001,1010\}$, $\nu=2$, bound $1=\chi(g)$. $k=2$, $g=W_a\otimes W_b$: $\nu=\min(a,b)$, bound $\lceil\min(a,b)/2\rceil$, consistent with the restriction bound $\lceil\max(a,b)/2\rceil$. **Correct.**

#### (b) $S_k(K)\le2kK\,S_{k-1}(K)$, $S_k(K)\le k!(2K)^k$, $S_1(K)=2K$

Take $k\ge1$, $K\ge1$ and a $\Lambda_k$-vector $g$ with $\chi(g)\le K$. Let $\mathcal M$ be a maximum matching of $H(g)$, $|\mathcal M|=\nu$, and $U=\bigcup\mathcal M$, so $|U|=k\nu$. By (a), $\lceil\nu/2\rceil\le K$; since $K$ is an integer (or by $\nu/2\le\lceil\nu/2\rceil$), $\nu\le2K$, so $|U|\le2kK$. Every edge meets $U$: an edge disjoint from $U$ could be added to $\mathcal M$, contradicting maximality (maximal suffices). Hence $|\operatorname{supp}g|\le\sum_{u\in U}\deg_H(u)$.

Link step. $\deg_H(u)=|\{x\in\operatorname{supp}g:x_u=1\}|=|\operatorname{supp}\langle1|_ug|$. Here $\langle1|_ug$ is a vector on $n-1$ qubits supported in $\Lambda_{k-1}$, and $\chi(\langle1|_ug)\le\chi(g)\le K$ by Lemma R. If it is $0$, the degree is $0$; otherwise it is a $\Lambda_{k-1}$-vector of rank $\le K$, so its support is at most $S_{k-1}(K)$. (The supremum in $S_{k-1}$ is over all $n$, so the change $n\to n-1$ is harmless.) Hence $|\operatorname{supp}g|\le2kK\,S_{k-1}(K)$, and taking the supremum gives $S_k(K)\le2kK\,S_{k-1}(K)$. This holds in $[1,\infty]$, and by induction everything is finite.

Induction. $S_0=1$ gives $S_k(K)\le\prod_{j=1}^k2jK=k!\,(2K)^k$. Values: $S_1\le2K$, $S_2\le8K^2$, $S_3\le48K^3$.

$S_1(K)=2K$. The upper bound is the case $k=1$. For the lower bound, $W_{2K}$ is a $\Lambda_1$-vector with support $2K$ and $\chi(W_{2K})=K$ ([[S0030]]). This needs $K\in\mathbb Z_{\ge1}$. For real non-integer $K$, $S_1(K)=S_1(\lfloor K\rfloor)=2\lfloor K\rfloor\ne2K$ (wording issue W1).

Small cases. $k=1,K=1$: $S_1(1)=2$, attained by $|01\rangle+|10\rangle$. $k=2,K=1$: the bound is $8$, and the true value is $S_2(1)=4$ (Lemma F of the source: the largest flat in $\Lambda_2$ has dimension $2$). In the example $(|01\rangle+|10\rangle)^{\otimes2}$, $U$ is all four qubits, each link is a copy of $|01\rangle+|10\rangle$ of support $2$, and the count is $4\cdot2=8\ge4$. Consistent. **Correct.**

#### (c) Exponent chain

- $\beta_0=0$: $S_0\equiv1$, so $\log S_0(K)/\log K=0$.
- $\beta_1=1$: $S_1(K)=2K$ on integers, and $\log(2K)/\log K\to1$. For real $K$, $2\lfloor K\rfloor$ gives the same limit.
- $\beta_j\ge1$ for $j\ge1$. The sum of $K$ copies of $(|01\rangle+|10\rangle)^{\otimes j}$ on disjoint blocks of $2j$ qubits (padded with $|0\rangle$) is a $\Lambda_j$-vector. Its supports are disjoint, so its support size is $2^jK$, and $\chi\le K$ by subadditivity. Hence $S_j(K)\ge2^jK$. (Alternatively, $\beta_j\ge\beta_1=1$ by monotonicity, below.) For $k\ge2$ this gives $1\le\beta_{k-1}$.
- $\beta_{k-1}\le\beta_k$. The map $g\mapsto g\otimes|1\rangle$ sends a $\Lambda_{k-1}$-vector to a $\Lambda_k$-vector with the same support size, and $\chi(g\otimes|1\rangle)\le\chi(g)$. So $S_{k-1}(K)\le S_k(K)$ for every $K$.
- $\beta_k\le\beta_{k-1}+1$. From (b), $\frac{\log S_k(K)}{\log K}\le\frac{\log(2kK)}{\log K}+\frac{\log S_{k-1}(K)}{\log K}$. Use $\limsup(a+b)\le\limsup a+\limsup b$, with both terms finite since $S_{k-1}(K)\le(k-1)!(2K)^{k-1}$, and $\log(2kK)/\log K\to1$.
- $\beta_{k-1}+1\le k$. By induction from $\beta_1=1$ and the previous step, $\beta_j\le j$ for all $j\ge1$. So $\beta_{k-1}\le k-1$ for $k\ge2$.

At $k=1$ the chain would assert $\beta_0\ge1$, which is false. The card correctly restricts the chain to $k\ge2$ and states $\beta_0$, $\beta_1$ separately. Check at $k=2$: $1\le\beta_1=1\le\beta_2\le2\le2$. **Correct.**

#### (d) $N(K)\le S_3(2K)\le384K^3$

Let $f=\sum_{j=1}^{K'}c_js_j$ with $K'\le K$ stabilizer states, and $f|_{E_n}=0$. ($K\ge1$ is implicit; if $K'=0$, then $f=0$.)

1. Odd parts. $P=\frac12(1-Z^{\otimes n})$ acts by $(Ps)(x)=s(x)[|x|\text{ odd}]$. It is a Pauli projector, so $Ps_j$ is a stabilizer state or $0$. Set $f_o=\sum_jc_jPs_j=Pf$. It agrees with $f$ on odd $x$, in particular on $M$.
2. Sieve. For a vector $s$ supported on odd weights, $(S^{\otimes n}s)(x)=i^{|x|}s(x)$, so $\frac12(s+iS^{\otimes n}s)(x)=\frac12(1+i^{|x|+1})s(x)$. For $|x|\equiv1$ (4) the factor is $\frac12(1+i^2)=0$; for $|x|\equiv3$ (4) it is $\frac12(1+i^4)=1$. So $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$. With $s=Ps_j$, both $Ps_j$ and $S^{\otimes n}Ps_j$ are stabilizer states (or $0$), since $S^{\otimes n}$ is Clifford. Hence $f\mathbf 1_M=f_o\mathbf 1_M$ has $\chi\le2K'\le2K$.
3. Support. Since $M=\Lambda_3\sqcup E_n$ and $f|_{E_n}=0$, $f\mathbf 1_M=f\mathbf 1_{\Lambda_3}$. If it is $0$, then $f$ vanishes on $\Lambda_3$. Otherwise it is a $\Lambda_3$-vector of rank $\le2K$, so $|\{y\in\Lambda_3:f(y)\ne0\}|\le S_3(2K)$, using monotonicity of $S_3$ in $K$.
4. Constant. $S_3(2K)\le3!\,(2\cdot2K)^3=6\cdot64K^3=384K^3$, and $384=3!\cdot2^6$. Equivalently $48\cdot(2K)^3=384K^3$.

The odd projection is necessary: on even $x$ the sieve factor $\frac12(1+i^{|x|+1})=\frac12(1\pm i)$ is nonzero.

Small case ($K=1$). For a 6-set $B$, the state $\mathbf 1_{O_B}$ (odd-weight vectors supported in $B$, an affine flat, so one stabilizer state) has weights $1,3,5<7$ and therefore vanishes on $E_n$. It is nonzero on $\binom63=20$ points of $\Lambda_3$, and $20\le384$. Its sieve image is $D^6_3$, of rank $\le2$, which is consistent with $S_3(2)\ge20$. It also exceeds $S_3(1)=8$ (Lemma F), so the factor $2$ in $S_3(2K)$ cannot be dropped in this argument. **Correct, for every $K\ge1$**; the clause is stated only at layer $3$, which is where the $k=3$ case of (b) is used.

### 4. Problems found

- **W1 (wording issue).** "$S_1(K)=2K$" holds for integers $K\ge1$. For real $K$, $S_1(K)=2\lfloor K\rfloor$. Fix: read $K\in\mathbb Z_{\ge1}$ throughout. Every other clause is unaffected, because $\chi$ takes integer values.
- **W2 (wording/hygiene, not mathematical).** The Description says to replace S35260 "only if the Statement of S35260 asserts the exponent chain ... at $k=1$; otherwise discard this card". The Statement of S35260 does not contain the exponent chain at all: the chain is only in its Description, and there it reads $\beta_{k-1}\le\beta_k\le\beta_{k-1}+1\le k$, without the leading $1\le$. That form is true even at $k=1$ ($0\le1\le1\le1$); the false form $1\le\beta_0$ appears only in Theorem 1.4 of the source file. By its own rule S35470 should have been discarded. It was adopted instead, and S35260 is deprecated with `superseded_by: S35470`. Since the Statement of S35470 contains everything in S35260's Statement plus the correct clause (c), keeping S35470 is harmless. Fix: edit the Description sentence (outside the immutable Statement) to say that S35470 supersedes S35260 and adds the corrected exponent chain.
- **W3 (wording issue, minor).** In (d), "at most $K$ stabilizer states" implicitly needs $K\ge1$, as inherited from the Statement's preamble. Nothing to fix.
- No fatal problem and no gap. The proof cites only [[S33171]] (refereed) and [[S0030]] (refereed), and proves Lemma R in the source, which I re-checked above. `uses` lists [[S0001]], [[S0004]], [[S0030]], [[S33171]], which is complete.
