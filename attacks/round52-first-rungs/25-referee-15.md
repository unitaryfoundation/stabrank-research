# Referee line 25 (round 52): review of line 15, layer amplification

Status: DONE. No Wrong verdict on any Statement of line 15. Every reduction checks. Fixes: one deprecated citation (S0348), two overstated Description sentences (S33288's general barrier, S33289's calibration), one unsupported small-case claim (S33308), and a better hypothesis than IL3 (the integrated law IIL3). Main new finding: $D_2$-stability S33289 implies R2 (S32867). Fix cards S33420–S33427 in `cards-25/`; S33428–S33439 unused.

Referee: line 25, round 52. I did not write the object of review. Object: `15-layer-amplification.md`, cards `cards-15/` (S33280–S33309). Fix cards: `cards-25/` (S33420–S33439).

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave2b.md`; `ledger/TEMPLATE.md`.
- Object: `15-layer-amplification.md` in full; all thirty cards S33280–S33309.
- Ledger: [[S0301]] (Statement), [[S0309]], [[S0310]], [[S0311]], [[S0313]], [[S0314]], [[S0320]], [[S0323]], [[S0328]], [[S0338]], [[S0348]] (deprecated) and its successor [[S3796]], [[S0351]], [[S0371]], [[S0372]], [[S0622]], [[S0623]], [[S1125]].
- Round 52: `cards-03/` S32860, S32863, S32867; `07-referee-03.md` in full.
- Greps of `ledger/cards/`: third-layer superlinear statements (only depth reductions S1621, S4195, S3167, none a duplicate of S33281); increment, straddle, $W\otimes D$ or $D\otimes D$ product laws (none).

Method: every inequality re-derived by hand, small cases tabulated, each card's Statement compared with the route file. No Bash, no code, no numerics.

## 1 Verdicts

### 1.1 S33280: Correct (Description fixes on novelty; one quantifier nit)

Steps.
1. [[S0314]] (Lean-checked for all $n,k$): restriction $x_n=1$ maps $\delta_{n,k}$ to $\delta_{n-1,k-1}$, so $\chi(D^n_k)\ge\chi(D^{n-1}_{k-1})$. Iterating $k-2$ times passes through $(n-j,k-j)$, $j=0,\dots,k-3$; each step needs $k-j\le n-j-1$, i.e. $k<n$. At $k=n$ both sides are $1$ ($|1^n\rangle$, $|11\rangle$). At $k=2$ nothing is iterated. So clause 1 holds for all $2\le k\le n$.
2. With $m=n-k+2\ge7$, [[S32860]] (referee 07: Correct) gives $\lfloor m/2\rfloor+1=\lfloor\frac{n-k}2\rfloor+2$.
3. Comparison with [[S0311]]: with $j=n-k$, $\lceil\frac{j+1}2\rceil=\lfloor\frac j2\rfloor+1$ (check $j=2t$: $t+1$; $j=2t+1$: $t+1$). So the gain over S0311 is exactly one.
4. $k=3$: $n=2t$ gives $\lfloor\frac{2t-3}2\rfloor+2=t$; $n=2t+1$ gives $t+1$. Both $=\lceil n/2\rceil$.

Small cases by hand ($k=3$; "ledger" = derivable from cards that existed before round 52):

| $n$ | claim | via | ledger before r52 | known upper |
|---|---|---|---|---|
| 7 | (excluded) | n/a | $\chi(D^7_3)=3$ ([[S0371]]) | 3 |
| 8 | 4 | $\chi(D^7_2)\ge\gamma(3,4)=4$ | yes: [[S0372]], [[S0320]], [[S0314]] | 6 |
| 9 | 5 | $\gamma(3,5)=5$ | yes: [[S0323]] | none checked |
| 10 | 5 | $\gamma(3,6)=5$ | yes: [[S0323]] | none checked |
| 11 | 6 | $\gamma(3,7)\ge6$ ([[S0366]] step) | no | none checked |

Range sharp: at $n=k+4$ the formula gives $4$, while $\chi(D^6_2)=3$, $\chi(D^7_3)=3$, $\chi(D^8_4)=3$ ([[S0371]]). No conflict with any upper bound I know. (With S0328, [[S0371]] gives $\chi(D^8_3)\ge5$, above the claim; the card rightly does not use it.)

Novelty. Clause 1 is not new: it is [[S0314]] iterated, which is exactly the proof of [[S0311]] (restrict $k-1$ coordinates to $1$), and the Lean instance `stabRankP_dickeVec_le_of_restrict` in the S0314 History states $\chi(D^{n}_{k-w})\le\chi(D^{n+m}_k)$ for a weight-$w$ pattern. Clause 2 is a corollary of [[S32860]]. As numbers, the values with $n-k\in\{5,6,7\}$ were already derivable from [[S0372]], [[S0323]], [[S0320]], [[S0314]]; the first new value at layer $k$ is at $n=k+8$, e.g. $\chi(D^{11}_3)\ge6$. Also, by $X^{\otimes n}$, $\chi(D^n_k)=\chi(D^n_{n-k})$, so for $k>n/2$ the symmetric form of [[S0311]] is larger; "one above S0311 at every layer" is relative to S0311 as stated, i.e. meaningful for $k\le n/2$.

Fixes (F1.1, Description only): (a) say clause 1 is [[S0314]] iterated (as in [[S0311]]); (b) say the first value not already in the ledger is $n=k+8$ ($\chi(D^{11}_3)\ge6$), the cases $n-k\le7$ following from [[S0372]], [[S0323]]; (c) add "for $k\le n/2$" after "one above [[S0311]]". Nit (pre-build only): write "for every $k\ge2$ and $n\ge k+5$" in the second sentence of the Statement; at $k=1$ the formula is false ($\chi(W_6)=3<4$). Read as written ("Hence"), $k\ge2$ is inherited, so this is not an error.

### 1.2 S33283 and S33282: Correct

**S33283** ($S0338\Rightarrow S1125$). [[S0309]] (refereed) gives $\chi(D^n_2)\ge c^*_2\binom n2$ for every $n\ge2$, with no "large $n$" proviso. Put $c=c^*_2$. Then $c\binom n2\ge n^{3/2}$ iff $c(n-1)\ge2\sqrt n$. If $\sqrt n\ge4/c$ then $cn\ge4\sqrt n$, so $c(n-1)\ge4\sqrt n-c\ge2\sqrt n$ because $c\le1$ ($\chi(D^2_2)=1=\binom22$; in fact $c^*_2\le\frac3{16}$). So [[S1125]] holds with $\epsilon=\frac12$ and threshold $(4/c^*_2)^2$. Quantifiers: S0338 is "$\exists c>0$" (as $c^*_2>0$ or as $\Omega(n^2)$; both readings give a $c$ valid for all large $n$), S1125 is "$\exists\epsilon>0$, for all large $n$". Both match. Not a duplicate: the S1125 History records that this card was missing.

**S33282** ($S1125\Rightarrow S33281$). [[S0314]] at $(n,3)$ needs $3\le n-1$, i.e. $n\ge4$, and gives $\chi(D^n_3)\ge\chi(D^{n-1}_2)$. With S1125 valid for $m\ge m_0$, $\chi(D^n_3)\ge(n-1)^{1+\epsilon}$ for $n\ge m_0+1$, and $(n-1)^{1+\epsilon}/n^{1+\epsilon/2}=n^{\epsilon/2}(1-\frac1n)^{1+\epsilon}\to\infty$. So [[S33281]] holds with exponent $\epsilon/2$ (any $\epsilon''<\epsilon$). Correct.

**S33281** (target): well posed; strictly between [[S33280]] and [[S0351]]. No duplicate: grep of `ledger/cards/` for third-layer superlinear statements found none (the INDEX search of the route file agrees).

### 1.3 S33284 and S33285: Correct with one `uses` fix

**S33284.** Definitions: $c^{(k)}=\inf\chi(W_{a_1}\otimes\dots\otimes W_{a_k})/\prod a_i$; by [[S0301]], $c^{**}=\inf_{a,b}\gamma(a,b)/(ab)=c^{(2)}$ and $c^*=c^*_2/2$.
- Upper: the product, on $\sum a_i$ qubits, is $\sum|e_{i_1}+\dots+e_{i_k}\rangle$ over one index per block, i.e. the edge indicator of the complete $k$-partite $k$-graph, $\prod a_i$ edges. [[S0309]] gives $c^*_k=\inf_H\chi(H)/|E(H)|\le\chi(K_{a_1,\dots,a_k})/\prod a_i$. Take the infimum.
- Lower: $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})\ge c^{(k)}m^k$, and $\binom{km}k\le(km)^k/k!$, so $\chi(D^{km}_k)/\binom{km}k\ge\frac{k!}{k^k}c^{(k)}$ for every $m$. The ratio tends to $c^*_k$ ([[S0309]], the limit exists), so the bound passes to $c^*_k$.
- $k=1$: $c^{(1)}=c^*_1=\frac12$, both sides equal. $k=2$: $\frac12c^{**}\le c^*_2\le c^{**}$, which is exactly [[S0320]]'s $\frac14c^{**}\le c^*\le\frac12c^{**}$. Consistent.
- The "in particular": $c^*_3>0$ iff $c^{(3)}>0$ iff some $c>0$ works for all $a,b,c$. Correct.

Fix F3.1: the block projection is cited from [[S0348]], which is **deprecated** (`superseded_by: S3796`). Replace S0348 by [[S3796]] (refereed, same clause word for word) in `uses` and in the Description, and in the route file Section 1.2. Novelty: new as a card; [[S0348]]/[[S3796]] has one direction (the block projection), [[S0320]] the case $k=2$. The upper half is one line from [[S0309]].

**S33285.** (1) $\frac12(1-Z^A)$ keeps $|x_A|$ odd; on weight $3$ that is $|x_A|\in\{1,3\}$, giving $W_A\otimes\delta_{B,2}+\delta_{A,3}\otimes|0_B\rangle$. A Pauli projection maps each stabilizer term to a stabilizer state or $0$, so the image has rank $\le\chi(D^n_3)$; subadditivity gives $\chi(W_A\otimes\delta_{B,2})\le\chi(D^n_3)+\chi(\delta_{A,3}\otimes|0\rangle)$; $\chi(\delta_{A,3}\otimes|0\rangle)=\chi(D^a_3)$ (tensor with a basis state, or contract), $\le\chi(D^n_3)$ by [[S0314]] for $a\ge3$, and $\delta_{A,3}=0$ for $a\le2$. The range $a\le n-2$ keeps $\delta_{B,2}\ne0$. Correct, factor $2$.
(2) $\frac12(1+Z^A)$ keeps $|x_A|\in\{0,2,4\}$: $|0_A\rangle\otimes\delta_{B,4}+\delta_{A,2}\otimes\delta_{B,2}+\delta_{A,4}\otimes|0_B\rangle$. Both junk terms have rank $\le\chi(D^n_4)$ ([[S0314]]; zero when $a<4$, resp. $n-a<4$). Factor $3$. Correct.
Separation remark (no $Z$-cut removes the junk for $a,n-a\ge3$): re-proved. If every row $\ell$ of an affine condition is constant ($=b_\ell$) on $P_1=\{|x_A|=1,|x_B|=2\}$, then $\ell_j+\ell_{j'}$ is constant over pairs of $B$; with $|B|\ge3$ this forces $\ell$ constant on $B$, so $\ell_j+\ell_{j'}=0$ and $\ell_i=b_\ell$ for every $i\in A$; then on $P_3=\{|x_A|=3,x_B=0\}$, $\ell=3b_\ell=b_\ell$. So every diagonal Pauli projection that keeps $P_1$ keeps $P_3$. Correct (for $Z$-type maps only, as stated). No fix.

### 1.3 S33284, S33285

(to fill)

### 1.4 S33286, S33287 (inputs): Correct

**S33286.** $x_i=\beta$ maps $\delta_{n,k}$ to $\delta_{n-1,k-\beta}$ and kills $s$ iff $A_s\subseteq\{x_i=1-\beta\}$, i.e. $i\in T_{1-\beta}(s)$. The surviving images span the slice, so $|T|-t_1(i)\ge f_k(n-1)$ and $|T|-t_0(i)\ge f_{k-1}(n-1)$ (needs $1\le k\le n-1$; $f_0=1$). Adding, with $t_0+t_1=|T|-\beta_T(i)$, gives (a). $\sum_i(|T|-t_0(i))=\sum_s|N(s)|$ gives (b) at $j=1$; $x_J=1$ maps to $\delta_{n-j,k-j}$ and survives iff $A_s\cap\{x_J=1\}\ne\emptyset$, giving general $j$. (c) is the average of (a). Calibration (route 1.4): $t_0(i)\le|T|-f_2(n-1)$, $t_1(i)\le|T|-f_3(n-1)$; if $f_3(N)\le\Lambda N$ the increments $K'_n$ sum to $\le\Lambda N$, so fewer than $N/2$ of them exceed $2\Lambda$; average reach $\ge nf_2(n-1)/|T|\ge\frac{n-2}{2\Lambda}$. All correct. Nit: the card's (a), (b), (c) are the route's (b), (c), (d); the IL3, IL4, SL3 cards cite the card labels, which is consistent.

**S33287.** $\Pi_{ij}\delta_{n,k}=(|10\rangle+|01\rangle)_{ij}\otimes\delta_{n-2,k-1}$; rank exactly $f_{k-1}(n-2)$ (tensor with a stabilizer state; contract with $\langle10|$). $\Pi_{ij}s=0$ iff $x_i+x_j\equiv0$ on $A_s$. [[S32861]] (referee 07: Correct) with $\mu$ uniform on pairs gives $\sum_s\pi(s)\le|T|-f_{k-1}(n-2)$. The coordinate functions $x_i|_{A_s}$ take at most $L=2^{d_s+1}$ affine values; $\sum_\ell\binom{c_\ell}2\ge\frac12(n^2/L-n)$, so $\pi(s)\ge\frac{n-L}{L(n-1)}=\frac1L-\frac{L-1}{L(n-1)}\ge\frac1L-\frac1{n-1}$. Count: $d_s\le t$ and $n-1\ge2^{t+2}$ give $\pi(s)\ge2^{-t-2}$. Small-reach remark: pairs inside $T_0(s)$ are killed. All correct.

### 1.5 S33288 (Theorem H at every layer, and its cap): Correct; one Description sentence overstated

Proof re-derived. If $|T|>f_{k-1}(n-2)+\kappa$, done. Otherwise $x_1=1,x_2=0$ maps $\delta_{n,k}$ to $\delta_{n-2,k-1}$ (needs $k-1\le n-2$), the nonzero images (normalized, duplicates merged) form an admissible $S$, $|S|\le|T|$. One parent per element, so $L$ distinct parents. $A_u$ is $A_{s_u}\cap\{x_1=1,x_2=0\}$ with two constant coordinates deleted, so $d_{s_u}\le w+2$, $\pi(s_u)\ge2^{-w-3}-\frac1{n-1}$, and [[S33287]] gives the bound (other terms have $\pi\ge0$). The cap: an optimal $S_0$ is admissible, so $L\le|S_0|=f_{k-1}(n-2)$. Hence the gain is $\le2^{-w-3}f_{k-1}(n-2)\le\frac18f_{k-1}(n-2)$ for every $w\ge0$. Iterated from layer $2$ to $k$: at most $(\frac98)^{k-2}f_2(n-2k+4)$. So the theorem's output never has a larger exponent than $f_2$. Correct.

Overstatement (F5.1). The route file (1.6, third bullet, labelled PROVED) and the S33288 Description ("The same holds for any argument that extracts special terms from a hypothesis on the lower layer and charges them by a map family") generalise the cap to every family. The given reason, "$|T|\ge F+pL\le F+pf_{k-1}$", implies "no exponent change" only when the floor $F$ of the family is $O(f_{k-1})$: pair cuts ($F=f_{k-1}(n-2)$), $x_i=1$ ($F=f_{k-1}(n-1)$), the slice $x_1=1,x_2=0$. For the restriction family $x_i=0$ the floor is $F=f_k(n-1)$, and "$|T|\ge f_k(n-1)+p\beta f_{k-1}(n-1)$" is the increment law IL (S33292) with $\epsilon=p\beta$, which does change the exponent (Lemma 1.7.3). The route's own S33299 has this shape (with the special terms supplied by a layer-$k$ hypothesis). Fix: restrict the sentence to families with floor $\le Cf_{k-1}(n-O(1))$, and relabel the general form SKETCH. The "$W$-stability helps at layer 3 only through layer 2" bullet is an interpretation (the correct part: S32865/S32869 concern sets of size $\le\frac m2+\kappa$, and the double slices of a layer-3 decomposition have up to $|T|\ge f_2(n-1)$ elements); label it SKETCH.

### 1.6 Lemma 1.7 (growth laws; no card): Correct as a statement about the bounds obtained

1. Additive: induction gives $f_{k_0}(n)\ge f_2(n-k_0+2)+\sum_{j=0}^{k_0-3}h(n-j)$. Correct; at fixed $k_0$ the exponent is $\max(e(f_2),e(h))$.
2. Multiplicative ($\alpha\ge0$): $f_{k_0}(n)\ge c^{k_0-2}\prod_{j=0}^{k_0-3}(n-j)^\alpha f_2(n-k_0+2)$. Correct.
3. Increment: telescoping from $N$, the law at $m+1$ gives $\epsilon(m+1)^{\theta-1}f_{k-1}(m)$; $(m+1)^{\theta-1}\ge(2m)^{\theta-1}\ge\frac12m^{\theta-1}$ for $\theta\le1$, $m\ge1$; the sum is $\ge\int_{N-1}^{n-1}x^{b+\theta-1}dx$ when $b+\theta\ge1$ (otherwise compare with $\int_N^n$; same asymptotics). Exponent $b+\theta$ per layer. Correct.
4. Power: correct.
The "iff $e_2+(k_0-2)\alpha>2$" is about the bound the law produces from $f_2\ge cm^{e_2}$, not about the truth of S0622; the Hand-back sentence should say "the bounds they give are superquadratic iff". With $e_2=1$, $\alpha>\frac1{k_0-2}$; any $\alpha>0$ with $e_2=2$. Correct. "Additive" means the cross-layer offset form $f_k(n)\ge f_{k-1}(n-1)+h$ only; the same-layer additive form $f_k(n)\ge f_k(n-1)+h$ is the increment type 3. Consistent with the file.

### 1.7 Reductions to S0622 (and to S33281, S0351): all Correct

Each re-derived. $f_k(n)=\chi(D^n_k)$.

| card | implication | check | verdict |
|---|---|---|---|
| S33294 | IL3 $\Rightarrow$ S33281 | telescope IL3 at $j=n_0,\dots,n$: $f_3(n)\ge\epsilon\sum_{m=n_0-1}^{n-1}f_2(m)$; [[S0311]] $f_2(m)\ge\frac{m-1}2$; $\sum_{m=n_0-1}^{n-1}(m-1)=\binom{n-1}2-\binom{n_0-2}2$ | Correct |
| S33295 | IL3 + [[S1125]] $\Rightarrow$ [[S0622]], $k=3$ | $N=\max(n_0,m_0+1)$; $\sum_{m=N}^{n-1}m^{1+\epsilon'}\ge\int_{N-1}^{n-1}$; $\frac\epsilon{2+\epsilon'}(n-1)^{2+\epsilon'}\ge n^{2+\epsilon'/2}$ eventually | Correct |
| S33296 | IL3 + [[S0338]] $\Rightarrow$ [[S0351]], $c^*_3\ge\epsilon c^*_2$ | [[S0309]] for all $m\ge2$; hockey stick $\sum_{m<n}\binom m2=\binom n3$; limit exists | Correct |
| S33297 | IL3 + IL4 $\Rightarrow$ [[S0622]], $k=4$ | S33294 gives $f_3(m)\ge c_3m^2$ for $m\ge m_1$; telescope IL4: $\epsilon_4c_3\sum_{m=N}^{n-1}m^2=\Omega(n^3)$ (the two $\epsilon$'s are independent constants) | Correct |
| S33299 | SL3 $\Rightarrow$ IL3 | [[S33286]](a) at the given $T,i$ | Correct |
| S33301 | RL3 $\Rightarrow$ S33281 | [[S33286]](b): $nf_2(n-1)\le Cn^{1-\theta}|T|$ | Correct |
| S33302 | RL3 + [[S0338]] $\Rightarrow$ [[S0622]], $k=3$ | as S33301 with $f_2(n-1)\ge c^*_2\binom{n-1}2$; exponent $2+\theta$ | Correct |
| S33304 | MW($\theta$) $\Rightarrow$ S33281 | [[S33285]](1) at $a=\lfloor\frac n2\rfloor\le b=\lceil\frac n2\rceil$ ($a\le n-2$, $b\ge2$ for $n\ge3$) | Correct |
| S33305 | MW($\theta$) + [[S0338]] $\Rightarrow$ [[S0622]], $k=3$ | same, $f_2(b)\ge c^*_2\binom b2$ | Correct |
| S33307 | MW(1) + [[S1125]] $\Rightarrow$ [[S0622]], $k=3$ | same at $\theta=1$, S1125 at $\lceil\frac n2\rceil\ge m_0$; order $n^{2+\epsilon}$ | Correct |
| S33309 | DD + [[S1125]] $\Rightarrow$ [[S0622]], $k=4$ | [[S33285]](2) at $a=\lfloor\frac n2\rfloor$ ($2\le a\le n-2$ for $n\ge4$); $f_2(a)f_2(b)\ge\lfloor\frac n2\rfloor^{2+2\epsilon}$ | Correct |
| S33291 | S33289 $\Rightarrow$ S33290 | [[S33288]] at $k=3$, $\kappa=\epsilon(n-2)$, $L=\beta(n-2)$; $2^{-w-3}-\frac1{n-1}\ge2^{-w-4}$ for $n-1\ge2^{w+4}$ | Correct |

The headline (route 1.11): [[S1125]] plus any one of IL3, MW(1), DD gives [[S0622]], hence the goal by [[S0623]]. Correct. Also correct: the two uncarded remarks in S33306 ([[S0351]] $\Rightarrow$ MW(1) via $\frac12(1-Z^{B_1})\delta_{B,2}=W_{B_1}\otimes W_{B_2}$, $\lfloor\frac b2\rfloor\lceil\frac b2\rceil\ge\frac{b^2-1}4\ge\frac12\binom b2$, $\binom b2\ge f_2(b)$; and MW(1) + [[S0338]] $\Rightarrow$ [[S0351]]). Carded here as S33426, S33427. So $S0351\iff(S0338\wedge\mathrm{MW}(1))$, using [[S0353]] for $\Rightarrow S0338$.

Minor (no fix needed): S33297 with integrated laws (below) works the same.

### 1.8 Hypothesis cards: well posed; none circular; one is stronger than it says (S33289)

Calibration for all three cross-layer laws: each alone already gives a quadratic layer ($f_3=\Omega(n^2)$ from IL3 or MW(1) with [[S0311]]; $f_4=\Omega(n^2)$ from DD), hence $\chi(T^{\otimes m})=\Omega(m^2)$ by the transfer of [[S0623]]/[[S0302]], a $\log$ above the best published exact bound. None alone is known to imply [[S0622]] or [[S1125]] (I found no derivation of either from IL3, MW(1) or DD alone), so none is circular. IL3 + IL4 jointly do imply S0622 (S33297); IL4 is the same kind of statement as IL3 one layer up, so S33297 is a reduction to two conjectures of the same strength.

**IL3 (S33292): well posed, but needlessly pointwise (F8.1).** It fails at $n=6$, handled by $n_0$. It is not trivially false: no construction is known with $f_3(n)-f_3(n-1)=o(f_2(n-1))$ along a subsequence. But it asks for the Pascal increment at *every* large $n$, and nothing known gives that even under [[S0351]]: $f_3(n)\sim c^*_3\binom n3$ controls increments only over windows of length $\Theta(n)$. Layer 1 shows plateaus happen ($f_1(2t)=f_1(2t-1)$). The reductions S33294–S33297 use only the telescoped sum. The integrated law
$$\mathrm{IIL3}:\quad\exists\,\epsilon>0,\ C:\ \ f_3(n)\ge\epsilon\textstyle\sum_{m=2}^{n-1}f_2(m)-C\quad(n\ge3)$$
is implied by IL3 (telescoping; $C=\epsilon\sum_{m=2}^{n_0-2}f_2(m)$) and by [[S0351]] ($f_3(n)\ge c^*_3\binom n3=c^*_3\sum_{m<n}\binom m2\ge c^*_3\sum_{m<n}f_2(m)$), and it gives all the same conclusions: with [[S0311]] $f_3(n)\ge\frac\epsilon2\binom{n-1}2-C$; with [[S1125]] [[S0622]]; with [[S0338]] $c^*_3\ge\epsilon c^*_2$. So, given S0338, IIL3 $\iff$ S0351, exactly like MW(1), and IIL3 is necessary for the layer-constant route while IL3 is not known to be. Carded: S33421 (IIL3), S33422 (IIL3 + S1125 $\Rightarrow$ S0622), S33423 (IL3 $\Rightarrow$ IIL3), S33424 (S0351 $\Rightarrow$ IIL3), S33425 (IIL3 + S0338 $\Rightarrow$ S0351). The same applies to IL4. The Description sentence "If $c^*_3,c^*_2>0$, IL3 holds on average over $n$" should say "over windows of length $\Theta(n)$".

**IL4 (S33293), SL3 (S33298):** well posed. SL3 is pointwise and about optimal decompositions; S33299 is its only use. No trivial obstruction.

**RL3 (S33300): well posed; state $\theta\le1$ (F8.2).** For $\theta>1$ it is false for trivial reasons: average reach $<1$ for large $n$ forces most terms to have $N(s)=\emptyset$, i.e. $A_s=\{0^n\}$, and a set of distinct states has at most one such term. Since RL3 with $\theta$ implies RL3 with every smaller $\theta$, the existential Statement is still well posed; add "$\theta\in(0,1]$" in the Description.

**MW($\theta$), MW(1) (S33303, S33306): well posed.** Small cases re-checked: $a=1$ trivial ($c\le1$); $b=2$: $\chi(W_a\otimes|11\rangle)=\lceil a/2\rceil\ge\frac14a^\theta$; $b=3$: contraction $\langle110|$ gives $\ge\lceil a/2\rceil\ge\frac12a^\theta=\frac14a^\theta\chi(D^3_2)$ for $a\le3$. Upper bound $\lceil a/2\rceil f_2(b)$, so $c\le\frac12$ asymptotically; consistent. Not circular. Given [[S0338]] it is equivalent to [[S0351]] (S33426, S33427).

**DD (S33308): well posed; one small-case claim unsupported (F8.3).** $a=2$, $c=1$: correct. "$a=3$ needs $c\le\frac12$": not proved, and I see no reason for it. What holds: $a=3$ satisfies DD with $c=\frac12$ for every $b$ (contract the $D^3_2$ factor with $\langle110|$: $\chi(D^3_2\otimes D^b_2)\ge f_2(b)=\frac12f_2(3)f_2(b)$), and the cell $(3,3)$ forces $c\le\frac34$ ($D^3_2=X^{\otimes3}W_3$, so $\chi(D^3_2\otimes D^3_2)=\gamma(3,3)=3$, [[S0321]]). Replace the sentence by these two facts. Not circular; with [[S0338]] it gives $c^*_4>0$, hence [[S0351]] by [[S0313]](1).

**$D_2$-stability (S33289): well posed, but it implies R2 (F8.4, fix card S33420).** The hypothesis applies to optimal $S$ ($|S|=f_2(m)$). [[S32863]] on such $S$, with $\dim U_s\le d_s+1$ and $f_2(m)2^{2-m}\le\binom m22^{2-m}\le1$ for $m\ge6$, bounds the number of terms with $d_s\le w$ by $2^{w+1}(f_2(m)-\lceil\frac m2\rceil+2)$. So S33289 gives $f_2(m)\ge\lceil\frac m2\rceil-2+2^{-w-1}\beta m$ for $m\ge\max(m_0,6)$, i.e. [[S32867]] (R2, the round's own target) with slope $\ge\frac12+2^{-w-1}\beta$. The Description's "if layer 2 has slope $\frac12$ it needs $\beta=O(2^w\epsilon)$" is wrong: if $\liminf f_2(m)/m=\frac12$, S33289 is false for every $\beta>0$. Replace by "S33289 implies [[S32867]] ([[S33420]])". The same argument with [[S33287]] at layer $k-1$ shows that the hypothesis of S33288 always implies $f_{k-1}(n-2)\ge f_{k-2}(n-4)+2^{-w-2}L$ (for $n-3\ge2^{w+2}$), so the cap of S33288 sharpens to gain $\le\frac12\big(f_{k-1}(n-2)-f_{k-2}(n-4)\big)$ (PROVED here, not carded).

**S33290 (slope gap):** well posed; "implied by S0351 (trivially)" checks ($c^*_3\binom n3-\binom{n-2}2\gg n$).

## 2 Fix list (for the coordinator)

- F1.1 (S33280 Description): clause 1 is [[S0314]] iterated (the proof of [[S0311]]); the first value not already derivable from [[S0372]], [[S0323]] is $n=k+8$ ($\chi(D^{11}_3)\ge6$); "one above S0311" for $k\le n/2$. Pre-build nit: "for every $k\ge2$ and $n\ge k+5$".
- F3.1 (S33284, route 1.2): replace deprecated [[S0348]] by [[S3796]] in `uses` and text.
- F5.1 (S33288 Description, route 1.6 third bullet): restrict "any argument ... by a map family" to families with floor $O(f_{k-1})$; with the restriction $x_i=0$ (floor $f_k(n-1)$) the same shape is the increment law, which iterates. Relabel the general form and the "$W$-stability only through layer 2" bullet SKETCH.
- F6.1 (route Hand-back, Lemma 1.7): "the bounds they give are superquadratic iff".
- F8.1 (S33292 Description): "on average over windows of length $\Theta(n)$"; point to IIL3 (S33421), the integrated form that is necessary for the layer-constant route.
- F8.2 (S33300 Description): $\theta\in(0,1]$; $\theta>1$ is trivially false.
- F8.3 (S33308 Description): replace "$a=3$ needs $c\le\frac12$" by "$a=3$ holds with $c=\frac12$; $(3,3)$ forces $c\le\frac34$".
- F8.4 (S33289 Description, route 1.6, 1.11 table): S33289 implies R2 ([[S33420]]); delete "needs $\beta=O(2^w\epsilon)$".
- S33306 Description: the two uncarded facts are now S33426, S33427.

Unchecked: route Section 2 item 5 (NORM-BASED value of $F(D^n_3)$ from [[S0063]], a negative remark; not re-derived); the SKETCH items of Section 2 (3, and 4 for fixed $c\ge3$) were read for false steps only and none was found; route 1.10 last bullet (SKETCH).

## Hand-back

No Wrong verdicts. Fix cards S33420–S33427 in `cards-25/`.
- S33280: **Correct**. Small cases checked, range $n\ge k+5$ sharp. Clause 1 is [[S0314]] iterated, as in the proof of [[S0311]]. The first value not already derivable from [[S0372]]/[[S0323]] is $\chi(D^{k+8}_k)$, e.g. $\chi(D^{11}_3)\ge6$ (F1.1).
- S33283, S33282: **Correct**, quantifiers matched ($\epsilon=\frac12$ beyond $(4/c^*_2)^2$; exponent $\epsilon/2$). S33281 is a well-posed target with no duplicate.
- S33284: **Correct with fix**. It cites the deprecated [[S0348]]; cite [[S3796]] instead (F3.1). At $k=2$ it is exactly [[S0320]].
- S33285: **Correct** (factors 2 and 3; the $Z$-cut inseparability was re-proved).
- S33286, S33287: **Correct**.
- S33288: **Correct**, and the cap is right for this theorem. The general barrier sentence is overstated: with the restriction family $x_i=0$ (floor $f_k(n-1)$) the same shape is an increment law, which does iterate. Restrict it to families with floor $O(f_{k-1})$ (F5.1). Sharper cap, proved: gain $\le\frac12(f_{k-1}(n-2)-f_{k-2}(n-4))$.
- Lemma 1.7: **Correct**, read as a statement about the bounds each law produces (F6.1).
- Reductions S33291, S33294–S33297, S33299, S33301, S33302, S33304, S33305, S33307, S33309: all **Correct**. Headline correct: S1125 plus one of IL3, MW(1), DD gives S0622.
- Hypotheses: none circular or trivially false, but each of IL3, MW(1), DD alone already gives $\chi(T^{\otimes m})=\Omega(m^2)$. IL3 is needlessly pointwise; IIL3 (S33421) is implied by IL3 and by S0351 and suffices (F8.1). RL3 should state $\theta\le1$, since $\theta>1$ is trivially false (F8.2). DD's claim "$a=3$ needs $c\le\frac12$" is unsupported: $a=3$ holds with $c=\frac12$, and $(3,3)$ gives $c\le\frac34$ (F8.3). **S33289 implies R2 (S32867)**, and its Description's calibration is wrong (F8.4).
- Cards: S33420 (S33289 $\Rightarrow$ S32867); S33421 (IIL3, conj.); S33422 (IIL3 + S1125 $\Rightarrow$ S0622); S33423 (IL3 $\Rightarrow$ IIL3); S33424 (S0351 $\Rightarrow$ IIL3); S33425 (IIL3 + S0338 $\Rightarrow$ S0351); S33426 (S0351 $\Rightarrow$ MW(1)); S33427 (MW(1) + S0338 $\Rightarrow$ S0351).
- Unchecked: the NORM-BASED remark and the SKETCH items of route Section 2.
