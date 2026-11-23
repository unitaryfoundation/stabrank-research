# Round 54, referee 09 of line 03 (03-adversary.md, cards S35860-S35867)

Status: DONE. No card is wrong in substance; S35860(c) is false at $m\le2$ (corrected card S36060). S35860(a) duplicates S34343(d) and S35866 duplicates S4103(3)(b). S35862, S35864, S35865 are correct with fixes; S35862's cap is right but the refutation of the polynomial form is much stronger than stated (block webs: W-stability at excess $C$ needs $w\ge2^{\lfloor C\rfloor-1}-1$). S35861 and QJ both imply the ledger conjecture S34345, and a yes to S34586 refutes S35861 at $C=2$.

## 0 Inputs read

`00-brief.md`; `03-adversary.md` in full; the eight cards in `cards-03/`; sources S35540, S35502, S35650, S35660, S35611 (round-53 files), ledger S2303, S0338, S1125, S34880, S32865, S4103, S2882; INDEX rows S0300-S0389, S4355-S4584, S32800-S33503 and S33504 onward (duplicate search). Pure reasoning, hand checks only, no Bash.

Conventions as in the attack file: $S^{\otimes m}|x\rangle=i^{|x|}|x\rangle$, $\sigma_m=\mathbf 1_{\{|x|\equiv1\,(4)\}}$, $J_m=\mathbf 1_{E^{(1)}_m}$.

## 1 Verdicts per card

### S35860 (layer-one giant web): Correct with fixes

Checked line by line.

*Sieve identity (0.1).* For odd $x$: $|x|\equiv1$: $\frac12(1-i\cdot i)=1$; $|x|\equiv3$: $\frac12(1-i\cdot i^3)=\frac12(1-1)=0$. So $\sigma_m\mathbf 1_F=\frac12(\mathbf 1_F-iS^{\otimes m}\mathbf 1_F)$ pointwise for every $F\subseteq\mathrm{Odd}_m$; $S^{\otimes m}$ is Clifford, so both are stabilizer states on $F$. Correct.

*Lemma 1.2 (partition).* For $z=(x,y)$ odd, exactly one of: $y=0$ ($x$ odd, and $z\notin\Lambda_1$ iff $x\notin\Lambda_1$); $x=0$ (symmetric); $x$ odd and $y\in\mathrm{Even}_b\setminus0$; $x\in\mathrm{Even}_a\setminus0$ and $y$ odd. The four sets are disjoint ($z=0$ is even; case (iii) has $x\ne0$, $y\ne0$). Points of (iii), (iv) have weight $\ge1+2$. Staircase pieces of $\mathrm{Even}_b\setminus0$: $\dim\mathrm{Even}_b=b-1$ flats ($0$ flats when $b=1$, correct since $\mathrm{Even}_1\setminus0=\emptyset$); $\mathrm{Odd}_a\times(\text{piece})$ is an affine flat. Recursion $\alpha(a+b)\le\alpha(a)+\alpha(b)+a+b-2$: correct. Induction with $a=\lceil m/2\rceil$: $\lceil\log_2\lceil m/2\rceil\rceil=\lceil\log_2m\rceil-1$ holds for all $m\ge2$ (if $2^{k-1}<m\le2^k$ then $2^{k-2}<\lceil m/2\rceil\le2^{k-1}$, and $m=2$ gives $0=1-1$); $\lceil\log_2b\rceil\le\lceil\log_2a\rceil$; so $\alpha(m)\le m(\lceil\log_2m\rceil-1)+m-2$. Correct.

*Hand checks.*
- $m=3$: split $(2,1)$: (iii) empty, (iv) $=\{11\}\times\{1\}=\{111\}$; $\alpha(3)=1$. On $\{111\}$ the pair is $\frac12(1-i\cdot(-i))\delta_{111}=0$. So $W_3=\frac12\mathbf 1_{\mathrm{Odd}}-\frac i2S^{\otimes3}\mathbf 1_{\mathrm{Odd}}$: weight 1 gives $\frac12(1+1)=1$, weight 3 gives $0$. Two terms $=\chi(W_3)$. Correct.
- $m=4$: split $(2,2)$: (iii) $\{10,01\}\times\{11\}$, (iv) $\{11\}\times\{10,01\}$, two lines; the four weight-3 points are not a flat ($1110+1101+1011=1000$), so $\alpha(4)=2$. $J_4=0$ and both pairs vanish (all weights 3). $W_4$ = two terms. Correct.
- $m=5$: split $(3,2)$: (i) $\{11100\}$; (ii) empty; (iii) $\mathrm{Odd}_3\times\{11\}$ (4 points, weights 3,3,3,5); (iv) staircase of $\mathrm{Even}_3\setminus0$ with $w_1=110$, $w_2=011$: $\{110\}\times\mathrm{Odd}_2$ and $\{011,101\}\times\mathrm{Odd}_2$. Four flats, $1+4+2+4=11=16-5$ points. Only the (iii) pair survives, equal to $\delta_{11111}=J_5$ (value $\frac12(1-i\cdot i^5)=1$ at weight 5). $W_5$ = four terms, $\chi(W_5)=3$. Consistent.

