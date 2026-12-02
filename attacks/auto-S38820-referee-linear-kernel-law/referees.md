# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s38820

## Referee report: S38820 (linear kernel law, corrected)

Card: `ledger/cards/S38820-linear-kernel-law-corrected-averaging-step-for-delta-prime-positive-supersedes-S38604.md`.
Sources read: the card (Statement, Description); S0001; S38600; `attacks/round59-bk-star/01-linear-merge-law.md` §1.0-§1.2; `attacks/round59-bk-star/07-referee-01.md` §1.1-§1.3. Every step below is re-derived independently. No Bash, no computation.

### 1. Verdict

Verdict: Correct

All four items hold exactly as stated, with their hypotheses, and the written proof is complete once the literal reading $\chi(0)=0$ of S0001 (the empty sum, $r=0$) is made explicit. The only problems are wording issues: the implicit ambient space and domain of the maps, the reliance on $\chi(0)=0$, and the scalar normalization of "stabilizer state"; none changes the truth of the Statement.

Conventions used throughout. All vectors of $V$ live in a fixed space $\mathcal H_n=(\mathbb C^2)^{\otimes n}$ (a sum of stabilizer states on different qubit numbers is undefined, so this is forced), hence $V$ is finite-dimensional. Each $F$ in the finite set is a linear map $\mathcal H_n\to\mathcal H_{R'_F}$ (its domain must contain all stabilizer states it is asked about; its codomain must be a qubit space for "stabilizer state" to make sense there; codomains may differ between maps). Write $K(F)=\dim(V\cap\ker F)$, $G=\{F:\chi(F\Theta)\ge h\}$ ("good"), and $\mathcal D(F)$ the weight of $F$. The support is $\{F:\mathcal D(F)>0\}$, a finite set.

On $\chi(0)$: S0001 defines $\chi(\psi)$ as the least $r$ with $\psi=\sum_{i=1}^r c_i\phi_i$. For $\psi=0$ the empty sum ($r=0$) qualifies, so $\chi(0)=0$. This is load-bearing: under the alternative convention $r\ge1$ one would get $\chi(0)=1$, and (i) would fail (take $V\ne\{0\}$, $h=1$, $\mathcal D$ the point mass at the zero map: then $q=1$ and (i) would read $\dim V\ge1+\dim V$). Referee 07 (§1.1) also invokes $\chi(0)=0$. I referee under the literal reading $\chi(0)=0$.

### 2. Item (i)

Claim: $\dim V\ge qh+\mathbb E_{F\sim\mathcal D}K(F)$.

Proof check. For each $F$, rank-nullity for $F|_V$ gives $\dim V=\dim F(V)+K(F)$ (finite dimension). Averaging over the finitely supported $\mathcal D$: $\dim V=\mathbb E\dim F(V)+\mathbb E K(F)$. It remains to show $\mathbb E\dim F(V)\ge qh$. For $F\in G$, S38600 gives $\dim F(V)\ge\chi(F\Theta)\ge h$. For $F\notin G$, $\dim F(V)\ge0$. Hence $\mathbb E\dim F(V)\ge\sum_{F\in G}\mathcal D(F)\,h=qh$ (the off-$G$ terms are dropped as $\ge0$). Correct. The hypothesis $h\ge0$ is not used by this step; for $h<0$ one has $q=1$ and (i) still holds trivially.

Does S38600 say exactly what is needed? S38600: $V$ a linear space of vectors on $n$ qubits spanned by stabilizer states, $\Theta\in V$, $F$ linear from vectors on the $n$ qubits to vectors on a qubit set $R'$, sending every stabilizer state to a stabilizer state or $0$; conclusion $\chi(F\Theta)\le\dim F(V)$. The hypotheses of S38820 on $V$, $\Theta$ and each $F$ are the same (with the implicit $n$ and $R'_F$ above), and S38600 is applied to one map at a time, so different codomains are harmless. I also re-derived S38600: $F(V)$ is spanned by the nonzero $Ft$, $t$ in a stabilizer spanning set of $V$; these are stabilizer states (up to scalar), a spanning set contains a basis, and $F\Theta\in F(V)$, so $\chi(F\Theta)\le\dim F(V)$. If $F(V)=\{0\}$ the basis is empty and $F\Theta=0$, $\chi(0)=0$. Correct.

Edge cases.
- $h=0$: $\chi\ge0$ always, so $q=1$, and (i) reads $\dim V\ge\mathbb E K(F)$, true since $K(F)\le\dim V$.
- $\Theta=0$ or $F\Theta=0$: $\chi(F\Theta)=0$, so such $F$ is good iff $h=0$; in either case the bound $\dim F(V)\ge h\cdot\mathbf 1_G$ holds. For the zero map with $h>0$ it is not good and contributes $0$. Correct.
- $V=\{0\}$: then $\Theta=0$, $K\equiv0$, $q=\mathbf 1[h=0]$, and (i) reads $0\ge0$. Correct.
- Maps not injective on stabilizer states (two stabilizer states with proportional or equal images, or killed states): S38600 never uses injectivity; only the image of a spanning set. Correct.
- Non-integer $h$: allowed; nothing changes.

