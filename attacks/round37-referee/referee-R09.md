# Referee R09 (round 37)

Cards S0402, S0404, S0406, S0408. Proof pointer for all four: `attacks/round26-towers/03-invariant-subwebs.md`.

Each batch card was read only up to `## History`, and each verdict was reached before any History of a batch card. The cited cards S0403 and S0405 were opened whole, so their round 36 verdicts were seen. Neither verdict concerns a batch card, and every step used here was rechecked by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0402 | Correct | yes | All clauses rechecked: $m(S)\le3$ excludes distinct flats, the common flat is $\mathbb F_2^6$, the ratio is forced, valuations are $-2$, and Lemma 2.3 leaves only scalars. Part A log agrees. |
| S0404 | Minor | yes | Case analysis on $a$ is sound in both directions. $O,e_2$ are undefined in the sealed text (read from S0403), and the sealed parenthetical cites refuted S0203; S4221 supplies it. |
| S0406 | Correct | yes | Z-only leaves partition $\Lambda_k$ into flats of size $\le2^k$, so $\chi\ge\binom nk2^{-k}$, against $c^*_k<2^{-k}$ from S0312 and S0310 by induction. The general $k$ argument is in the route. |
| S0408 | Minor | yes | Lemma 5.1, the telescoped identity and S0314 are right. $\delta\ge0$ is asserted without proof (one-qubit split), and $\delta(n-1,k)$ at $k=n-2$ falls outside the declared range; read by formula it holds. |

## 2. Clauses that stand

Not needed: no card is below Minor.

## 3. `uses` corrections

- S0402: none. S0110 and S0121 appear only in remarks.
- S0404: none. S0403 is invoked for $\chi(t_2)=2$, for "S is not two flats", and for the symbols $O,e_2$. S4221 is invoked for the equivalence.
- S0406: add S0041, which defines $\Lambda_k$ (now reached only through S0405).
- S0408: none.

## 4. Notes

**S0402.** (N): with $|A_1|\ge|A_2|$, either $A_1\subseteq S$ or a half of $A_1$ lies in $S$ with $|S|\le2|A_1|-1$, so $2^{m(S)}>|S|/4=9$. Lemma 2.1 gives $m(S)\le3$, which is the second derivative plus nondegeneracy.
(F): $\mathrm{aff}(S)=\mathbb F_2^6$, since $q$ restricted to a hyperplane coset has rank 4 and is not constant. The ratio $\rho$ equals $\rho_0$ off $S$, and $|\rho-\rho_0|$ is constant on $S$. The $\pm i$ case makes $S=\{R\text{ odd}\}$ an affine set, impossible at size 36. On $S$, $2\beta_1\tau_1=1$, so $v(\beta_j)=-2$.
Every 2-term decomposition has nonzero coefficients, so $e^{\min}(t)=2$ over all $V$ and $B$.
Lemma 2.3: $P\mathbf 1\in V_0$ gives $b=0$, then $(-1)^{B_q(\cdot,a)}\in V_0$ gives $a=0$. Conjugation by $\tau$ needs $\tau$ on all of $\mathbb F_2^6$, which holds.
"Non-identity" must mean non-scalar: $-I$ preserves every span. This matches the route ($a=b=0$) and S0209, so I do not count it as a slip.
Cross-check: the count of 135 dimension-3 flats equals the number of Lagrangians of $\mathrm{Sp}(6,2)$, all on $\{q=0\}$ by the Arf invariant, as Part A reports.

**S0404.** $\chi(t_2)=2$, so both projections are rank 1 and have constant modulus on a flat support. If $S\ne S+a$, the modulus is 1 on the symmetric difference, while $|1\pm u|\in\{0,\sqrt2,2\}$; so $S\cap(S+a)=\emptyset$.
$S+a=S$ forces $a=0$, or $a=\mathbf 1$ with $n\equiv2\ (4)$, using $e_i\in S$. Then $u\in\{\pm i\}$ gives support $S$, not a flat because $\mathrm{aff}(S)=O\ne S$. And $u\in\{\pm1\}$ gives two flats covering $S$.
The route quotes $|S|\ge2^{m(S)+2}$, which at $n=7$ needs the computed $m=2$. That is unnecessary: S0403 as sealed excludes two flats, and Lemma 3.1 alone gives $2^{m+1}\le16<28$. I also rechecked $m(S)=2$ at $n=7$ by hand; the all-weight-5 case complements into $\Lambda_2$ and uses Lemma 4.3.
Disjoint case: odd $|a|$ gives $2|S|=2^n$, false. Even $|a|$ gives $S+a=\{|x|\equiv3\ (4)\}$, so $a=\mathbf 1$, $4\mid n$.
Converse: $e_2(x+\mathbf 1)-e_2(x)=\frac{n^2}2-n|x|-\frac n2+|x|$ is odd for $4\mid n$, $|x|$ odd.
Parenthetical, per $P$: ($\Rightarrow$) take the pair $\Pi_\pm t_2$. ($\Leftarrow$) $Pt\ne\pm t$ gives both projections nonzero, and S4221 with $W=[M]$ gives the sum. Only clauses of S0203 that survive in S4221 are used.

**S0406.** $Z$-type projections are restrictions, so leaf cells partition $\mathbb F_2^n$. A leaf has values in $\{0,1\}$ and rank 1, so it is $\mathbf 1_G$ for a flat $G\subseteq\Lambda_k$. Lemma 4.3 holds: the map to coordinates of $\mathrm{supp}\,x_0$ is injective, since $x_0+w\in G$ has weight $k+|w|$.
S0405 makes the number of leaves equal to $\chi$. Induction: $c^*_2\le3/16<2^{-2}$, $c^*_3\le1/12<2^{-3}$, $c^*_k\le c^*_{k-2}c^*_2$, strict at each step. The threshold on $n$ depends on $k$, which the sealed "fixed $k$" allows.

**S0408.** Repair for $\delta(n,k)\ge0$: $\mathbf 1_{\Lambda^{(n)}_k}=\mathbf 1_{\Lambda^{(n-1)}_k}\otimes\delta_0+\mathbf 1_{\Lambda^{(n-1)}_{k-1}}\otimes\delta_1$, and $\chi(f\otimes s)\le\chi(f)$.
$\delta(n,k)+\delta(n-1,k)=\chi(D^{n-1}_{k-1})+\chi(D^{n-2}_k)+\chi(D^{n-2}_{k-1})-\chi(D^n_k)$ checks term by term. Lemma 5.1 holds on all of $2\le k\le n-2$, including $k=n-2$, where $\delta(n-1,k)$ must be read by its formula (all its terms exist).
S0314 applies at $(n-1,k-1)$ since $1\le k-1\le n-2$. The "in particular" clause is immediate.

## 5. Flags outside the batch

- S0404's sealed Statement cites [[S0203]], now refuted. Read it as S4221; the text cannot change.
- S0402's Description cites S0110(iii), which is refuted; S4181 is the replacement, and the rigidity remark stands there.
- S0406 and S0408 Descriptions cite S0210, deprecated with successor S4225.
- S0405's Description still cites S0400 (refuted, successor S4223) and S0203, though its History records the re-pointing.
- Route 03 §1 (Prop 1.1, Cor 1.2) repeats text of S0400, and its §3, §4 cite S0203; read them with S4223 and S4221.