*Statement (c), "exactly two".* For $m\le2$ the two sieve terms are proportional: $S^{\otimes m}\mathbf 1_{\mathrm{Odd}}=i\,\mathbf 1_{\mathrm{Odd}}$ (all odd weights equal 1), so they merge into one term ($W_1=\delta_1$, $W_2=\mathbf 1_{\mathrm{Odd}_2}$). For $m\ge3$ weights 1 and 3 give the values $i,-i$, so the two are non-proportional; no other term has support $\mathrm{Odd}_m$ (all others avoid $\Lambda_1$), so after merging exactly two terms meet $\Lambda_1$. **Fix 1:** (c) "exactly two" needs $m\ge3$ (for $m\le2$: one term).

*Description, number of junk points.* "$J_m$ ($2^{m-3}$ points)" is wrong: $\#\{|x|\equiv1\,(4)\}=2^{m-2}+2^{m/2-1}\cos\frac{(m-2)\pi}4$, so $|E^{(1)}_m|=2^{m-2}+O(2^{m/2})-m$ (at $m=5$: $6-5=1$). **Fix 2:** replace $2^{m-3}$ by $2^{m-2}(1+o(1))$ (same slip in 03 §1.2 Reading).

Count bound $2+2m\lceil\log_2m\rceil$ (pairs on flats of constant weight class merge or vanish, which only lowers it): correct. The merge remark in the proof is correct. Verdict: **Correct with fixes 1, 2.** The proof in 03 §1.2 is complete.

**Duplicate (main finding on S35860).** Part (a) is [[S34343]](d) (refereed, round 52 line 55): the same recursion $\bar\rho(\nu_1+\nu_2)\le\bar\rho(\nu_1)+\bar\rho(\nu_2)+\nu_1+\nu_2-2$, the same partition $[O_L\times(E_R\setminus0)]\sqcup[J_L\times0]\sqcup[(E_L\setminus0)\times O_R]\sqcup[0\times J_R]$ with Jamison chains (= staircases), the same bound $\mu\lceil\log_2\mu\rceil$; its proof is a flat partition of $\mathrm{Odd}_\mu\setminus\Lambda_1$, i.e. exactly $\alpha(\mu)\le\mu\lceil\log_2\mu\rceil$. The lower bound $\alpha(m)\ge m-2$ (03 §2, S35863) is [[S34343]](b),(e). The reading "giant webs exist at layer 1" is the window pull-back of [[S34342]]: a full term $\phi_G$ on $\mathrm{Odd}_\mu$ plus cleaners avoiding the units. In that language the web of (c) is wasteful by a factor 2:

**Remark R1 (PROVED).** $-iS^{\otimes m}\mathbf 1_{\mathrm{Odd}}=\phi_{K_m}$, where $\phi_G=(-1)^{e_G(x)}\mathbf 1_{\mathrm{Odd}}$: on odd $x$, $-i\cdot i^{|x|}=(-1)^{(|x|-1)/2}=(-1)^{\binom{|x|}2}$. So (c) is the average of the two one-giant-term webs $W_m=\phi_G-\phi_G\mathbf 1_{\mathrm{Odd}\setminus\Lambda_1}$ for $G=\emptyset$ and $G=K_m$ (note $\phi_G=1$ on $\Lambda_1$). Each alone is a decomposition with $1+\alpha(m)\le1+m\lceil\log_2m\rceil$ terms, exactly one of which (dimension $m-1$) meets $\Lambda_1$, valid for every $m\ge2$. More generally $W_m$ has a decomposition with $1+\rho(m)$ terms with only one term meeting $\Lambda_1$, $\rho$ the cleaning number of [[S34342]], and $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$, $\rho(9)\le13$ ([[S34583]]).

