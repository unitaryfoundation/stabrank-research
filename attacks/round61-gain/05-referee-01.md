# Round 61, referee 05: line 01 (formulation, small cases)

Status: DONE (2026-11-23). Every PROVED claim of line 01 re-derived by hand. **No card is Wrong and none has a Gap.** $\mathrm{fs}(W_3)=4$ is correct (case analysis redone line by line). Correct: S39900, S39904, S39906. Correct with fixes: S39905, S39907, S39908. Open cards: restatement checks of S39903, S39909 confirmed; **S39901 and S39902 misstate their relation to round 60's EMB** (S39526 at $J=1$), and GAIN$_\eta$ is possible only for $\eta<1$, not $\eta\le1$. One new PROVED card, S40100 (`cards-05/`).

## 0 Inputs read

- `00-brief.md`; line 01's report (all) and the ten cards S39900–S39909 in `cards-01/` (all).
- Round 60: `README.md`; cards S39600, S39601 (`cards-06/`), S39522, S39526 (`cards-04/`); `06-referee-01.md` §2.2 Hand-back lines; `11-referee-06-cards.md` §1.1–§1.3; `04-embedding-adversary.md` Hand-back.
- Ledger cards in full: S2303, S4481, S4483, S4484, S4485, S4523, S38645, S33064, `ledger/TEMPLATE.md`. INDEX rows: S0001–S0059, S2306–S2343, S4463–S4589, S32800–S33066, S38606–S38714.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`, `ledger/FRONTIER.md`. No Bash, Glob, Grep, web, code or numerics.

Notation as in line 01 (S39900): $Q(n)=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases, $G(m)=\mathrm{fs}(W_m)/Q(m-1)$, $B_n=\mathbf 1[|y|\le1]$, $\beta(n)=\mathrm{fs}(B_n)$, $\rho(n)=\beta(n)/Q(n-1)$. EMB$_1$ is S39526 at $J=1$: $\rho(m-1)=F_1(m)/Q(m-2)\le m^{o(1)}$.

## 1 Verdicts per card

### 1.1 S39907 (small cases): Correct with fixes (PROVED, re-derived)

**$\mathrm{fs}(W_3)\le4$.** $\frac14\sum_ki^{k(|x|-1)}=[|x|\equiv1\bmod4]$, and on 3 bits that is $W_3$; each $i^{k|x|}$ is a linear phase. Correct.

**$\mathrm{fs}(W_3)\ge4$**, rechecked step by step.
- *Lemma A.* Forward: $a(e_i+e_j)=l_i+l_j+2b_{ij}$ gives (C1); $a(111)=\sum l+2\sum b=\sum_{i<j}a(e_i+e_j)-\sum_il_i$ since each $l_i$ occurs in two pairs. Converse: (C1) makes $2b_{ij}:=a(e_i+e_j)-l_i-l_j$ even, and (C2) matches $111$. Correct.
- *Normalization.* $W_3/\varphi_1=\sum_i\varphi_1(e_i)^{-1}\delta_{e_i}$, so $\alpha\in\kappa^{-1}\mu_4^3$; $\varphi_j/\varphi_1$ is a phase, its value at 0 goes into $c_j$. Correct.
- *Two circles.* On $Z$ (5 points), $|c_2\psi_2(x)+c_1|=|c_3|$ and $|\psi_2(x)|=1$; the circles coincide only if $c_1=0$. $(\psi_2,\psi_3)(0)=(1,1)$. Correct.
- *Case A.* $a\equiv0$ on $Z$ forces one parity of $l_i$ (C1) and $\sum l_i\equiv0$ (C2), so $l\in\{000,220,202,022\}$, i.e. $\psi\in\{1,\varrho_1,\varrho_2,\varrho_3\}$. I checked $\varrho_k\equiv1$ on $Z$ and that it is a phase ($(-1)^{x_i+x_j+x_ix_k+x_jx_k}$). With $(\varrho_1,\varrho_2)$ and $c_1+c_2+c_3=0$: $\alpha=(-2c_3,-2c_2,2c_1)$, so $c_1/c_2,c_3/c_2\in\mu_4$ and $1+\zeta+\zeta'=0$, impossible. Correct.
- *Two terms or fewer.* $\psi_2\equiv1$ on $Z$, $c_1=-c_2$, and $\alpha_k=0$ at the unit where $\varrho_k=1$. Correct.
- *Case B, reduction.* $u=1\Rightarrow c_3=0$, $v=1\Rightarrow c_2=0$, $u=v\Rightarrow c_1=0$. The six ordered pairs in $\{i,-1,-i\}$ form two orbits under (swap 2,3) and (conjugation): $\{(i,-1),(-1,i),(-i,-1),(-1,-i)\}$ and $\{(i,-i),(-i,i)\}$. Correct.
- *$P$, $\epsilon$, $k$.* Pairs in $Z\setminus S$ are exactly those with $a_2=1$, i.e. (C1) $l_i+l_j$ odd, so $P=k(3-k)\in\{0,2\}$; (C2) gives $\sum l\equiv P-\epsilon$. Correct.
- *$(i,-1)$.* I re-solved $c_1:c_2:c_3=-\frac{1+i}2:1:\frac{i-1}2$ and recomputed $\kappa(1),\kappa(-1),\kappa(i),\kappa(-i)=-1,-i,-1-i,0$ and all 16 values $\rho_2+\kappa(\rho_3)$. The modulus classes are exactly as listed (1: six pairs; $\sqrt5$: two; $\sqrt2$: four; 2: two; 0: two). Classes 1 and $\sqrt5$ have $\rho_3=\pm i$, so all $l'_i$ odd, against $\sum l'$ even from (C2) for $a_3\in\{0,2\}$ on $Z$. Class $\sqrt2$: $\#\{\rho_3=-1\}=3-k$ and $k\equiv\epsilon\equiv3-k$, impossible. Class 2: $\sum l=6+k$ against $k(3-k)-\epsilon$ with $\epsilon\equiv k$; the four residues $2/0$, $3/1$, $0/2$, $1/3$ all differ. Correct.
- *$(i,-i)$.* $c_1:c_2:c_3=-(1+i):1:i$ re-solved. I recomputed all 16 values $i^l+i^{l'+1}-1-i$: $\sqrt2$ $\{01,03,10,12,23,30\}$, 2 $\{02,11,20,33\}$, $\sqrt{10}$ $\{21,32\}$ (ratio $(6-8i)/10\notin\mu_4$), $2\sqrt2$ $\{22,31\}$, 0 $\{00,13\}$. The sum rule $\sum(l_i+l'_i)\equiv0$ (4) kills the first three classes. The $2\sqrt2$ class gives $6+k\equiv k(3-k)-\epsilon$, which fails for all eight $(k,\epsilon)$. Correct.

So no three phases span $W_3$: **$\mathrm{fs}(W_3)=4$, $G(3)=2$. PROVED, Correct.**

<!-- V11a-END -->

**Values of $Q$ used.** $Q(0..4)=1,2,2,4,4$ (S4485 Fano proof, S4522; both refereed). $Q(5)\ge5$ (S4523, refereed, $\mathbb Z_4$ phases). $Q(5)\le Q(6)\le7$ (S4532 plus monotonicity, S4483). For context, the *real* ranks are exactly 7 at 5 and 6 bits (S4575), so the $\mathbb Z_4$ values are only known to lie in $[5,7]$. All as line 01 states.

**$\beta(n)=Q(n-1)$ for $n\le5$.** Lower bound: the linear hyperplane $\{\sum y_i=0\}$ contains 0 and no unit, so $B_n$ restricts to $\delta_0$ on $n-1$ dimensions. Upper bounds:
- $B_1=1$; $B_2=\frac12(1+(-1)^{y_1y_2})$; $B_3=\frac12(1+(-1)^{e_2(y)})$, since $\binom w2$ is even iff $w\equiv0,1$ (4).
- $\beta(4)\le2\beta(2)=4=Q(3)$ and $\beta(5)\le2\beta(3)=4=Q(4)$ by the splitting.
- I checked $B_4=\frac14(1+(-1)^q)(1+(-1)^{(a+b+c)z})$: the first factor is $2[\text{at most one of }a,b,c]$, and then $a+b+c\in\{0,1\}$, so the second is $2[\text{not both a unit among }a,b,c\text{ and }z=1]$. It equals $\Omega B_2$.

Correct.

**Intervals** (each endpoint rechecked).
- $\mathrm{fs}(W_5)\in[Q(4),2\beta(4)]=[4,8]$, so $G(5)\in[1,2]$.
- $\mathrm{fs}(W_6)\in[Q(5),2\beta(5)]\subseteq[5,8]$, so $G(6)\le8/Q(5)\le\frac85$.
- $\mathrm{fs}(W_7)\in[Q(6),2\,\mathrm{fs}(W_5)]\subseteq[5,16]$, so $G(7)\le16/5$.
- $\beta(6)\in[Q(5),2\beta(4)]\subseteq[5,8]$, so $\rho(6)\le\frac85$.

The lower ends $G\ge1$, $\rho\ge1$ come from S39601(a) and S39906(a). The pattern $\mathrm{fs}(W_m)=2\beta(m-1)=2Q(m-2)$ holds at $m=2,3,4$ (values $2,4,4$). Correct.

**Novelty.** I did not find $\mathrm{fs}(W_3)=4$ or $\beta(4)=\beta(5)=4$ on any card or INDEX title I read (ranges in §0). Near misses:
- S4481(4) ($S_{\mathrm{fs}}(3)=4$) is about the whole symmetric span and gives only $\le4$.
- S4507 is about the Walsh-rotated $W$, where the value at $n=3$ is 2, a different function.
- S33064's "$W_3$ sieve pair" $\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$ is a $\chi$-decomposition with support dimension 2, not full support.
- Round 60 referees 07 and 11 had only $\rho(2)=\rho(3)=1$ and $G(4)=1$.

A complete check needs Grep, which the rules forbid. The coordinator should search "W_3" and "D^3_1" before adoption. The risk is low and the fact is small.

Fixes to S39907 (no Statement change):
1. Reading, "The only $G>1$ at $m\ge2$ is $G(3)=2$": $G$ is known exactly only for $m\le4$, and $G(5)\in[1,2]$, $G(7)\le\frac{16}5$ allow more. Write "the only known value".
2. Add S4575 to `related`, with the remark on real ranks above.
3. Novelty: say "not found in the cards read by line 01 and referee 05", and name the near misses above.

### 1.2 S39906 (ball form, splitting, regularity): Correct (PROVED, re-derived)

- **(a)** In $y=(x_1,\dots,x_{m-1})$ on $O$ ($x_m=1\oplus\sum y_i$): $e_i\mapsto e_i$, $e_m\mapsto0$; odd $x$ with $x_m=0$ has $|y|=|x|\ge3$ unless a unit, and with $x_m=1$, $x\ne e_m$, has $|y|=|x|-1\ge2$. So $W_m|_O=B_{m-1}$.
  - A $\mathbb Z_4$ phase restricted to $O$ is a phase in $y$. Its $l_mx_m$ term becomes $l_m(1-e_1(y)+2e_2(y))$ mod 4 (as $x_m=1-p$ with the parity $p\equiv e_1-2e_2$), and its $2b_{im}x_ix_m$ terms only need $x_m$ mod 2. Conversely, a phase in $y$ extends by ignoring $x_m$.
  - Hence $\beta(m-1)\le\mathrm{fs}(W_m)\le2\beta(m-1)$, using $\mathbf 1_O=\frac12(1-(-1)^{|x|})$.
  - With $Q(m-2)\le Q(m-1)\le2Q(m-2)$ this gives $\frac12\rho(m-1)\le G(m)\le2\rho(m-1)$, and the two GAIN/ball transfers in the card follow.
- **(b)** I checked $a+b+c=(a\oplus b\oplus c)+2\,\mathrm{maj}(a,b,c)$, hence $|x|=|\pi x|+2q$, and the S4480 identity pointwise for $q=0$ and $q=1$.
  - At $w\le1$ the $w-2$ layer is empty, so $\Omega=[q=0]\cdot(\,\cdot\circ\pi)$.
  - $\varphi\circ\pi$ is a phase because $a\oplus b\oplus c\equiv a+b+c-2(ab+ac+bc)$ (mod 4). So each phase lifts to two.
  - $\beta(n)\le2^{\lfloor n/2\rfloor}$ from $\beta(1)=1$, $\beta(2)=2$.
- **(c)** Restriction to $x_m=0$ (resp. $y_n=0$) gives monotonicity. Then $G(m)\ge G(m-1)Q(m-2)/Q(m-1)$ and $G(m)\le2G(m-2)Q(m-3)/Q(m-1)$, for $m\ge3$.

Only a reading needs fixing (report §1.3(c), and S39909's "$n=6,7$ where $Q$ first beats the tower"). $Q$ beats the tower already at 5 bits: $Q(5)\le Q(6)\le7<8=2^{\lceil5/2\rceil}$. So the first index where $Q$ falls below the tower is 5, which is why $\beta(6)$ is the first open ball case.

<!-- V12-END -->

### 1.3 S39908 (calibration): Correct with fixes (PROVED, re-derived)

**(a) S4484 at $k=1$.**
- Clause 1 with $g=\mathrm{fs}(W_m)/Q(m)$ says exactly $\mathrm{fs}(W_m)\le\lceil m/2\rceil Q(m)$. Its second half, $Q(m)\le\frac32 2^{\lceil m/2\rceil}/g$, coincides with clause 2.
  - S39601(a)'s unrelaxed bound $\lfloor m/2\rfloor Q(m-1)+(m\bmod2)Q(m)$ implies clause 1 for **every** $m\ge2$, since $Q(m-1)\le Q(m)$.
  - Line 01's comparison through the relaxations $G\le2\lceil m/2\rceil$ versus $G\le\lfloor m/2\rfloor+2$ is also right (for $m\ge3$, not only $m\ge4$).
- Clause 2 is $G(m)\le\frac32 2^{\lceil m/2\rceil}/Q(m-1)$, which is S4481(3) weakened by $\frac32$. Clause 3 follows from S4481(3). The exponent $\frac12-\frac{\log_27}6=0.0321$ is right.
- **Overclaim at small $m$.** The card's Statement says "for large $m$" and is correct. But its title ("nothing in $[1,\lfloor m/2\rfloor+2]$") and report §1.5(a) ("puts no constraint on $G(m)$") drop the qualifier. At small $m$, clause 2 *is* stronger than S39601(a):
  - $m=5$: $\frac32\cdot8/Q(4)=3<4$;
  - $m=6$: $\le12/5<5$;
  - $m=7$: $\le24/5<5$;
  - $m=8$: $\le24/5<6$ (using $Q(7)\ge5$).
  - With S4532 alone, the crossover cannot be certified before $m$ of order 150–200: at $m=6t+1$ the comparison is $3(8/7)^t$ versus $3t+2$, which first wins at $t\approx25$.
  - None of this matters for GAIN, which is asymptotic. But "exactly what S4484 blocks" is: nothing beyond S39601(a) for large $m$, and nothing beyond S4481(3) for any $m$.
- **Method reading.** A direct-sum proof of $\mathrm{fs}(W_m)\ge gQ(m)$ reproves $\chi(W_m)\ge g$, which is free at $k=1$ (S0030). Correct.

**Disjoint charging.** If the $m$ isolated point problems (flats $H_i$ with $W_m|_{H_i}=\delta_{e_i}$) used disjoint phase sets, then $G\ge m$. S39601(a) refutes this for $m\ge5$, as line 01 says. The exact values refute it for every $m\ge2$: $G(2),G(3),G(4)=1,2,1<m$. Quantitatively, the average number of units a phase must serve is at least $m/(\lfloor m/2\rfloor+2)\to2$. Correct.

**(b) Symmetric phases.**
- An $S_m$-invariant exponent has $l_i=\ell$ and $b_{ij}=b$, so it equals $\ell|x|+2b\binom{|x|}2$. Both terms depend only on $|x|\bmod4$.
- For $m\ge5$, $W_m$ takes different values at weights 1 and 5, so it is not in the span. Correct.
- This is indeed the full-support case of S38645's SKETCH. The SKETCH needs $m\ge6$ because it also allows the non-full-support symmetric state $|1^m\rangle$, which can correct weight 5 at $m=5$; full support removes that, so $m\ge5$ is right.
- **Fix.** The Meaning's "constructions must break $S_m$-symmetry" should say "must use non-invariant phases". (b) does not exclude orbit-closed decompositions (an $S_m$-invariant multiset of non-invariant phases).
  - SKETCH, not re-derived: S4496 (title: orbit-closed $\mathrm{fs}$ of a symmetric function is about $\binom n{\delta(F)}$, every layer of order $2^{H(1/4)n}$) would make orbit-closed decompositions of $W_m$ cost $2^{0.81m}$. That is above $Q(m-1)\le2^{0.47m+O(1)}$ (S4532), so a refutation of GAIN must break orbit-closure too, provided S4496 covers $k=1$.

**(c) Heavy part.** $f_4=W_m+h_m$, $\mathrm{fs}(f_4)\le4$, and subadditivity give $|\mathrm{fs}(W_m)-\mathrm{fs}(h_m)|\le4$. For $m\le4$, $h_m=0$ and $\mathrm{fs}(W_m)\le4$. The universal bound over all $g$ agreeing with $W_m$ on weights $\le4$ is at most $\mathrm{fs}(f_4)\le4$. The pinning hyperplane contains weight-5 points (for example $e_1+e_2+e_3+e_4+e_5$). The ball analogue ($B_n$ versus $\frac12(1+(-1)^{e_2})$ differ exactly on weights $\ge4$, $\equiv0,1$ mod 4) also checks.
- "GAIN$_\eta$ iff $\mathrm{fs}(h_m)\ge m^{\eta-o(1)}Q(m-1)$" is right as "∃$\eta$ iff ∃$\eta'$", since $Q(m-1)\to\infty$. Correct.

**GAIN range.** S39908's Meaning ("GAIN$_\eta$ with $\eta>1$ is false") and report §1.5(a) ("the range is $\eta\in(0,1]$") **miss $\eta=1$**. $G(m)\ge m$ contradicts $G(m)\le\lfloor m/2\rfloor+2<m$ for $m\ge5$, so the admissible range is $0<\eta<1$. A linear gain $G(m)\ge cm$ is possible only with $c\le\frac12$. Fix in S39901, S39908 and report §1.5(a), §1.6.

### 1.4 S39904: Correct (PROVED)

$m\ge1/(1-c)$ gives $cm\le m-1$, so $\lceil cm\rceil\le m-1$ and $Q(\lceil cm\rceil)\le Q(m-1)$. Fix (cosmetic): "LGAIN and GAIN$_\infty$ are incomparable as stated" is a READING. Non-implication between open statements is not proved; write "no implication either way is known".

### 1.5 S39905: Correct with fixes (PROVED, re-derived)

- **The constant.** S2303(2) at $g=\delta_0$ gives $\ell\le12\sqrt{s\log_2(2s)}$, i.e. $144\,s\log_2(2s)\ge\ell^2$.
  - Either $s\ge\ell^2$, which already exceeds the bound;
  - or $\log_2(2s)\le1+2\log_2\ell$ and $s\ge\ell^2/(288\log_2\ell+144)$.
  - With $\ell=\lceil cm\rceil\in[cm,m]$: numerator $\ge c^2m^2$ and denominator $\le288\log_2m+144$. So $\mathrm{fs}(W_m)\ge c^2m^{2+\eta}/(288\log_2m+144)$. **Correct**, and it beats $m^{2+\epsilon}$ for $\epsilon<\eta$.
- **(b), bounded gaps.** Correct: $m_k>m/C$ and $\mathrm{fs}(W_\cdot)$ is monotone (restriction to $x_m=0$).
  - Remark: (b) is subsumed by (a) after changing $c$. Bounded-gap LGAIN$_{\eta,c}$ implies LGAIN$_{\eta',c/C}$ at *every* large $m$, for each $\eta'<\eta$ (S40100(b)), because both $\mathrm{fs}(W_m)$ and $Q(\lceil cm\rceil)$ are monotone. So LGAIN is closed under bounded gaps.
- **Dichotomy.** The two bullets are correct under their uniform hypotheses ($G\le m^{o(1)}$ for all $m$, or $Q(n)\le n^{2+o(1)}$ for all $n$), equivalence being up to $o(1)$ in the exponent. Fix: "the gain matters exactly in the world where AND fails" overstates. The negation of AND$_{2+\epsilon}$ is only an infinitely-often statement, and in mixed worlds ($Q$ oscillating) neither bullet applies.
- **Scope.** Consistent with S39752, S39753 and round 60 referee 11 (not re-derived; outside my priorities). The condition $a<\epsilon'<\eta$ is right.

### 1.6 S39900 (definition): Correct

$G_d$ is nondecreasing in $d$ because $Q$ is. $\beta(m-1)=F_1(m)$ (S39522, for $m\ge3$) and $\rho(m-1)=\rho_1(m)$ both check.

<!-- V16-END -->

### 1.7 Open cards: restatement checks

**S39901 (GAIN$_\eta$): confirmed, with two fixes.**
- **Range.** The card says "false for $\eta>1$". It is false for $\eta\ge1$ (§1.3), so the admissible range is $0<\eta<1$. "Only $\eta\le1$ is possible" is therefore **not right at the endpoint**. The supremum of admissible exponents is 1, and it is not attained.
- **Is it a duplicate of S39526 at $J=1$? No.**
  - EMB$_1$ says $\rho(m-1)\le m^{o(1)}$. Its "no" answer says: for some $\eta>0$, $\rho(m-1)\ge m^\eta$ for **infinitely many** $m$.
  - GAIN$_\eta$ asks for $G(m)\ge m^\eta$ for **all large** $m$.
  - GAIN$_\eta$ implies the no answer, since $\rho(m-1)\ge G(m)/2\ge m^\eta/2$ (S40100(a)). The converse is not known.
  - The difference is not cosmetic. The no answer gives $\mathrm{fs}(W_m)\ge m^{2+\eta-o(1)}$ only infinitely often, possibly with unbounded gaps, which is not FSW (S39905(b) needs bounded gaps).
  - So S39901 is the eventual form of the no answer, the form FSW needs. Keep both cards, link them, and replace "= S39526's no at $J=1$" (Hand-back, card Description) by "implies".
- The remaining checks hold: not implied by AND, not implied by FSW, not a growth law; the calibration bullets are right.

**S39902 (GAIN$_\infty$): Statement fine; the restatement check contains one false sentence.**
- "It is the weakest 'no' to S39526 at $J=1$" (card) and "the no side of S39526 at $J=1$ in its weakest form" (report §2) are **wrong**. GAIN$_\infty$ does not imply the no answer: $G(m)\asymp\log m$ satisfies GAIN$_\infty$ and EMB$_1$ ($\log m=m^{o(1)}$). And the no answer does not imply GAIN$_\infty$ (large $\rho$ infinitely often, $\rho=1$ infinitely often).
- No implication either way is known; the two are independent as far as the ledger goes. Replace the sentence by "logically independent of EMB$_1$ as far as known; it is the negation of '$\liminf G<\infty$'".
- The rest checks: known bounds $1\le\rho(n)\le\min\{2(\lfloor\frac{n+1}2\rfloor+2),2^{\lfloor n/2\rfloor}/Q(n-1)\}$ (from $\rho\le2G$ and S39906(b)); a yes to S39909 refutes it; S4484 is silent; what it gives is $\omega(m^2/\log m)$, not FSW.

**S39903 (LGAIN): confirmed.**
- I re-derived the claim that fast growth of $Q$ alone gives LGAIN: $\lceil c'(m-1)\rceil\ge\lceil cm\rceil$ once $(c'-c)m\ge c'$.
- Under $Q(n)=n^{A+o(1)}$, LGAIN, GAIN$_\eta$ and $\mathrm{fs}(W_m)\ge m^{A+\eta}$ coincide up to $o(1)$.
- Not FSW: under $A>2$, FSW holds and LGAIN still asks more. Not TG$'$ or S0023.
- S4484 is silent: $m^\eta Q(cm)\le m^\eta2^{0.47cm+O(1)}$ stays below $2^{\lceil m/2\rceil}$.
- Addition: LGAIN is closed under bounded gaps (S40100(b)). So "the inequality along a sequence with bounded ratios" is LGAIN itself with $c$ replaced by $c/C$, not a weaker statement. LGAIN is the right "smallest open statement that finishes the uncertainty half" within this family.

**S39909 (Question BALL): confirmed. Would a yes refute GAIN and make FSW ⇔ AND? Yes.**
- Yes means $\rho\equiv1$, so $G(m)\le2\rho(m-1)=2$ for all $m$. That refutes GAIN$_\eta$ for every $\eta$ and GAIN$_\infty$.
- Then $Q(m-1)\le\mathrm{fs}(W_m)\le2Q(m-1)$. FSW$_\epsilon$ gives $Q(n)\ge(n+1)^{2+\epsilon}/2$, hence AND$_{2+\epsilon'}$ for $\epsilon'<\epsilon$; AND$_{2+\epsilon}$ gives FSW$_{\epsilon'}$. So FSW ⇔ AND as existential statements, which is the card's claim.
- Two additions:
  - A yes is far more than needed. EMB$_1$ ($\rho\le m^{o(1)}$) already makes FSW ⇔ AND up to $o(1)$ (S40100(c)), and $\rho$ bounded along one subsequence ($\liminf\rho<\infty$) already refutes GAIN$_\infty$. So BALL is the strongest member of the refutation side, which suits a finite test but not an asymptotic route.
  - Small case, conditional on the real values (S4575: real rank 7 at 5 and 6 bits). If $Q(5)=Q(6)=7$, then BALL at $n=6$ asks $\beta(6)=7$, and at $n=7$ asks $\beta(7)=7$, which forces $\beta(6)=\beta(7)=7$. Each saves exactly one phase on the splitting bound 8. If $\mathbb Z_4$ phases beat the real rank at 5 bits, more must be saved.
- Not a restatement of S39902 (exact equality versus divergence); not decided by any card read.

<!-- V17-END -->

### 1.8 New card

- `cards-05/S40100-gain-conjectures-versus-EMB-at-J-1-and-closure-of-LGAIN-under-bounded-gaps.md` (PROVED). It records three things:
  - (a) GAIN$_\eta$ ⇒ $\rho(n)\ge n^\eta/2$ eventually, hence not EMB$_1$;
  - (b) bounded-gap LGAIN$_{\eta,c}$ ⇒ $\mathrm{fs}(W_m)\ge C^{-\eta}m^\eta Q(\lceil cm/C\rceil)$ for all $m$;
  - (c) EMB$_1$ ⇒ $G\le m^{o(1)}$, and then FSW gives AND.
- It replaces the incorrect relation sentences of S39901 and S39902 and makes S39905(b) a corollary. No line 01 file was edited.

## 2 Strategic note

1. **The formulation is sound and the small cases are honest.** All PROVED content holds. But every exact value ($m\le4$, $n\le5$) lies where $Q$ equals the tower and the mod-4 coincidences hold ($W_m=f_4$ for $m\le4$; $B_n=\frac12(1+(-1)^{e_2})$ for $n\le3$; $\Omega$-lifts for $n=4,5$). So, as line 01 says, they carry no asymptotic evidence. The first informative cases, $\beta(6)$ against $Q(5)$ and $\beta(7)$ against $Q(6)$, need the exact $\mathbb Z_4$ values of $Q(5),Q(6)$. Only the real ones are known (7, S4575). Under the real values, BALL at $n=6,7$ is "can the ball save one phase on the splitting bound 8". That is a finite question, but not a hand calculation.
2. **The EMB relation is where line 01's cards were loose, and it matters for FSW.**
   - The quantity that feeds FSW is LGAIN, an *eventual* bound that may lose a constant fraction of dimensions and is closed under bounded gaps (S40100(b)).
   - EMB's no answer (infinitely often) does not feed FSW, and GAIN$_\infty$ is unrelated to EMB by any known implication.
   - So round 60's shorthand "GAIN$_\eta$ = S39526 at $J=1$" should read "GAIN$_\eta$ ⇒ no to S39526 at $J=1$".
3. **The range of the target.** GAIN lives in $0<\eta<1$. The interval runs from "the ball costs a point" ($G\asymp1$, BALL) to "pair pricing is optimal up to a constant" ($G\asymp m$, $c\le\frac12$). By S39753 the FSW route can never be worth more than one power of $m$, so the upper end is the whole prize.
4. **Calibration that a construction must respect** (for line 04):
   - non-invariant phases (S39908(b));
   - weight $\ge5$ read and killed (S39908(c));
   - probably not orbit-closed (S4496, SKETCH, §1.3);
   - not a black-box use of point decompositions, which is pair pricing (S4483 Description).
   
   A lower-bound argument must read weight $\ge5$ and allow average sharing $\to2$ units per phase. S4484 adds nothing at $k=1$ asymptotically.
5. **No lever for $G\to\infty$ exists in line 01**, and I see none from its material. The splitting is ratio-neutral against the tower (READING, agreed), so it can neither certify nor refute a gain once $Q$ beats the tower (from 5 bits on). I endorse line 01's obstruction with the corrections above. GAIN$_\infty$ (equivalently $\rho\to\infty$) is the weakest separating statement. LGAIN is the smallest statement that finishes the uncertainty half, and it is not weakened by bounded gaps. BALL is the finite test.

<!-- S2-END -->

## 3 Fixes

1. **S39901**, Description and report §1.5(a), §1.6: "false for $\eta>1$" / "range $(0,1]$" → "false for $\eta\ge1$; range $0<\eta<1$".
2. **S39901**, Description and Hand-back: "the no answer to EMB (S39526) at $J=1$" / "= S39526's no" → "implies the no answer (S40100(a)); the no answer is only infinitely often and does not give FSW". Add S40100 to `related`.
3. **S39902**, restatement check and report §2: delete "the weakest no to S39526 at $J=1$". Write "no known implication with EMB$_1$ either way ($G\asymp\log m$ satisfies both)".
4. **S39908** title and report §1.5(a): add "for large $m$". At small $m$ clause 2 (and S4481(3)) is stronger than S39601(a), for example $G(5)\le3$ against 4. S4532 alone certifies the crossover only around $m\approx150$–$200$. Clause 1 is implied by S39601(a)'s unrelaxed bound for every $m\ge2$. Replace "yields exactly $G\le2\lceil m/2\rceil$" by "yields $\mathrm{fs}(W_m)\le\lceil m/2\rceil Q(m)$, hence $G\le2\lceil m/2\rceil$".
5. **S39908** Meaning:
   - "Constructions must break $S_m$-symmetry" → "must use non-invariant phases; orbit-closed decompositions are not excluded by (b), but are by S4496 if it covers $k=1$ (SKETCH)".
   - Disjoint charging: add "false for every $m\ge2$ by the exact values".
6. **S39907**: "The only $G>1$ at $m\ge2$" → "the only known"; add S4575 to `related` (real ranks 7 at 5 and 6 bits); novelty "not found in cards read by line 01 and referee 05; S4507 (Walsh form, value 2 at $n=3$) and S33064 (support-dimension-2 $W_3$ pair) are different". The coordinator should run a Grep for "W_3", "D^3_1" before adoption.
7. **S39906 / S39909 / report §1.3(c)**: "$Q$ first beats the tower after $n=6$" → "from 5 bits on ($Q(5)\le Q(6)\le7<8$)".
8. **S39904**: "incomparable as stated" → "no implication either way is known" (READING).
9. **S39905**:
   - Note that (b) follows from (a) via S40100(b).
   - Dichotomy: "exactly where AND fails" → "under the uniform hypothesis $Q(n)\le n^{2+o(1)}$; the negation of AND is only infinitely often, and mixed worlds fit neither bullet".
10. **S39909**:
    - Add "a yes is much more than needed: EMB$_1$ already gives FSW ⇔ AND (S40100(c)), and $\liminf\rho<\infty$ already refutes GAIN$_\infty$".
    - Add the conditional reading under the real values (§1.7).

<!-- S3-END -->

## Hand-back

Referee 05 of line 01, round 61. Ids S40100 used, S40101–S40129 free. No ledger edits; no line 01 file edited.
- Every PROVED claim re-derived by hand. **No Wrong, no Gap.**
- **$\mathrm{fs}(W_3)=4$ is Correct**, case analysis redone in full (Lemma A, two circles, Cases A/B, both 16-value tables). $\beta(n)=Q(n-1)$ for $n\le5$, the $Q$ values (S4485, S4522, S4523, S4532) and the intervals $G(5)\in[1,2]$, $G(6)\in[1,\frac85]$, $G(7)\in[1,\frac{16}5]$ are Correct. Not found elsewhere in the ledger parts read; Grep check advised.
- Verdicts (files in `attacks/round61-gain/cards-01/`):
  - Correct: `S39900-gain-G-m-lossy-gain-G-d-m-ball-rank-beta-n-and-ball-ratio-rho-n.md`; `S39904-GAIN-eta-implies-LGAIN-and-GAIN-infinity.md`; `S39906-ball-form-of-the-gain-splitting-fs-W-n-le-2-fs-W-n-minus-2-beta-n-le-2-beta-n-minus-2-and-regularity-of-G.md`.
  - Correct with fixes:
    - `S39905-LGAIN-implies-FSW-also-along-sequences-with-bounded-gaps.md`: constant $c^2/(288\log_2m+144)$ verified; (b) is a corollary; dichotomy wording.
    - `S39907-fs-W3-equals-4-beta-n-equals-Q-n-minus-1-for-n-le-5-and-small-values-of-the-gain.md`: "only known $G>1$"; novelty wording; S4575.
    - `S39908-calibration-of-the-gain-S4484-at-k-1-blocks-nothing-below-m-over-2-symmetric-phases-miss-W-m-for-m-ge-5-heavy-part-carries-the-gain.md`: "blocks nothing" holds only for large $m$; $\eta=1$ also excluded; "break symmetry" means non-invariant phases; disjoint charging fails for all $m\ge2$.
- Open cards:
  - `S39903-Conj-LGAIN-lossy-gain-fs-W-m-at-least-m-to-the-eta-times-Q-of-cm.md` and `S39909-Q-BALL-does-the-radius-1-ball-on-n-bits-always-cost-exactly-Q-n-minus-1-phases.md`: restatement checks confirmed. A yes to BALL refutes GAIN$_\eta$ and GAIN$_\infty$ and gives FSW ⇔ AND, but is far more than needed.
  - `S39901-Conj-GAIN-eta-full-support-rank-of-W-m-is-at-least-m-to-the-eta-times-Q-m-minus-1.md`: GAIN$_\eta$ is possible only for $0<\eta<1$ (not $\le1$). Not a duplicate of S39526 at $J=1$: it implies the no answer, which holds only infinitely often and does not give FSW.
  - `S39902-Conj-GAIN-infinity-the-gain-G-m-tends-to-infinity.md`: the "weakest no to S39526 at $J=1$" claim is wrong ($G\asymp\log m$ fits both).
- New PROVED card `attacks/round61-gain/cards-05/S40100-gain-conjectures-versus-EMB-at-J-1-and-closure-of-LGAIN-under-bounded-gaps.md`: GAIN$_\eta$ ⇒ not EMB$_1$; bounded-gap LGAIN = LGAIN$_{\eta',c/C}$; EMB$_1$ ⇒ $G\le m^{o(1)}$.
- Strategic: line 01's obstruction stands with these corrections. LGAIN is the target, BALL at $n=6,7$ the finite test (needs exact $\mathbb Z_4$ values of $Q(5),Q(6)$). No lever for $G\to\infty$.
