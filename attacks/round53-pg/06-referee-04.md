# Referee of line 04 (round 53): the layer ladder

Status: DONE. No counterexample; all proved bounds and constants of line 04 check. Verdicts:
- Correct: S35340, S35342, S35343, S35344 (as Corollary 1.5), S35345, S35349-S35351, S35353, S35355, S35356 and the four question cards.
- Correct with fixes: S35341 (not open at $k=4$), S35346 (duplicates S33171; title overclaims), S35358.
- Gap in a Statement clause, corrected card S35410: S35357 (cover-number sharpness).
- File-level errors F1-F9, the main one being S0338 conflated with $\beta_2=1$.

Referee of `04-layer-ladder.md` and `cards-04/` (S35340-S35358). Referee did not write the work.

## 0 Inputs read

- `00-brief.md`, `README.md` of round 53; `04-layer-ladder.md` in full (all of Sections 1.1-1.6, 2, hand-back).
- Cards in `cards-04/`: S35340, S35341, S35342, S35343, S35345-S35358 read in full. S35344: file not located (no directory listing without Bash; twelve name guesses failed); its content is refereed through Corollary 1.5 of the attack file and the hand-back, and the verdict applies to a card stating exactly that corollary. The coordinator should check that the card's Statement matches Corollary 1.5.
- For duplicate checks: `cards-01/` S35222, S35223 (line 01); INDEX rows S33092, S33280-S33297, S35120.
- Round 52 line 68, lines 1-90 ((N1), (N2), Lemma 1.3, Theorem 1.4 and its variants; definitions of decomposition, $M$-decomposition, cancelling group).
- Ledger: S0030, S0031, S34730, S35211, INDEX rows S0001-S0049 and S34583-S35212, S33171 (weighted W with an origin term), S35180 (affinely independent points); further cards as cited below.

Referee did not write any of the work. Every PROVED item below was checked line by line unless stated otherwise.

## 1 Verdicts per card

### S35340 (definition: $S_k,T_k,N_k,N^+_k$, $\beta_k$, PG$_k$) - Correct

Well posed. $E^{(k)}=E^{(k)}_+$ for $k\le3$ checked (no weight $\equiv k\ (4)$ in $[0,k)$). $N_3=N^+_3$ is the $N$ of [[S34739]]/[[S35211]] (both use $E_n=\{|x|\equiv3\ (4),|x|\ge7\}=M\setminus\Lambda_3$). Finiteness of $S_k,T_k$ comes from S35342, as the Description says.

### S35341 (support form at every layer) - Correct with fixes

Checked line by line.
- Sieve. For $|x|\equiv k\ (2)$, $i^{|x|-k}=\pm1$ with $+1$ iff $|x|\equiv k\ (4)$, so $\mathbf 1_{M^{(k)}}=\frac12(1+i^{-k}i^{|x|})$ on $P^{(k)}$. Residues: $i^{0}=1$, $i^{-1}=-i$, $i^{-2}=-1$, $i^{-3}=i$, giving the four forms of the file; $k\equiv3$ agrees with (N2) of line 68 and $k\equiv2$ with the brief. Spot checks: $|x|=3,5$ at $k=3$ give $1,0$; $|x|=2,4$ at $k=2$ give $1,0$.
- Parity projector $\frac12(1+(-1)^kZ^{\otimes n})$ multiplies by $\mathbf 1_{P^{(k)}}$; for $k=3$ it is the odd projection (N1) of line 68. It is a Pauli projector, so termwise it gives stabilizer states or $0$; $S^{\otimes n}$ is Clifford. So $g=f\mathbf 1_{M^{(k)}}$ has at most $2K$ terms.
- (a) both directions correct (including the empty case: $S_k\ge1$). (b) $M^{(k)}\setminus E^{(k)}_+\subseteq\Lambda_{\le k}$ correct. (c) $\Lambda_{\le k}\cap M^{(k)}=\Lambda_k$ for $k\le3$ correct.
- Corollary 1.2 (exponents coincide; PG $\Leftrightarrow$ PG$_3$ with $C\mapsto2^\beta C$; the $\chi\ge c|\mathrm{supp}|^{1/\beta}$ form of S35211) correct.