### 3. Item (ii)

Claim: for a basis $T$ of $V$ of stabilizer states and every such $F$, $K(F)=|\{t:Ft=0\}|+(N-\rho)+(\rho-\dim F(V))$, all terms $\ge0$.

Proof check. Let $\mathrm{Kill}=\{t\in T:Ft=0\}$ and $S=T\setminus\mathrm{Kill}$, so $|S|=N$. The coordinate map $\mathbb C^T\to V$, $a\mapsto\sum_ta_tt$, is an isomorphism, and it carries $\{a:\sum_ta_tFt=0\}$ onto $V\cap\ker F$. Since $Ft=0$ for $t\in\mathrm{Kill}$, this set is $\mathbb C^{\mathrm{Kill}}\oplus\ker\beta$ with $\beta:\mathbb C^S\to F(V)$, $a\mapsto\sum_{t\in S}a_tFt$. The map $\beta$ is onto, because $F(V)=\mathrm{span}\{Ft:t\in T\}=\mathrm{span}\{Ft:t\in S\}$. So $\dim\ker\beta=N-\dim F(V)$ and $K(F)=|\mathrm{Kill}|+N-\dim F(V)$, which is the displayed identity after inserting $\pm\rho$. Correct.

Nonnegativity. $|\mathrm{Kill}|\ge0$ trivially. Each nonzero $Ft$ lies in exactly one line, $\mathbb C\,Ft$, so $\rho=|\{\mathbb C\,Ft:t\in S\}|\le N$. Choosing one $Ft$ per line gives $\rho$ vectors whose span contains every $Ft$, $t\in S$ (each is a multiple of its representative), hence $F(V)$; so $\dim F(V)\le\rho$. Correct.

Definition of $\rho$ when images are proportional. $\rho$ counts lines, not terms; it is well defined because a nonzero vector determines its line. Proportional images $Ft'=cFt$ ($c\ne0$) are counted once and contribute $1$ to $N-\rho$ (a "merge"); equal images are the case $c=1$. Correct.

Edge cases. $V=\{0\}$: $T=\emptyset$, all terms $0$. $F=0$ on $V$: $|\mathrm{Kill}|=|T|=\dim V$, $N=\rho=\dim F(V)=0$. Neither admissibility of $F$ nor the stabilizer property of $T$ is used: the identity holds for any basis $T$ of $V$ and any linear $F$ on the ambient space. The phrase "for every such $F$" is therefore harmless under any reading (admissible maps, or maps in the support of $\mathcal D$).

### 4. Item (iii)

Claim: if $U_1,\dots,U_k\subseteq V$ have direct sum, then $K(F)\ge\sum_l\dim(U_l\cap\ker F)$ for every linear $F$.

Proof check. Put $W_l=U_l\cap\ker F\subseteq V\cap\ker F$. If $\sum_lw_l=0$ with $w_l\in W_l\subseteq U_l$, directness of $\sum U_l$ gives all $w_l=0$; so $\sum_lW_l$ is direct and $\dim\sum_lW_l=\sum_l\dim W_l$. Since $\sum_lW_l\subseteq V\cap\ker F$, the inequality follows. Correct. Admissibility is not used, as the Statement says ("every linear map"). Edge cases: $k=0$ (empty sum, $0\le K$), some $U_l=\{0\}$, $V=\{0\}$: all trivial. "Sum is direct" is the standard notion (each element of $\sum U_l$ has a unique decomposition), which is what the step uses; pairwise trivial intersection would not suffice, but the Statement does not say that.

### 5. Item (iv)

Claim: for real $\delta'>0$, if $V\ne\{0\}$ and $\mathbb EK\ge(\delta'+1-q)\dim V$, then some $F$ with $\mathcal D(F)>0$ and $F\in G$ has $K(F)\ge\delta'\dim V$.

Proof check. Since $0\le K(F)\le\dim V$,
$$\mathbb E[\mathbf 1_GK]=\mathbb EK-\mathbb E[\mathbf 1_{G^c}K]\ge\mathbb EK-(1-q)\dim V\ge\delta'\dim V>0,$$
the last step by $\delta'>0$ and $\dim V\ge1$. Now $\mathbb E[\mathbf 1_GK]=\sum_{F\in G,\ \mathcal D(F)>0}\mathcal D(F)K(F)$. This sum is positive, so the index set is nonempty: a good $F$ in the support exists. With $M=\max\{K(F):F\in G,\ \mathcal D(F)>0\}\ge0$ we get $\mathbb E[\mathbf 1_GK]\le qM\le M$ (as $q\le1$, $M\ge0$). So $M\ge\delta'\dim V$, attained by some good $F$ in the support. Correct; the card's two-line proof is exactly this, and its inequality $\max_{\rm good}K\ge\mathbb E[\mathbf 1_{\rm good}K]$ is right because $q\le1$ and $K\ge0$.