Recommendation: do not adopt S35860 as a new theorem. If kept, adopt the corrected form `cards-09/S36060-layer-one-giant-web-corrected.md` (m >= 3 in the sieve clause, one-giant-term form, uses S34343).

### S35861 (WS_bdd conjecture): Correct as a conjecture, with fixes to the Description

Well-posed: for each $C$, the quantifiers ($\exists\beta,w$, $\forall$ large $m$, $\forall$ decompositions with $\le Cm$ pairwise non-proportional terms) are clear; "dimension" is support dimension. Not a duplicate: [[S32865]] (excess $K$), [[S32869]] ($(\frac12+\epsilon)m$ terms), [[S33037]], [[S33063]]/[[S33230]], [[S33122]]/[[S33123]] are all different, and none restricts the low terms to supports meeting $\Lambda_1$. At $C=1$ it implies S32869 and S32865 (low$_w$ terms are terms of bounded dimension). Correct so far.

Two facts the card misses (both PROVED here):

**R2 (S35861 implies a superlinear cleaning number, hence the ledger conjecture [[S34345]]).** If $\rho'(m)\le Km$ along a sequence, $\rho'$ the support-only version of [[S34342]]'s $\rho(m,\emptyset)$, then $W_m=\mathbf 1_{\mathrm{Odd}}-(\text{cleaning combination})$ has $\le Km+1$ terms and its only term meeting $\Lambda_1$ has dimension $m-1$; this contradicts WS$(K+1,\beta,w)$ once $m-1>w$. So S35861 gives $\rho'(m)/m\to\infty$, hence $\rho(m)/m\to\infty$ ($\rho\ge\rho'$), hence $\rho(m)-2m\to\infty$, which is [[S34345]]. Consequently a yes to the ledger question [[S34586]] ($\rho(\mu)\le2\mu-6$ for all $\mu\ge4$) refutes S35861 already at $C=2$: then $W_m$ has $\le2m-5$ terms and no low$_w$ term for any $w\le m-2$. The known values $\rho(\mu)\le2\mu-6$ ($4\le\mu\le8$), $\rho(9)\le13$ lie on that line.

**R3 (block web: $w(C)$ must be exponential in $C$).** Let $q\ge2$, $m=kq+r$, $0\le r<q$, blocks $B_1,\dots,B_k$ of size $q$ and a remainder $R$. Then
$$W_m=\sum_{j}\Big(\mathbf 1_{\mathrm{Odd}_{B_j}}-\sum_{F\in P_q}\mathbf 1_F\Big)\otimes|0\rangle_{\overline{B_j}}+W_R\otimes|0\rangle_{\overline R},$$
$P_q$ a partition of $\mathrm{Odd}_q\setminus\Lambda_1$ into $\alpha(q)$ flats and $W_R$ optimal. Supports in different blocks differ, so the terms are pairwise non-proportional; the cleaners $\mathbf 1_F\otimes|0\rangle$ have weight $\ge3$; the block terms have dimension $q-1$. Total $\le m(\lceil\log_2q\rceil+\frac1q)+q$ terms, at most $\lceil r/2\rceil<q$ of them low$_{q-2}$. With $q=w+2$: **WS$(C,\beta,w)$ is false for every $\beta>0$ whenever $C\ge\lceil\log_2(w+2)\rceil+1$.** So S35861 needs $w(C)\ge2^{\lfloor C\rfloor-1}-1$, not only the $w(C)\ge2C-1$ of the staircase lift quoted in the Description (that one is also correct: lift each term of an optimal decomposition with $r=2C-1$ new directions avoiding $\Lambda_1$; only the top piece meets $\Lambda_1$). With [[S34583]] ($q=8$, $1+\rho(8)\le11$): $W_m$ has $\frac{11}8m+O(1)$ terms and no low$_6$ term.

Fixes for S35861: Description: replace "$w(C)\ge2C-1$ is needed" by "$w(C)\ge\max(2C-1,\,2^{\lfloor C\rfloor-1}-1)$ is needed (staircase lift; block web R3)"; add "implies $\rho(\mu)/\mu\to\infty$, hence [[S34345]]; refuted by a yes to [[S34586]]"; `related` += S34342, S34343, S34345, S34580, S34583, S34586. Statement unchanged.

### S35862 (face reduction and log cap): Correct with fixes

Checked line by line against 03 §1.3, Theorem 1.4.
- $\langle1|_i\delta_{n,2}=W_{n-1}$; after merging, $T^{(i)}$ is a decomposition with $\le|T|\le2C(n-1)$ terms ($n\ge2$). A low$_w$ term of $T^{(i)}$ is the restriction of some $s\in T$ (choose one preimage; distinct merged terms have distinct preimages) with $A_s\cap\{x_i=1\}$ of dimension $\le w$, so $d_s\le w+1$, and containing $e_i+e_j$.
- Weight-2 count: a $d$-flat projects bijectively onto $d$ pivot coordinates; weight-2 points go injectively to points of weight $\le2$; so $|A_s\cap\Lambda_2|\le1+d+\binom d2\le\frac{w^2+3w+4}2\le\frac{(w+2)^2}2$ for $d\le w+1$; each weight-2 point names two vertices, so $s$ serves at most $(w+2)^2$ faces. Double counting gives $\beta n(n-1)\le(w+2)^2|T|$. Correct.
- (a): for fixed $C$, $(\beta,w)$ from WS$(2C)$ are constants, so $\chi(D^n_2)\le Cn$ fails for $n>1+C(w+2)^2/\beta$. Correct. (b) dichotomy and exponent $1/(1+a+2b)$: correct. (c): $2+2m\lceil\log_2m\rceil\le(2\lceil\log_2m\rceil+3)m$ and the giant terms have dimension $m-1>w$; at $m=2$ the single merged term $\mathbf 1_{\mathrm{Odd}_2}$ has dimension $1>w=0$, so (c) holds for all $m\ge2$. (d): correct (the cleaners avoid $\Lambda_1$, so none is proportional to a sieve term).
- The proof is complete in the file; PROVED stands.

Fixes (none changes the truth of the statement; all sharpen or correct the readings):
1. (c) is far from sharp. By R1 the threshold $2\lceil\log_2m\rceil+3$ can be $\lceil\log_2m\rceil+1$; by R3 the polynomial hypothesis of the Reading already fails at every **fixed** large $C$ (WS$(C,\beta,c_0C^b)$ is false once $\lceil\log_2(c_0C^b+2)\rceil+1\le C$), not only at $C\approx2\log_2m$. Card text "WS can hold at most up to $C\approx2\log_2m$" should read "WS$(C,\beta,w)$ needs $w\ge2^{\lfloor C\rfloor-1}-1$ (R3) and fails outright for $C\ge\lceil\log_2m\rceil+1$ (R1)".
2. The cap reading survives and gets a cleaner proof: with $w(2K)\ge2^{2K-1}-1$, (b) can exclude $|T|=Kn$ only when $n-1>K(w+2)^2/\beta\ge K4^{2K-1}/\beta\ge2^{4K-3}$ (as $\beta\le2K$), i.e. $K<\frac14(\log_2n+3)$, so the best bound the face route through WS can certify is $\chi(D^n_2)\ge(\frac14+o(1))\,n\log_2n$, never $n^{1+\epsilon}$. "Caps at $cn\log n$" is correct.
3. Add clause or Description line: S35861 implies $\rho(\mu)/\mu\to\infty$ and [[S34345]] (R2); a yes to [[S34586]] refutes S35861. The route "faces plus WS" to $\chi/n\to\infty$ therefore needs the single-hull cleaning number to be superlinear, against the ledger's small values on the line $2\mu-6$.
4. `uses` lists S35860, not yet in the ledger; replace by [[S34343]] (or S36060 if adopted). `related` += S34342, S34345, S34586.

### S35863 (QJ): Correct as a question, with fixes; closely tied to S34345

Well-posed ($\chi_{\neg1}$ = least number of stabilizer states with supports disjoint from $\Lambda_1$ spanning a combination equal to $J_m$). Bounds: $\chi(J_m)\ge\lceil m/2\rceil-2$ from $\chi(W_m)\le2+\chi(J_m)$, correct; upper $2\alpha(m)$, correct. Not a duplicate of [[S34345]] (different target, superlinear versus $2\mu+\omega(1)$, support-only cleaners), but:

**R4 (PROVED). QJ implies [[S34345]].** On odd $x$, $\frac12(1+\phi_{K_m})=[|x|\equiv1\,(4)]$, so $J_m=\frac12(\mathbf 1_{\mathrm{Odd}\setminus\Lambda_1}+\phi_{K_m}\mathbf 1_{\mathrm{Odd}\setminus\Lambda_1})$ and $\chi_{\neg1}(J_m)\le\rho'(m,\emptyset)+\rho'(m,K_m)\le2\rho(m)$, using $\rho'\le\rho$ and the phase-freeness $\rho(m,G)=\rho(m,\emptyset)$ ([[S34580]]). So QJ gives $\rho(m)/m\to\infty$. Also $\chi_{\neg1}(J_m)\le2\rho(m)\le4m-12$ for $4\le m\le8$ ([[S34583]]).

Fixes: Description: the flat version ($\alpha(m)$, the bound $\alpha\ge m-2$, binary splitting) is [[S34343]](b),(d),(e), cite it; add R4; `related` += S34342, S34343, S34345, S34580, S34583, S34586. The sentence "a no ... closes the face route" is correct for the route through S35861.

### S35863 (QJ)

### S35864 (collapse to S1125): Correct with fixes

Checked.
- $D_\theta\Rightarrow D^\exists_\theta$: an optimal decomposition has $|T|=\chi\le4\chi$. $D^\exists_\theta$ with [[S35502]](b): $\frac{n^2-1}8\le\sum(d_s+1)\le|T|^{2-\theta}\le(4\chi)^{2-\theta}$, so $\chi\ge c\,n^{2/(2-\theta)}$. Correct.
- $L^\exists_\theta$: [[S35502]](a) applies directly to the even-projected set $T'$ ($|T'|\le|T|$, $\delta_{n,2}$ vanishes on $E^{(2)}$, $Y=\Lambda_2$); $x\mapsto x(\log_2(1+B/x)+5)$ is increasing ($\log_2(1+t)+5-\frac{t}{(1+t)\ln2}>0$), so $\binom n2\le8|T|(|T|^{1-\theta}+5)$. The detour through the sieved set ($16|T|(\cdot+6)$) is harmless. Correct.
- Converse: $d_s\le n$, $B/|T|<2^n$, $n\le\chi^{1/(1+\epsilon)}\le|T|^{1/(1+\epsilon)}$, and $1-\theta>\frac1{1+\epsilon}$ iff $\theta<\frac\epsilon{1+\epsilon}$. Correct. So $\exists\theta\,D_\theta\iff$ S1125 $\iff\exists\theta\,L_\theta$, likewise for the existential forms.
- Padding at layer 2: $(\ell-\ell')\cdot x$ constant on Even forces $\ell-\ell'\in\{0,\mathbf 1\}$, excluded by $\ell_1=\ell'_1=0$; $\ell_2=0$ keeps the halves non-proportional (complement of $\mathrm{Even}\cap\{x_1=0\}$ is $\{0,\mathbf 1,e_1,\mathbf 1+e_1\}$). Correct, and valid for all $n\ge3$.

Fixes.
1. Title and 03 §1.1/§2.3 overclaim: "every average-dimension or total-junk form" is proved only for the four forms $D_\theta,D^\exists_\theta,L_\theta,L^\exists_\theta$. Max-dimension or fixed-fraction forms are not covered (some universal ones are simply false by padding). Title should name the four forms.
2. The forward direction is the Reading already printed in [[S35502]] ("$|T|\le Cn$ forces average dimension $\ge\frac n{8C}-2$"; "average junk $2^{n^{1-\theta}}$ forces $|T|\ge cn^{1+\theta}$"); the converse is trivial. The card is a restatement record, not a new obstruction; priority normal is right.
3. 03 §1.1 says the padded terms have junk $|E^{(2)}|\ge2^{n-3}$ "for $n\ge8$": false at $n=8$ ($|E^{(2)}_8|=\binom86=28<32$); true for $n\ge9$ ($|E^{(2)}_9|=84$, $|E^{(2)}_{10}|=211$). Not in the card statement.
4. `uses` should include [[S35650]] (the padding argument is copied from it) or move it from `related`.

### S35865 (layer-2 block splitting): Correct with fixes

*Identity, checked case by case* ($z=(x,y)$): $y=0$: both sides $\mathbf 1_{E_a}(x)$ ($W_b(0)=0$, $R=0$). $x=0$: symmetric. $x,y\ne0$ even: weight $\ge4$, so $[\,\cdot\in E^{(2)}]=[\,\cdot\in M^{(2)}]=R$. Both odd: weight $\ge4$ unless $|x|=|y|=1$, where LHS $=0$ and RHS $=R-W_aW_b=1-1$. Mixed parity: odd weight, all terms $0$. Correct.

*Rank of $R_{a,b}$*: $(\mathrm{Even}_a\setminus0)\times\mathrm{Even}_b$ and $(\mathrm{Even}_a\setminus0)\times\{0\}$ are each $a-1$ staircase flats, $\mathrm{Odd}_a\times\mathrm{Odd}_b$ one flat, all in $\mathrm{Even}_{a+b}$; on even $x$, $\frac12(1-i^{|x|})=[|x|\equiv2\,(4)]$. So $\le2(2a-1)=4a-2$ states. Correct; by symmetry $4\min(a,b)-2$.

Fixes.
1. The identity is [[S0320]]'s exact identity $\delta_{a+b,2}=\delta_{a,2}\otimes|0\rangle+|0\rangle\otimes\delta_{b,2}+W_a\otimes W_b$ minus the trivial one $\mathbf 1_{M_{a+b}}-\mathbf 1_{M_a}\otimes|0\rangle-|0\rangle\otimes\mathbf 1_{M_b}=R_{a,b}$. The "Hence" inequality is weaker than what [[S0320]] gives at once: $\chi(\mathbf 1_{E_{a+b}})\le\chi(\mathbf 1_{E_a})+\chi(\mathbf 1_{E_b})+\gamma(a,b)+6$ (use $|\chi(D^n_2)-\chi(\mathbf 1_{E^{(2)}_n})|\le2$ three times). Say so. 03 §1.6(c) ("the only splitting identity ... that does not lose more than $O(a+b)$") is misleading for the same reason: S0320 loses nothing.
2. "The blocking constraint is exactly the negation of S0338": the logic is right but stated backwards and empty. A sub-quadratic split web exists iff $\gamma(m,m)=o(m^2)$ iff (S35540(a)) $\chi(J_m^{\otimes2})=o(m^2)$ iff not-S0338; but by the definition of $c^*_2$ and [[S0320]] ($c^{**}/4\le c^*\le c^{**}/2$) this holds for every family of decompositions, web or not. What blocks is S0338 itself; "tensor sub-multiplicativity" is what would *enable* the web. Rephrase as "the split web reduces to $\gamma(a,b)$, which is S0320; no constraint beyond S0338 is isolated".
3. Remark "layer-1 webs multiply" ($O(ab\log a\log b)$): correct, but it is an upper bound for one construction, not a statement about $\chi(J_a\otimes J_b)$.

### S35865 (layer-two block splitting)

### S35866 (full-dimensional webs): Correct, but a duplicate of S4103(3)(b); do not adopt

Checked: after even projection every term is supported on $\mathrm{Even}_n$ or on a proper subflat of it; off the partial supports $\Phi=\sum_{T_f}c_ss$ equals $\delta_{n,2}$, so $\mathrm{supp}\,\Phi\subseteq\Lambda_2\cup\bigcup_{T_p}A_s$; restrictions of stabilizer states to $\mathrm{Even}_n\cong\mathbb F_2^{n-1}$ pulled back affinely are $\mathbb Z_4$-quadratic phases, so [[S2303]](2) gives $|\mathrm{supp}\,\Phi|\ge2^{n-1}/\mathcal B(K)$. The corollary: $12\sqrt{K\log_2 2K}\ge n-1-\log_2\binom n2\ge n-2\log_2n$; squaring is harmless (for small $n$ the right side is $<1\le K\log_22K$). NORM-BASED label correct.

Duplicate: this is the refereed [[S4103]](3)(b) with $A=\mathrm{Even}_n$, $d=n-1$, $k=2$, $s_A=K$ (S4103 has the union $|\bigcup(A\cap A_{l'})|$ where S35866 has the weaker sum $\sum2^{d_s}$), and the $T_p=\emptyset$ clause is the last sentence of S4103(3)(b) ($s_A=\Omega_k((d-k\log_2d)^2/\log d)$); see also [[S2882]](1), [[S4103]](1) and round 53 [[S35660]](i). The 03 Reading "two full terms and $O(m\log m)$ partial terms of total size $2^{m-2}$" is off: the partial terms of S35860 have total size $2(2^{m-1}-m)$ before the vanishing pairs are dropped, and at least $|E^{(1)}_m|\approx2^{m-2}$ after.

### S35867 ($\chi(D^n_2)/n\to\infty$): Correct as a conjecture; no duplicate found

Searched INDEX rows S0300-S0389 and every row from S32800 to the end (S35212), and the S1125, S0338, S32866 cards: no card states $\chi(D^n_2)/n\to\infty$ (S32866 is $\chi-\frac n2\to\infty$, S32867 is R2, S1125 is $n^{1+\epsilon}$; the S1125 Description does not mention it). The Description's implications (S1125 and S0338 imply it, it implies S32867 and S32866) are immediate. Fine as stated. It is the brief's middle rung, so it is a target card, not a reduction.

### Section 1.6 small facts

(a) **Extended Hamming cosets: Correct** for $n=2^r$, $r\ge2$. The parity-check columns are $(1,v)$, $v\in\mathbb F_2^r$; cosets in $\mathrm{Even}_n$ are indexed by syndromes $(0,s)$, $2^r=n$ of them; $s=0$ is $C$ (distance 4, no weight-2 point); for $s\ne0$ the weight-2 points are the perfect matching $\{i,j\}$ with $v_i+v_j=s$; $(n-1)\cdot\frac n2=\binom n2$ checks. Rank of a matching vector of $n/2$ edges is exactly $\lceil n/4\rceil$: upper bound by pairing edges into 2-point flats; lower bound without the round-53 citation: restrict to the linear subspace $\{x_a=x_b\text{ on every edge}\}$ and pull back, which sends the matching vector to $W_{n/2}$ and stabilizer states to stabilizer states or $0$, so [[S0030]] gives $\lceil n/4\rceil$. Terms inside one coset contribute only to that coset, so the cost is exactly $(n-1)\lceil n/4\rceil$. The translation identity $s(x+w)=\mu(-1)^{\lambda\cdot x}s(x)$ for $w\in L$ is correct ($i^{\ell(x\oplus w)}=i^{\ell(x)}i^{\ell(w)}(-1)^{\ell(x)\ell(w)}$).

(b) **S34880(i) at layer 2: Correct** with one caveat. $R_B$ of another block's sieve pair vanishes because $|B\cap B'|\le1$ leaves weights $\le1\notin M^{(2)}$; $R_B$ of the left side is $\delta_{|B|,2}$; so the cleaners active on $B$ span $-\mathbf 1_{E^{(2)}_{|B|}}$, and double counting gives the bound; $\chi(\mathbf 1_E)\ge\chi(D)-2$. Caveat: the Steiner form "$\ge\frac cK\frac{n^2}{q^2}\chi(D^q_2)$" needs $q\ge6$ ($E^{(2)}_q=\emptyset$ for $q\le5$, where Steiner sieve pairs give junk-free decompositions with $2\binom n2/\binom q2$ terms and no cleaners); $c=\frac13$ works for $q\ge6$. The one-block remark is right and consistent with the S34880 correction.

(c) see S35865 fix 1. (d) trivial, correct.

### PROVED labels in 03

- §1.1 (S35864): full proof in the file (with S35502 and the copied padding of S35650). Stands.
- §1.2 (S35860): full proof in the file. Stands, except "exactly two" at $m\le2$.
- §1.3 (S35862): full proof of (a)-(d) in the file. The *last clause of (c)* ("the face route proves at most $cn\log n$") is a statement about a method; it is argued correctly (and R3 gives a cleaner argument), but it is a Reading, not a theorem: keep it out of the card Statement, as the card already does.
- §1.4 (S35865): full proof. Stands. The "blocking constraint" sentence is a Reading (see fix 2).
- §1.5 (S35866): one-line proof from S35660(i)/S2303(2); complete given those. Stands (duplicate).
- §1.6(a): the lower bound cites "round 53 line 02 Lemma 1.2", which I did not check; the restriction argument above proves it, so PROVED stands with that argument. §1.6(b): re-derived, stands with the caveat $q\ge6$. §1.6(c): the exponent arithmetic of round 53 line 02 §1.9(d) ("now $\approx3.2$") is cited, not proved; label it cited. §1.6(d): trivial.
- No item needs to be downgraded to SKETCH.

## 2 Fixes

1. S35860: (c) needs $m\ge3$ for "exactly two"; Description: $|E^{(1)}_m|=2^{m-2}(1+o(1))$, not $2^{m-3}$; (a) is [[S34343]](d) (cite, do not re-card); the efficient web is the one-giant-term form (R1). Replacement card: `cards-09/S36060-layer-one-giant-web-corrected.md`.
2. S35861: Description: $w(C)\ge\max(2C-1,2^{\lfloor C\rfloor-1}-1)$ (R3); S35861 implies $\rho(\mu)/\mu\to\infty$ and [[S34345]], and a yes to [[S34586]] refutes it at $C=2$ (R2); `related` += S34342, S34343, S34345, S34580, S34583, S34586.
3. S35862: threshold in (c) can be $\lceil\log_2m\rceil+1$ (R1); the polynomial form fails at fixed large $C$ (R3); cap $(\frac14+o(1))n\log_2n$; add R2; `uses` S35860 -> S34343 (or S36060).
4. S35863: cite [[S34343]] for the flat version; add R4 (QJ implies S34345; $\chi_{\neg1}(J_m)\le2\rho(m)$, $\le4m-12$ for $4\le m\le8$); `related` as in fix 2.
5. S35864: title names the four forms only; forward direction is S35502's Reading; 03 §1.1 junk bound false at $n=8$; S35650 into `uses`.
6. S35865: say the identity is S0320's identity minus the $M$-identity and that S0320 gives the sharper $+6$; bound $4\min(a,b)-2$; rephrase the "blocking constraint" sentence (it is S0338 itself and holds for every family); same fix to 03 §1.6(c).
7. S35866: duplicate of [[S4103]](3)(b) (and S2882(1), S35660(i)); do not adopt; fix the "total size $2^{m-2}$" remark.
8. S35867: none.
9. 03 §1.6(b): Steiner form needs $q\ge6$.

## Hand-back

Referee 09 of line 03, file `attacks/round54-second-layer/09-referee-03.md`. Pure reasoning, no Bash. One corrected card: `attacks/round54-second-layer/cards-09/S36060-layer-one-giant-web-corrected.md` (ids S36061-S36089 unused).
1. S35860: Correct with fixes. Sieve identity and partition checked, hand checks at m = 3, 4, 5 pass (2, 2, 4 terms). (c) "exactly two" is false for m <= 2 (the sieve terms merge). Junk is about 2^(m-2) points, not 2^(m-3). (a) duplicates refereed S34343(d) (same recursion and partition). The sieve web is the average of two one-giant-term webs W_m = phi_G - (unit-avoiding flats), G empty or K_m, with 1 + alpha(m) terms each (R1). Use S36060.
2. S35862: Correct; the proof is complete. Fixes: the (c) threshold can be ceil(log2 m) + 1. Block webs (R3) show W-stability at excess C needs w >= 2^(floor C - 1) - 1, so the polynomial form already fails at every fixed large C. The cap stands: the face route certifies at most (1/4 + o(1)) n log2 n.
3. S35861: well-posed, not a duplicate, and implies S32869 and S32865. New link (R2): it implies rho(mu)/mu -> infinity, hence ledger conjecture S34345, and a yes to S34586 (rho <= 2 mu - 6, the known small values) refutes it at C = 2. Fix the Description (w(C) bound, related cards).
4. S35863 (QJ): well-posed, not a duplicate. R4: QJ implies S34345, via chi_not1(J_m) <= 2 rho(m) (S34580). The flat version is S34343(b),(d),(e).
5. S35864: Correct with fixes. The proof only covers the four named forms (the title says "every form"). The forward direction is the Reading already in S35502. The 03 §1.1 bound |E2| >= 2^(n-3) is false at n = 8 (28 < 32).
6. S35865: identity verified case by case, and the 4a - 2 bound holds (it can be 4 min(a,b) - 2). The identity is S0320's exact identity minus a trivial M-identity, and S0320 gives the sharper +6 directly. The "blocking constraint = not S0338" claim is stated backwards and empty: it holds for every decomposition family, by the definition of c*_2 and S0320.
7. S35866: Correct (NORM-BASED), but a duplicate of refereed S4103(3)(b) at A = Even_n, k = 2, including the all-full clause. Do not adopt.
8. S35867: no duplicate in INDEX (rows S0300-S0389, S32800 to the end) or in the S1125/S32866 cards. Fine as stated.
9. §1.6: (a) correct, with the lower bound re-proved by restricting to {x_a = x_b} and applying S0030. (b) correct for q >= 6. (c) misleading (S0320 loses nothing).
10. No PROVED label needs downgrading. The n log n cap and the round-53 exponent arithmetic (§1.6(c)) are Readings or citations, not theorems.