Fixes.
1. The claim "for $k\ge4$ the comparison of $T_k$ with $S_k$ is open" (Description; Remark after Corollary 1.2; hand-back item 1) is **false at $k=4$**. There $\Lambda_{k-4}=\Lambda_0$ is one point: for $h$ on $\Lambda_{\le4}$ with $\chi(h)\le K$, $g=h\mathbf 1_{M^{(4)}}$ is supported on $\Lambda_0\cup\Lambda_4$, and $g-g(0)|0^n\rangle$ is supported on $\Lambda_4$, has $\chi\le2K+1$ and equals $h$ on $\Lambda_4$. So $T_4(K)\le S_4(2K+1)$ and $N^+_4(K)\le S_4(4K+1)$; the one-sided set of the brief is harmless at $k=4$. The comparison is open only for $k\ge5$, where $\Lambda_{k-4}$ has $\binom n{k-4}$ points. The Statement does not claim openness, so no new card is needed; fix the Description and the file.
2. `uses` lists [[S34132]], which the proof does not use (only the remark on $k\ge4$ cites it). Move it to `related`.

### S35342 (projection-separation rung $T_k(K)\le(k+1)K(K+1)\cdots(K+k-1)$) - Correct

Checked line by line.
- Degree step: $\langle1|_jh$ lives on $\Lambda_{\le k-1}$ of the other $n-1$ coordinates, its weight-$(k-1)$ support is the set of top points through $j$ (lower points through $j$ fall below $k-1$), $\chi\le K$. So $\deg(j)\le T_{k-1}(K)$.
- Branch 2: (F2) and (F3) are correct ($X^uZ^v|x\rangle=(-1)^{v\cdot x}|x\oplus u\rangle$ gives $(P\psi)(y)=\omega(-1)^{v\cdot(y\oplus u)}\psi(y\oplus u)$). For $y_{J'}=0$ a shifted point $y\oplus u\in\mathrm{supp}\,h$ has ones on all of $J'$. If $|J'|=k+1$ there is none. If $J'=J$, then $|y\oplus u|=|y|+|J|$, so $|y|\le k-|J|\le k-1$. Hence $h'$ is supported in $\Lambda_{\le k}$ and its top part is $\frac12h$ on the top points avoiding $J'$. Also $\chi(h')\le K-1$ and $|J'|\le k+1$.
- Recursion $T_k(K)\le\max(K,T_k(K-1)+(k+1)T_{k-1}(K))$ with $T_0\le1$, $T_k(0)=0$. Pascal: $(k+1)!\big[\binom{K+k-1}k-\binom{K+k-2}k\big]=(k+1)!\binom{K+k-2}{k-1}=(k+1)B_{k-1}(K)$. $B_k(0)=0$ for $k\ge1$, $B_k(K)\ge(k+1)K\ge K$. Closed form $(k+1)!\binom{K+k-1}k=(k+1)K(K+1)\cdots(K+k-1)$ correct. Small cases $T_1(1)\le2$ (attained by $|e_1\rangle+|e_2\rangle$), $T_2(K)\le3K(K+1)$, $T_3(K)\le4K(K+1)(K+2)$ correct.
- The lower bound $\chi(h)\ge(\mu/(k+1))^{1/k}-k+1$ follows from $\mu\le(k+1)(K+k-1)^k$.
- For Dicke states it gives $\chi(D^n_2)\gtrsim n/\sqrt6$ and $\chi(D^n_3)\gtrsim n/24^{1/3}$, both below [[S33280]] ($\lfloor(n-k)/2\rfloor+2$, $\lceil n/2\rceil$), as the Description says. Not a duplicate: line 01's S35222 has the weaker $S_2\le8K^2$, $S_3\le\frac{256}3K^3$ (but also $\beta_3\le\frac32\beta_2$, which this card lacks).

### S35343 ($N(K)\le16K(K+1)(2K+1)\le96K^3$) - Correct

$N(K)=N_3(K)\le S_3(2K)\le T_3(2K)\le B_3(2K)=4\cdot2K(2K+1)(2K+2)=16K(K+1)(2K+1)$. With $K+1\le2K$ and $2K+1\le3K$ this is at most $96K^3$. $N(1)\le96$ and $N(2)\le16\cdot2\cdot3\cdot5=480$ are correct, and so are the comparisons with [[S34730]] ($26$ and $2502$). It is consistent with $N(K)\ge20K$, with the six-set block $S_3(2)\ge20$, and with the linear $\chi(D^n_3)\ge(\binom n3/96)^{1/3}$, which is below [[S33280]]. This is a genuine polynomial group lemma at $\beta=3$, so it does not answer [[S34739]]. Duplicate within round 53: S35223 (line 01) proves $N(K)\le\frac{2048}3K^3$ and $N_2(K)\le32K^2$. S35343 has the better constant (and $N_2(K)\le S_2(2K)\le6K(2K+1)$ here). Keep one card.

### S35344 (cancelling groups of at most $K$ terms: $|T|\ge\binom n3/(96K^2)$) - Correct (card file not seen)

Checked as Corollary 1.5. "$M$-decomposition" and "cancelling group" are as in line 68, Section 1.0 and Theorem 1.4, so $\sum_if_{G_i}=\delta_{n,3}$ on $M$ and each triple has some $f_{G_i}(y)\ne0$. Then $\binom n3\le\sum_iN(|G_i|)\le96\sum_i|G_i|^3\le96K^2|T|$. With $K=n^{1/2-\epsilon}$, $|T|\ge\binom n3/(96n^{1-2\epsilon})\ge n^{2+2\epsilon}(1-\frac3n)/576\ge n^{2+2\epsilon}/600$ for $n\ge75$. So "for large $n$" means $n\ge75$. The overlapping variant $|T|\ge\binom n3/(96RK^2)$ is correct with line 68's setup, $\sum_s c_ss=\sum_if_i$ and each term in at most $R$ of the $f_i$. The comparison with line 68's growing-$K$ variant ($K\lesssim(\frac13-\epsilon)\log n/\log\log n$) is accurate. Duplicate: S35224 (line 01).

### S35345 (the ladder) - Correct

(1) Tensoring with $|1\rangle$ preserves supports and top supports and does not raise $\chi$; for $T_k$, the lower points stay at weight $\le k$. (2) Weights add on disjoint qubits and $\chi$ is submultiplicative; $j\in\{0,k\}$ is covered by $S_0\equiv1$. (3) $\delta_{n,k}$ has $\binom nk$ points and $\chi(\delta_{n,k})=\chi(D^n_k)$. (4) From (1), $S_1(K)=2K$ and S35342. The reading "products never raise an exponent" is correct: a product certifies a weighted mean of the two exponents, and (1) already gives the maximum. The card's item numbers ((3) is the Dicke inequality) are the ones used by S35349-S35353. The attack file numbers that item 5, but the cards are consistent among themselves.

### S35346 (layer 1 exact) - Correct with fixes

Checked. In Branch 2 with $|u|=1$, the only shifted contribution with $y_j=0$ is at $y=0$; with $|u|\ge2$ there is none. So $h'=c_0'|0\rangle+\frac12\sum_{A\setminus J'}a_i|e_i\rangle$, which gives $r_m\ge\min(m,1+r_{m-2})$ and $r_m\ge\lceil m/2\rceil$. $T_1=S_1=2K$. $N_1(K)=4K$: the four-qubit odd-string state is $\frac12(1-Z^{\otimes4})|{+}\rangle^{\otimes4}$, a stabilizer state with weights $1,3$ only; the sum over $K$ blocks vanishes on $\Lambda_5\cup\Lambda_9\cup\cdots$ and is nonzero at all $4K$ unit points.

Fixes.
1. **Duplicate.** The first sentence of the Statement is exactly [[S33171]] (ledger, proved, Lean `Dicke.W.Lower.w_weighted_lower`). The weighted W bound does have its own card; it does not live only inside S0030's proof. Put S33171 in `uses` and state only the new consequences ($S_1=T_1=2K$, $N_1(K)=4K$, factor 2 sharp). It is also a duplicate of S35220 (line 01, per the round README).
2. **Title overclaims.** "chi(g) >= ceil(|supp g|/2) for every vector on weights <= 1" counts the origin, and the proof gives only $\lceil|A|/2\rceil$ with $A$ the set of unit points. For $c_0\ne0$ and $|A|$ even the title claims one more. That stronger form is true: the points $(0,1),(e_i,1)$ of $\mathbb F_2^{n+1}$ are linearly independent, so after tensoring with $|1\rangle$ a CNOT circuit maps $h$ to a weighted $W_{|A|+1}$ ([[S35180]]'s argument with weights), and [[S33171]] applies. But that argument is not in the file. Retitle to "ceil(m/2), m the number of weight-one points", or add the lift.

### Questions S35347 (PG$_2$), S35348 (linear layer-2 support), S35352 (PG$_k$ below $\frac k2$), S35354 (AH$_2$) - Correct (well posed), small fixes

- S35347: the equivalence with $N_2$ (constant $\times2^\beta$) is correct, and so is the remark that $\chi(D^n_2)\le Cn$ answers no. Duplicate of S35225 (line 01).
- S35348: "$c\le\frac14$ from $W_2\otimes W_2$-blocks" is correct but not the best known. [[S35120]] gives a weight-2 vector with $120$ points and rank $\le19$, so $c\le\frac{19}{120}$. Optional fix.
- S35352: correct. The sentence "at $k\ge5$ a yes with $2\le\beta<\frac k2$ is consistent with $\chi(D^n_2)=O(n)$" is a remark, not a proved non-implication; see fix F4.
- S35354: correct. The trivial $\gamma=1$ case ($|C_g|\le6\chi(g)$, i.e. $(k+1)(k+2)$ at $k=1$) checks, and so does the conditional $\gamma=\frac12$ for $\delta_{n,2}$ when $c^*_2>0$ ($|T|\ge cn^2$ gives $n\le(|T|/c)^{1/2}$).

### S35349 (S35211 $\Rightarrow$ PG$_2$ with the same $\beta$, $\chi(D^n_2)\ge n^{4/3+\epsilon}$, S1125) - Correct

$S_2(K)\le S_3(K)\le N_3(K)=N(K)\le C_0K^\beta$ (S35345(1), S35341(a)); $\beta<\frac32<2$ gives S35347. $\binom n2\ge n^2/3$ for $n\ge3$, and $\frac2\beta>\frac43$. [[S1125]] asks for $\chi(D^n_2)\ge n^{1+\epsilon}$, which holds for every $\epsilon<\frac2\beta-1$. Contrapositive checked: $\chi(D^n_2)\le Cn$ for infinitely many $n$ gives $S_2(\lfloor Cn\rfloor)\ge n^2/3$, so $\beta_2\ge2$ and PG$_3(\beta)$ fails for all $\beta<2$. "$\chi(D^n_2)\le Cn^a$ refutes PG$_k(\beta)$ for $\beta<\frac2a$" needs "for infinitely many $n$", which is implicit. The derivation is the same as S35226 (line 01).

### S35350, S35351 (PG$_2\Rightarrow$ S1125; linear $S_2\Rightarrow$ S0338) - Correct

Apply the hypothesis to $\delta_{n,2}$. S0338's Statement is $\chi(D^n_2)=\Omega(n^2)$, which is what S35351 gives ($c\binom n2$). For S35350, $(n^2/3C)^{1/\beta}\ge n^{1+\epsilon}$ for $\epsilon<\frac2\beta-1$ and large $n$. Both are one-line corollaries, and the `assumes`/`concludes` fields are right.

### S35353 (PG$_k$ below $\frac k2\Rightarrow$ S0622 and the goal) - Correct

$\binom nk\ge(n/k)^k$, and $\frac k\beta>2$. [[S0622]] requires $k\ge3$, which the hypothesis has. [[S0623]]'s Statement gives exactly "$\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$". At $k=3$ the card is S35212 in support form: S35212 needs $N\le C_0K^\beta$, and S35341 gives $N(K)\le S_3(2K)\le2^\beta CK^\beta$.

### "Goal-level PG$_k$ passes through S1125 exactly when $k\le4$" - Correct as a statement about the ladder bound, overstated otherwise

PG$_k(\beta)$ with $\beta<\frac k2$ gives PG$_2(\beta)$ (monotonicity), hence $\chi(D^n_2)\ge cn^{2/\beta}$, and $\frac2\beta>\frac4k\ge1$ iff $k\le4$. So for $k\le4$ the implication into [[S1125]] is proved. For $k\ge5$ the file proves only that *this route* gives nothing superlinear. It does not prove that PG$_k$ below $\frac k2$ fails to imply S1125, and "is consistent with $\chi(D^n_2)=O(n)$" is unproved (it means: no inequality of the file contradicts it). Reword (fix F4).

### S35355 (activity transfer) - Correct

$\langle1|_jg=\sum_{s:\langle1|_js\ne0}c_s\langle1|_js$ is supported in $\Lambda_{\le k}$ (on $n-1$ coordinates) with $\chi\le K_j$, and its top support is the set of top points through $j$; a cover meets every top point, so $|H|\le\sum_{j\in C}T_k(K_j)$, with $T_k(0)=0$. $K_j^b\le L^{b-1}K_j$ for $b\ge1$, and $\sum_{j\in C}K_j=\sum_s|\mathrm{act}(s)\cap C|$ by double counting.

### S35356 (AH$_2\Rightarrow$ PG$_2(1+\gamma)$) - Correct

S35355 at $k=1$, $b=1$, $c_1=2$: $|\mathrm{supp}\,g|\le2\sum_s|\mathrm{act}(s)\cap C_g|\le2C|T|^{1+\gamma}\le2C^{2+\gamma}\chi(g)^{1+\gamma}$. The constant checks. The layer-3 bookkeeping ($\beta_3\le1+\gamma_2+\gamma_3$) needs $T_2$, not $S_2$, in S35355; that is supplied by $T_2(K)\le S_2(2K)$ (S35341(c)), and the file uses it implicitly. State it.

### S35357 (matching number $\le(k+2)\chi$, cover form) - Correct bounds; the sharpness clause of the Statement is wrong for the cover number when $k\ge2$; corrected card S35410

The bounds are correct. The recursion of S35342 at layer $k+1$ with potential the surviving edges of a fixed matching $\mathcal M$ gives $m(K)\le\max(K,(k+2)+m(K-1))$, $m(0)=0$. Branch 1 holds because $K\ge|\mathrm{supp}\,g|\ge|\mathcal M|$; Branch 2 because $|J'|\le k+2$ and each coordinate lies in at most one edge of $\mathcal M$, and the surviving edges are top points of $h'$. So $\nu\le(k+2)K$. Further, $\tau\le(k+1)\nu$, and $\deg(j)\le T_k(K)$ by the slice. The matching vector checks: per block, CNOTs from the first qubit send $1^{k+1}\mapsto10^k$ and fix $0^{k+1}$, so the vector is CNOT-equivalent to $W_m\otimes|0\rangle$, with $\chi=\lceil m/2\rceil$ and $\nu=\tau=m$.

Gap in the sharpness clause. The Statement says "the first two bounds are sharp up to the factor $k+2$", witnessed by the matching vector. That vector has $\nu=\tau=m\le2K$. For $\nu$ the gap is $(k+2)K/2K=\frac{k+2}2\le k+2$, which is fine. For $\tau$ the gap is $(k+1)(k+2)K/2K=\frac{(k+1)(k+2)}2$, which exceeds $k+2$ for every $k\ge2$; e.g. $k=2$: bound $12K$, witness $2K$, factor $6>4$. No other witness is given, so the clause is unproved for $k\ge2$. The Statement section is to be immutable, so S35410 (in `cards-06/`) restates the card with the clause "sharp up to the factor $\frac{k+2}2$ for $\nu$ and $\frac{(k+1)(k+2)}2$ for $\tau$". Also: the degree factor is attained exactly by $g\otimes|1\rangle$ for any extremal $g$ of $T_k(K)$ (one coordinate of degree $T_k(K)$), which is simpler than the "$W_{2K}\otimes g_k$-type stars" of the file.

### S35358 (deletion certificates capped; single slice capped) - Correct with fixes

(a) Under the card's definition (the potential depends only on the top support and vanishes when it is empty, and the bound must hold for every $u\ne0$), the adversary's choice $u=e_j$ forces $J'=\{j\}$. The next vector's top part is $\frac12\delta_{n-1,k}$; its lower part is a signed $\Lambda_{k-1}$-vector, which the potential ignores. So the certificate value $F$ obeys $F(\Lambda_k^{(n)})\le1+F(\Lambda_k^{(n-1)})$, and $n-k+1$ steps empty the top layer. The cap $n-k+1$ is correct, and it is a definitional barrier, as intended. (b) Trivial and correct.

Fixes.
1. Description, "random restrictions remove only terms all of whose points are heavy (pure junk)": inaccurate. Restricting to $\{x_{U^c}=0\}$ removes exactly the terms with no point supported in $U$, and those may contain light points, even top points, outside $U$. The conclusion (the restricted vector's top support lies in $U$, so the removed terms do not matter there) is right; fix the wording.
2. Scope: (b) concerns the single inequality $\chi(D^n_3)\ge\chi(D^{n-1}_2)$. It does not cover sums over slices: the increment law [[S33292]] (IL3) is slice-based, and with S0338 it gives $c^*_3>0$, i.e. cubic ([[S33296]]). The file's "Through Dicke slices alone: impossible" (Section 1.6) overstates (b); see F2.

### PROVED labels in `04-layer-ladder.md`

Every result labelled PROVED has its full proof in the file: Theorem 1.1, Corollary 1.2, Theorem 1.3, Corollaries 1.4 and 1.5, Propositions 1.6, 1.7, 1.9-1.12, R1-R4, Theorem 1.8. Nothing needs downgrading to SKETCH. Three phrases sit under PROVED headings but are not proved; they should become unlabelled remarks:
- Readings 1-2 ("needs", "need not, and is consistent with $\chi(D^n_2)=O(n)$");
- the status line's "exactly one power";
- the Bookkeeping's "needs".

All arithmetic and constants were rechecked; no counterexample to any proved statement was found.

## 2 Fixes

To the attack file (the card fixes are listed under each card above).

- **F1 (error).** Section 1.6, "What an induction ... needs": "From layer 2 (if [[S0338]], i.e. $\beta_2=1$, were known)". S0338 concerns $\delta_{n,2}$ only and does not give $\beta_2=1$. $\beta_2=1$ is [[S35348]], which implies S0338 with no converse known, as the line's own cards S35348 and S35351 say. Replace by "(if S35348, $\beta_2=1$, were known)". In the same paragraph's Bookkeeping, "[[S1125]] needs $\gamma_2<1$; [[S0338]] needs $\gamma_2=0$" should read "follows from".
- **F2 (overclaim).** "Through Dicke slices alone: impossible (Proposition 1.12(b))". 1.12(b) concerns the single slice $\chi(D^n_3)\ge\chi(D^{n-1}_2)$. Pascal-type slice laws are not excluded: IL3 ([[S33292]]) with S0338 gives a cubic third layer ([[S33296]]). Restrict the sentence to the single slice.
- **F3 (overclaim).** Status line: "every generic upward transfer loses exactly one power of $K$". Proved: at most one power (Proposition 1.10), and each of the two factors is attained alone. No vector is shown to attain the product, and $\beta_{k+1}=\beta_k+1$ is not known for any $k$. Write "at most one power".
- **F4 (wording).** Reading 1: "The goal through layer $k$ needs $\beta_k<\frac k2$" and "S1125 needs $\beta_2<2$" describe the support route; they are sufficient, not necessary (the Dicke statements could hold with $\beta_k$ large). Reading 2: "need not, and is consistent with $\chi(D^n_2)=O(n)$" is not a proved non-implication; label it a remark. "Exactly when $k\le4$" is correct for the bound $n^{4/k+\epsilon}$ the ladder delivers.
- **F5 (off by equality).** Reading 3: "this bites only at $k\le4$ ($a<\frac4k$)" should be $a\le\frac4k$ (at $a=\frac4k$, $\frac2a=\frac k2$ already refutes every $\beta<\frac k2$). The hand-back's "kills S35211 if $a\le\frac43$" is right.
- **F6 (false "open").** Remark after Corollary 1.2 and hand-back item 1: $T_k$ versus $S_k$ is not open at $k=4$: $T_4(K)\le S_4(2K+1)$ and $N^+_4(K)\le S_4(4K+1)$ (subtract the single $\Lambda_0$ point after the sieve). It is open from $k=5$.
- **F7.** Section 1.6, after Proposition 1.12: the random-restriction sentence, as in fix 1 of S35358.
- **F8 (inputs).** Section 0 says the weighted W bound is "already in the W paper and Lean". It also has the ledger card [[S33171]], which the line missed; cite it (S35346 fix 1).
- **F9 (duplicates for the coordinator).** S35343 = S35223 (line 04 has the better constant); S35344 = S35224; S35346 $\supseteq$ S35220 = S33171; S35347 = S35225; S35349/S35350 overlap S35226. Keep one card of each pair.

## Hand-back

Referee 06 of line 04 (`06-referee-04.md`); corrected card `cards-06/S35410` (S35411-S35439 unused). No counterexample to any proved statement. Every PROVED label has its full proof; none downgraded.
1. Correct: S35340, S35342, S35343, S35345, S35349, S35350, S35351, S35353, S35355, S35356, and S35344 (checked as Corollary 1.5; card file not located). The questions S35347, S35348, S35352, S35354 are well posed.
2. Support form S35341 correct at all four residues of $k\bmod4$; parity projections and the sieve check. Fix: it is not open at $k=4$, since $T_4(K)\le S_4(2K+1)$ and $N^+_4(K)\le S_4(4K+1)$ (subtract the one $\Lambda_0$ point). It is open from $k=5$. Move S34132 from uses to related.
3. Theorem 1.3 and $N(K)\le16K(K+1)(2K+1)\le96K^3$, $N(2)\le480$: the induction, Pascal step, base cases and constants all check. $|T|\ge\binom n3/(96K^2)$ checks, and its $n^{2+2\epsilon}/600$ form holds for $n\ge75$.
4. S35346 correct with fixes: its first sentence is the ledger card S33171 (proved, Lean). Cite it and keep only $S_1=T_1=2K$, $N_1=4K$. Its title (counting the origin) claims more than the proof gives; that form is true by an affine lift, but the lift is not in the file.
5. S35357: the bounds are correct, but "sharp up to the factor $k+2$" is unsupported for the cover number at $k\ge2$ (the witness leaves $\frac{(k+1)(k+2)}2$). S35410 restates it.
6. S35358 correct with fixes: the random-restriction sentence is inaccurate, and part (b) covers one slice only.
7. File errors: line 148 equates S0338 with $\beta_2=1$ (that is S35348). "Through Dicke slices alone: impossible" overstates 1.12(b): IL3 (S33292) plus S0338 gives a cubic bound (S33296). "Loses exactly one power" should read "at most". Readings 1-2 and the Bookkeeping write "needs" for sufficient conditions, and "consistent with $\chi(D^n_2)=O(n)$" is unproved. In Reading 3, $a<\frac4k$ should be $a\le\frac4k$.
8. "Goal-level PG$_k$ passes through S1125 exactly when $k\le4$": proved for $k\le4$. For $k\ge5$ only "this route gives nothing" is proved.
9. Duplicates with line 01: S35343/S35223 (keep S35343, better constant), S35344/S35224, S35346/S35220/S33171, S35347/S35225, S35349-50/S35226.