"Support of $\mathcal D$": $\mathcal D$ lives on a finite set, so the support is $\{F:\mathcal D(F)>0\}$, and the argument only ever sums over it. A good map of weight $0$ is never produced. Correct.

"Good": the Statement spells it out as $\chi(F\Theta)\ge h$, the same event that defines $q$. Consistent.

Is $\delta'>0$ needed? Yes. For $\delta'\le0$ the conclusion for a good $F$ is automatic ($K\ge0\ge\delta'\dim V$), so the claim would say "$q>0$", which the hypothesis does not force. The card's counterexample checks: $h=1$, $V\ne\{0\}$, $\mathcal D$ the point mass at the zero map (admissible: every stabilizer state goes to $0$). Then $F\Theta=0$, $\chi(0)=0<1$, $q=0$, $\mathbb EK=\dim V\ge(\delta'+1)\dim V$ for $\delta'\le0$, but no good map exists. So strictness is necessary; the alternative fix "$\delta'\ge0$ plus $q>0$" would also work but is not what is stated.

Is $V\ne\{0\}$ needed? Yes. For $V=\{0\}$, $\Theta=0$, $h>0$: hypothesis $0\ge0$ holds, $q=0$, no good map. The Statement excludes it. Correct.

$h=0$: $q=1$, every map is good, the hypothesis is $\mathbb EK\ge\delta'\dim V$, and the conclusion (some $F$ in the support with $K(F)\ge\delta'\dim V$) is the averaging principle. Correct.

$\delta'>q$: then $(\delta'+1-q)\dim V>\dim V\ge\mathbb EK$, so the hypothesis is never met; the item is vacuous there, not false.

Inequality direction. The conclusion is a lower bound on the kernel of one good map, $K(F)\ge\delta'\dim V$, i.e. $\dim F(V)\le(1-\delta')\dim V$, which is the BK$^*_{\dim}$ direction used in S38601/S38602 (combined with S38600: $h\le\chi(F\Theta)\le\dim F(V)\le(1-\delta')\dim V$). The hypothesis is a lower bound on the average kernel. Both directions are the right ones and match the proof.

Admissibility is not used in (iv): only $0\le K\le\dim V$.

### 6. Problems found

1. **Wording issue: $\chi(0)=0$ is load-bearing but implicit.** Item (i) (through S38600) and the counterexamples in the Description need $\chi(0)=0$. S0001 gives it under the literal reading (least $r\ge0$, empty sum), but does not say so. With the convention $\chi(0)=1$ item (i) is false (zero map, $h=1$; see §1). Fix: add to the Description of S38820 (and ideally S0001's Description) "Here $\chi(0)=0$ (empty sum)."
2. **Wording issue: ambient space and domain of the maps.** The Statement does not name the qubit number $n$ of $V$, nor the domain and codomain of the maps. Forced reading: $V\subseteq(\mathbb C^2)^{\otimes n}$, each $F$ defined on $(\mathbb C^2)^{\otimes n}$ with values in some qubit space $\mathcal H_{R'_F}$, as in S38600. Fix: state "on $n$ qubits" and "linear maps from vectors on the $n$ qubits to vectors on a qubit set" in a successor if the card is ever restated; no change needed for correctness.
3. **Wording issue: scalar normalization of "stabilizer state".** If stabilizer states were normalized, bra contractions $\langle\sigma|_C\otimes I$ would not be admissible (they shrink norms), and the Instances would fall outside the hypotheses. The Statement is true under either reading (all steps are scale-invariant), and S0001's Lean pointer (`IsStabP`) includes nonzero scalar multiples. Fix: say "a nonzero multiple of a stabilizer state or $0$" in the Description.
4. **Wording issue: "for every such $F$" in (ii).** Ambiguous between admissible maps and maps in the support. Harmless: (ii) holds for every linear $F$ and every basis $T$ (stabilizer or not). Could be stated so.
5. **Wording issue (Description, not Statement): "Items (i)-(iii) are unchanged; (iii) needs no admissibility."** Also (ii) and (iv) need no admissibility; only (i) uses it, via S38600. Not an error.

Instances (context only, not part of the verdict). I checked them against file 01 §1.2 and referee 07 §1.3: the flat-bra claim ($|I|$ odd gives a nonzero sum of an odd number of fourth roots of unity, so $q=1$) and $q=1$ for S38252's distribution and for twisted contractions with $\alpha\in\{\pm1,\pm i\}$, $Q$ Pauli, are consistent with their sources. One caution: the uniform-bra and flat-bra instances are admissible only under the up-to-scalar reading of problem 3. I found no error in the list.

No fatal problem and no fixable gap. Recommendation: status may move to `refereed` with this file as the referee pointer; the wording fixes 1-3 belong in the Description and History.
