# Line 70 (round 52): referee of line 63 (the window charge $\rho(\mu)$)

Status: DONE. Every proved claim of line 63 checks (S34580–S34584, the straddler condition); all explicit families for $\rho(6)\le6$, $\rho(7)\le8$, $\rho(8)\le10$, $\rho(9)\le13$ verified as partitions. One unproved assertion: "doubling and merges do not continue the line $2\mu-6$ past $8$" (S34583, S34586); fixed by S34790 ($\rho(7)\ge6$, proved here) and S34791 (one-step floor $2\mu-6$). S34585 ($\rho(6)=6$) not settled; one profile excluded. Wording fixes only otherwise.

Object: `63-window-charge-rho.md`, cards `cards-63/` S34580–S34586. Fix cards: `cards-70/`, ids S34790–S34819.

## 0 Inputs read

- Brief `00-brief.md`; line 63 in full; its cards S34580–S34586.
- Line 55 Sections 1.3–1.5; cards S34342–S34345; referee 61 in full; S34520.
- Cards S33564 (Lemma J), S33890 (junk parity), `ledger/TEMPLATE.md`. Lines 31, 42 and referees 36, 50 enter only through these two cards, whose statements are all that line 63 uses; I did not re-read them.

All checks by hand, independent of the author's text. No 2-adic, NORM-BASED or computational arguments. Notation as in line 63.

## 1 Verdicts

### 1.1 S34583 (small values)

Verdict: **Correct** (every bound in the Statement). The Description's last sentence, "doubling and merges do not continue the line $2\mu-6$ past $8$", is true at $\mu=9$ only with $\rho(7)\ge6$, which the file does not prove; I prove it (S34790, Section 1.1.3). Fix in 1.1.4.

#### 1.1.1 The upper-bound families, written out

Phase-free target $\mathbf 1_{J_\mu}$ (S34580, checked in 1.2). Doubling with $[\mu]=L\sqcup R$ uses the four pieces $O_L\times(E_R\setminus0)$, $J_L\times0$, $(E_L\setminus0)\times O_R$, $0\times J_R$, chains $\{\lambda_1=1\},\{\lambda_1=0,\lambda_2=1\},\dots$ on $E_R\setminus0$ and $E_L\setminus0$, coefficient $1$ on every flat. Each family below is a *partition* of $J_\mu$ into unit-avoiding flats inside $O_\mu$, so $\sum_B\mathbf 1_B=\mathbf 1_{J_\mu}$ exactly.

- $\mu=6$, $L=123$, $R=456$ (six flats). $\{\pi_{123}=1,\ y_4=1,\ \pi_{56}=1\}$ ($8$ points, type $(3,2,1)$ with parts $123|56|4$); $\{\pi_{123}=1,\ y_4=0,\ y_5=y_6=1\}$ ($4$ points: $156,256,356,12356$); the two mirror flats $\{y_1=1,\ \pi_{23}=1,\ \pi_{456}=1\}$ ($8$, type $456|23|1$) and $\{y_1=0,\ y_2=y_3=1,\ \pi_{456}=1\}$ ($4$: $234,235,236,23456$); $\{123\}$; $\{456\}$. Sizes $8+4+8+4+1+1=26=|J_6|$. Every point has both halves nonzero (weight $\ge1+2$) or is $123$, $456$: no units, all odd. Disjointness: the four big flats are separated by (parity of $y_L$, parity of $y_R$, $y_4$ or $y_1$). Union: an odd $y$ with $y_L$ odd, $y_R\ne0$ even has $y_R\in\{110,101\}$ ($y_4=1$) or $y_R=011$; symmetrically for $y_R$ odd; $y_R=0$ forces $y_L=111$, $y_L=0$ forces $y_R=111$. So $\rho(6)\le6$.
- $\mu=7$, $L=123$, $R=4567$ (eight flats): $O_L\times(E_R\setminus0)$ split by $y_4=1$ ($16$ points), $y_4=0,y_5=1$ ($8$), $y_4=y_5=0$, $y_R=0011$ ($4$); $(E_L\setminus0)\times O_R$ split by $y_1=1$ ($16$), $y_L=011$ ($8$); the point $\{1110000\}$ for $J_3\times0$; $0\times J_4$ by the two lines $\{0001110,0001101\}$, $\{0001011,0000111\}$. Sizes $28+24+1+4=57=|J_7|=35+21+1$. So $\rho(7)\le8$.
- $\mu=8$, $L=R$ of size $4$ (ten flats): $3$ chain flats on each side ($8\cdot7+7\cdot8=112$ points) and two lines on each side for $J_4\times0$, $0\times J_4$ ($8$). $112+8=120=|J_8|=56+56+8$. So $\rho(8)\le10$.
- $\mu=9$, $|L|=4$, $|R|=5$ (thirteen flats): $4$ chain flats for $O_L\times(E_R\setminus0)$ ($8\cdot15=120$), $3$ for $(E_L\setminus0)\times O_R$ ($7\cdot16=112$), two lines for $J_4\times0$ ($4$), and the four flats of S34343(c) (checked vector by vector by referee 61) for $0\times J_5$ ($11$). $247=|J_9|=84+126+36+1$. So $\rho(9)\le13$.

In every piece: products of flats are flats; a product $O_L\times F$ or $F'\times O_R$ with $0\notin F,F'$ has both halves nonzero, so it avoids units and lies in $O_\mu$; embedded optimal families keep unit-avoidance. The sizes add up to $|J_\mu|$ and the pieces are disjoint by the parity of the halves, so the families partition $J_\mu$. Other splits at $\mu=9$ give $14$ ($3+6$), $15$ ($2+7$), $17$ ($1+8$) with the known values. Arithmetic: $2\mu-6=2,4,6,8,10$ at $\mu=4,\dots,8$, so $\rho(\mu)\le2\mu-6$ there, equality at $4,5$; $\rho(9)\le13=2\cdot9-5$.

#### 1.1.2 $\rho(6)\ge5$ (Proposition 1.4), re-derived

Families of size $\le3$ are excluded by S34582(a) itself ($|\mathcal C|\ge4+4-s(a)\ge8-|\mathcal C|$). With $4$ cleaners (all coefficients nonzero, else $\le3$): $f(a)+s(a)\ge\rho(5)=4=|\mathcal C|$ gives $t(a)=0$, and $t(a)+s(a)\ge4$ gives $f(a)=0$; so no cleaner has a constant coordinate. All $26$ points of $J_6$ must be covered (target $1$); unit-avoiding flats in $O_6$ have $\le8$ points (codimension $\ge2$, S34581), and sizes are powers of $2$, so $\le2$ flats of size $8$ cover $\le24$: at least three have $8$ points. These are 3-partition flats; a part of size $1$ is a constant-$1$ coordinate, so the type is $(2,2,2)$. For $\bar a=\mathbf 1+e_a$ and a part $P\not\ni a$, $\pi_P(\bar a)=|P|=0$: no $(2,2,2)$ flat contains a $\bar a$. If the fourth flat also has $8$ points no $\bar a$ is covered; otherwise it contains all six $\bar a$, hence their odd sum $\bar1+\dots+\bar5=\mathbf 1+e_{12345}=e_6$. **Correct.**

#### 1.1.3 New: $\rho(7)\ge6$ (PROVED, fix card S34790)

**Proposition.** $\rho(7)\ge6$.

Proof. $\rho(7)\ge\rho(6)\ge5$; suppose $\mathcal C$ has $5$ cleaners in $O_7$, all coefficients nonzero. S34582(a) with $\rho(6)\ge5$: $f(a)+s(a)\ge5$ and $t(a)+s(a)\ge5$ with $t+f+s=5$, so $t=f=0$: no cleaner has a constant coordinate, i.e. $\mathrm{supp}\,V_B=[7]$ for every support $B$. $J_7$ has $35$ points of weight $3$, $21$ of weight $5$ ($\mathbf 1+e_a+e_b$, one per pair $ab$), and $\mathbf 1$; all must be covered.
- *Big flats.* A $16$-point support is a 3-partition flat with all parts $\ge2$ (no constant coordinate): type $(3,2,2)$, parts $X,Y,Z$, $|X|=3$. It contains $\mathbf 1+e_a+e_b$ iff $|X\cap ab|$ is even and $|Y\cap ab|=|Z\cap ab|=1$: exactly $4$ weight-5 points. It misses $\mathbf 1$ ($\pi_Y(\mathbf 1)=0$). The other supports have $\le8$ points; $2\cdot16+3\cdot8=56<57$, so at least three supports are $(3,2,2)$ flats.
- *A support $B\ni\mathbf 1$ of size $\le8$ holds $\le3$ weight-5 points.* $B=\mathbf 1+V$ with $V$ linear, even, $\dim V\le3$, $\mathrm{supp}\,V=[7]$; $\mathbf 1+e_a+e_b\in B$ iff the edge $ab$ lies in $V$. Let $\Gamma$ be the graph of edges in $V$, with nontrivial components of sizes $n_1,\dots,n_c$; $\mathrm{span}(\Gamma)$ is the set of vectors with even intersection with each component inside their union, of dimension $\sum(n_i-1)$, and its edges are all pairs inside components. If $\dim\mathrm{span}(\Gamma)=3$ then $\mathrm{span}(\Gamma)=V$, so the components cover $[7]$ with $\sum(n_i-1)=3$, i.e. $c=4$ components of size $\ge2$ on $7$ vertices: impossible. So $\sum(n_i-1)\le2$ and $\Gamma$ has $\le3$ edges.
- *A support $B\not\ni\mathbf 1$ of size $\le8$ holds $\le5$ weight-5 points.* Trivial for $|B|\le4$. For $|B|=8$ put $A=\mathbf 1+B$, an affine 3-flat in $E_7$ with $0\notin A$, direction $V$, and $W=V\sqcup A$ (linear, $\dim4$, $\mathrm{supp}\,W=[7]$). Let $\Gamma$ be the edges in $A$ and $H=\mathrm{span}(\Gamma)\subseteq W$. If $\dim H\le3$, $H$ has $\le6$ edges, with $6$ only for $H=E_K$, $|K|=4$; but all six edges of $K$ cannot lie in $A$ (for $ab,ac\in A$, $ab+ac=bc\in V$, and $V\cap A=\emptyset$). If $\dim H=4$ then $H=W$, so the components of $\Gamma$ cover $[7]$ with $\sum(n_i-1)=4$: $c=3$, sizes $(3,2,2)$, and $H$ has $3+1+1=5$ edges.
- *Count.* $\mathbf 1$ lies in some support of size $\le8$. With $k\ge3$ supports of type $(3,2,2)$ and $5-k$ others, of which at least one contains $\mathbf 1$: the weight-5 points covered are $\le4k+3+5(4-k)=23-k\le20<21$ for $k=3$ (and $\le4k+3\le19$ for $k=4$, while $k=5$ misses $\mathbf 1$). Contradiction. $\square$

The argument is the method of Proposition 1.4 one step up (no constant coordinates, then the top layers), with the face cost $\rho(6)\ge5$ as the only input from line 63.

#### 1.1.4 What "doubling and merges do not continue the line" proves (fix; card S34791)

The file's argument (Section 1.4) is arithmetic on $f(\nu)=2\nu-6$: if the inputs were on the line, one doubling lands at $(2\mu-6)+(\mu-8)$. That is correct, but the true values are not known to be on the line, and the cards (S34583, S34586) state it as a fact about the constructions. What is true (PROVED here):

**Lemma (one-step floor).** (i) A doubling step at $\mu=\nu_1+\nu_2$ applied to any families gives at least $\rho(\nu_1)+\rho(\nu_2)+\mu-2\ge2\mu-6$ cleaners. (ii) A merge step S34582(b) applied to any family $\mathcal C$ at $\mu-1$ gives $|\mathcal C|+s(a)+1\ge\rho(\mu-2)+\mu-2\ge2\mu-6$ cleaners. Equality in the second inequality needs $\rho(\nu_i)=\nu_i-2$ for both parts in (i) (so $\nu_i\ge2$), and $\rho(\mu-2)=\mu-4$ in (ii).

Proof. (i) The step uses $\ge\rho(\nu_i)$ cleaners on each $J$-piece plus $\mu-2$ chain flats; $\rho(\nu)\ge\nu-2$ for $\nu\ge2$ (S34343(b)) and $\rho(1)=0=1-1$. (ii) S34582(a) at $\mu-1$: $s(a)\ge\rho(\mu-2)+\mu-3-|\mathcal C|$; then $\rho(\mu-2)\ge\mu-4$. $\square$

Since $\rho(\nu)\ge\nu-1$ at $\nu=5,6,7$ (S34343(c), Proposition 1.4, S34790) and at $\nu=1$, at $\mu=9$ every split gives $\ge13$: $(4,5)$: $2+4+7$; $(3,6)$: $1+5+7$; $(2,7)$: $\rho(7)+7\ge13$; $(1,8)$: $\rho(8)+7\ge\rho(7)+7\ge13$; merge from $8$: $\rho(7)+7\ge13$. **Without S34790 the cards' claim at $\mu=9$ is unproved** ($\rho(7)=5$ would give $\rho(9)\le12$ by the $(2,7)$ doubling). For $\mu\ge10$ the claim needs $\rho(\nu)\ge\nu-1$ for $8\le\nu\le\mu-2$, which is open: only $\rho(8)\ge\rho(7)\ge6=8-2$ is known. So the precise reading is: one doubling or merge step never goes below $2\mu-6$, it reaches the line only from inputs on Lemma J's floor $\nu-2$, and at $\mu=9$ it gives $\ge13$.

Text fixes (Descriptions, editable at merge). S34583, last sentence: replace "doubling and merges do not continue the line $2\mu-6$ past $8$" by "one doubling or merge step never goes below $2\mu-6$ and gives $\ge13$ at $\mu=9$ ([[S34791]], using [[S34790]])". S34586: replace "The two known constructions do not continue the line … once the previous increment is $\le2$ and $\mu\ge6$" by the same, and "needing a family not built from doublings or merges" by "needing a family not built by one doubling or merge step from smaller families". The file's consequence (i) of Section 1.3 is correct as stated (it assumes $\Delta(\mu)\le2$); its gloss "a construction with $\rho(\mu)\le2\mu+O(1)$ cannot be built by one-coordinate merges" is not proved: by (ii) a merge output of size $\le2\mu+c$ needs $\rho(\mu-2)\le(\mu-2)+c+4$, which is not excluded. What is proved is weaker and still useful: merge outputs of size $\le2\mu+c$ for infinitely many $\mu$ presuppose $\rho(\nu)\le\nu+c+4$ for infinitely many $\nu$, a much stronger refutation of [[S34345]]. Read: "merges cannot be the source of a refutation of [[S34345]]".

### 1.2 S34580 (phase-free) and S34581 (unit-avoiding flats)

**S34580.** Verdict: **Correct.** One wording remark, no fix card.
- $CZ_G|y\rangle=(-1)^{\sum_{jk\in G}y_jy_k}|y\rangle=(-1)^{e_G(y)}|y\rangle$. It is a Clifford unitary, so it maps stabilizer states to stabilizer states; it is diagonal, so it keeps supports, hence direction spaces, hence the cleaner conditions of [[S34342]] (support avoids $P_\mu$, no weight-1 direction). It is an involution, so the map on cleaners is a bijection, and it is linear, so $\mathbf 1_{J_\mu}=\sum c_\tau\tau$ iff $\phi_G\mathbf 1_{J_\mu}=\sum c_\tau CZ_G\tau$. So $\rho(\mu,G)=\rho(\mu,\emptyset)$, and min, max over $G$ coincide.
- The extension (multiply by $i^{\ell}(-1)^q$): $i^{\ell}\cdot i^{\ell'}=i^{\ell\oplus\ell'}(-1)^{\ell\ell'}$ with $\ell\ell'$ quadratic, so the product of a stabilizer state with such a phase is a stabilizer state on the same support. Correct. Consequences (S34343(c) and S34345 "for every $G$" automatic; S34343(d) for $\rho$ itself): correct.
- Wording: the card's Statement drops the clause "and direction space with no weight-1 vector" of [[S34342]]. Harmless: multiplying each state by $\mathbf 1_{O_\mu}$ (the projection of line 55, Section 1.3) gives $0$ or a stabilizer state on $A\cap O_\mu$ with even directions, so the two minima agree. The Description could say so in one clause.

**S34581.** Verdict: **Correct.** Two wording remarks, no fix card.
- (a) $B=p+V\subseteq O_\mu$ forces $V\subseteq E_\mu$, so $\mathbf 1\in V^\perp$; $U=\{S\in V^\perp:\langle S,p\rangle=0\}$ is the kernel of a nonzero functional on $V^\perp$ (nonzero at $\mathbf 1$), so $V^\perp=U\sqcup(U+\mathbf 1)$, $\mathbf 1\notin U$, and $B=\{y:\langle S,y\rangle=\langle S,p\rangle\ \forall S\in V^\perp\}=\{y\in O_\mu:y\perp U\}$. $\dim B=\mu-\dim V^\perp$, so $\operatorname{codim}_{O_\mu}B=\dim V^\perp-1=\dim U$. Conversely, for any subspace $U\not\ni\mathbf 1$ the system $y\perp U$, $\langle\mathbf 1,y\rangle=1$ is consistent (inconsistent iff $\mathbf 1\in U$), so $B_U$ is a nonempty flat. $e_j\in B_U$ iff $S_j=0$ for all $S\in U$: unit-avoiding iff full support. Checked.
- (b) $\dim U\le1$ with full support forces $U=\{0,\mathbf 1\}$, excluded. $\dim U=2$: the labels lie in $\mathbb F_2^2\setminus0$; if they span and miss one nonzero value, a functional is $1$ on both used values, so $\mathbf 1\in U$ (empty $B_U$); so all three classes are nonempty, and $(\pi_X+\pi_Z)\alpha+(\pi_Y+\pi_Z)\beta=0$ with $\pi_X+\pi_Y+\pi_Z=1$ gives $\pi_X=\pi_Y=\pi_Z=1$. Conversely $U=\{0,X\cup Z,Y\cup Z,X\cup Y\}$ for nonempty parts has full support and no $[\mu]$. Checked. This is referee 61's side fact (i).
- (c) The character sum over $U$ and $\chi_{X\cup Z}=\chi_{\mathbf 1}\chi_Y=-\chi_Y$ on $O_\mu$: checked.
- Wording 1 (Description): the labelling form needs the labels to span $\mathbb F_2^c$ (else $\operatorname{codim}<c$) and no functional equal to $1$ on all labels (else the set is empty). "Equivalently" holds for nonempty sets with spanning labels.
- Wording 2 (Description): "the 3-partition flats … are the maximal cleaner supports" holds for *size*, not for inclusion. Example: at $\mu=7$ the labelling $w:[7]\to\mathbb F_2^3\setminus0$, a bijection, gives the $8$ odd codewords of the Hamming code (seven of weight $3$, and $\mathbf 1$), a unit-avoiding flat of codimension $3$ in no 3-partition flat (a codimension-2 flat containing it needs a nonzero $k\in\mathbb F_2^3$ that is no label). Read "the largest cleaner supports".

### 1.3 S34582 (face–slice inequalities)

Verdict: **Correct** ((a), (b), (c), consequences (i), (ii), both examples). One tacit WLOG to state; the gloss after (i) is not proved (1.1.4).

(a) Face: restriction to $\Phi_a=\{y\in O_\mu:y_a=0\}\cong O_{\mu-1}$ sends $\mathbf 1_{J_\mu}$ to $\mathbf 1_{J_{\mu-1}}$ and each cleaner to $0$ or a cleaner; the nonzero ones are the $f(a)+s(a)$ meeting $\Phi_a$. Slice: apply [[S33564]] to $\psi=\mathbf 1_{O_\mu}-\sum c_\tau\tau=\mathbf 1_{P_\mu}$ with $F=T_a$ (an affine subspace of dimension $\mu-2$), $x_0=e_a$ ($T_a\cap P_\mu=\{e_a\}$), $s_0=\mathbf 1_{O_\mu}$ the only term covering $e_a$, $A_{s_0}\cap F=T_a$. The lemma needs all coefficients nonzero and the terms distinct: drop zero-coefficient cleaners and merge proportional ones (no cleaner is proportional to $\mathbf 1_{O_\mu}$, which covers units); this only lowers $t,f,s$, so the inequalities for the original family follow. Then $\ge\mu-2$ cleaners meet $T_a$: $t(a)+s(a)\ge\mu-2$. Adding: $|\mathcal C|=(t+s)+(f+s)-s\ge\mu-2+\rho(\mu-1)-s(a)$. Checked. (The WLOG that cleaners lie in $O_\mu$ is needed for the trichotomy $t,f,s$; it is in the card's hypothesis.)

(b) Checked step by step. $\pi(y)=y|_{[\mu]}+y_ue_a$ is linear and onto, $|\pi(y)|\equiv|y|$, $\pi(e_j)=e_j$, $\pi(e_u)=e_a$, and $|\pi(y)|=|y|-2$ exactly when $y_a=y_u=1$. $F=\{y_a=y_u=1\}\cap O_{\mu+1}$ is the 3-partition flat $\{a\}|\{u\}|[\mu]\setminus a$ (needs $\mu\ge2$), inside $J_{\mu+1}$. The identity $\mathbf 1_{J_{\mu+1}}=\mathbf 1_N(\mathbf 1_{J_\mu}\circ\pi)+\mathbf 1_F$ holds on $F$, on $N$ ($|\pi(y)|=|y|$) and on $E_{\mu+1}$. Pullbacks $\tau\circ\pi$ are stabilizer states on $\pi^{-1}(B_\tau)\subseteq O_{\mu+1}$ ((F1)); a unit $y$ has $\pi(y)$ a unit, not in $B_\tau$, so $\pi^{-1}(B_\tau)$ avoids units (that is all that is needed; points $e_a+e_u+e_j$ also map to units and are likewise excluded). In $T_a$: $y_a+y_u=1$ misses $F$. In $\Phi_a$: $y_a=y_u$, and $\mathbf 1_N=\mathbf 1_{\{y_u=0\}}$ there. Straddlers: $\mathbf 1_N=\mathbf 1_{\{y_u=0\}}+\mathbf 1_{\{y_u=1,y_a=0\}}$ on $O_{\mu+1}$, two restrictions to flats. Count $t+f+2s+1$. Correct.

(c), (i), (ii): direct from (a), (b) with $|\mathcal C|=\rho(\mu)$. (i) also holds for non-optimal input: by 1.1.4(ii) a merge step from any family gives increment $\ge\mu-1-\Delta(\mu)$ over $\rho(\mu)$, which is $\ge3$ when $\Delta(\mu)\le2$ and $\mu\ge6$.

Examples: at $\mu=5$, coordinate $5$: $B_1=\{123,124,125,12345\}$ straddles; $B_2$ and $\{345\}$ lie in $T_5$; $\{134,234\}$ lies in $\Phi_5$; $s(5)=1=3+\rho(4)-\rho(5)$, and (b) gives $\rho(6)\le6$. At $\mu=4$, coordinate $1$: $\{1110,1101\}\subseteq T_1$, $\{1011,0111\}$ straddles; $\rho(5)\le4$. Checked.

### 1.4 S34584, S34585, S34586

**S34584 (Lemma 1.5, Proposition 1.6).** Verdict: **Correct.** Two unstated steps, both immediate; no fix card.

Lemma 1.5. (a) S34582(a) with $|\mathcal C|=5$, $\rho(5)=4$: $t(d),f(d)\le1$, $s(d)\ge3$, i.e. the $C_1$'s are pairwise disjoint and so are the $C_0$'s; $8+4\cdot4=24<26$. (All coefficients are nonzero, else Proposition 1.4.) (b) Re-derived: odd sums of $\{\bar a:a\in A\}$ are $\mathbf 1+e_S$, $S\subseteq A$, $|S|$ odd, and $|S|=5$ is a unit; $|A|=4$ spans $\{y_e=y_f=1\}$ (all $8$ points: $y_A$ odd of weight $1$ or $3$); $|A|=3$ spans $Q_A$ (zero sum, weights $5,5,5,3$); the three 3-partition types at $\mu=6$ hold $4$, $2$ (the $2$-part), $0$ points $\bar a$, since $\bar a\in B_{XYZ}$ iff $|P|-[a\in P]$ is odd for all parts $P$. For $W=\{a,b\}$: $C_0=\emptyset$, $C_1=[6]\setminus\mathrm{supp}\,V$; the 2-flats are $Q_A$, or have a unit, or are $\{\bar a,\bar b,aef,bef\}$ with $V=\langle e_a+e_b,e_c+e_d\rangle$, $C_1=\{e,f\}$; the $8$-point ones are $(3,2,1)$ with $C_1$ the $1$-part. Checked. (c) A private point pins $c_\tau\tau$ to $\mu_4$-values on its support ([[S33890]]), so multiplicities are $\equiv\mathbf 1_{J_6}$ pointwise; $\#\{y\in J_6:y_i=0\}=|J_5|=11$; a flat of $\ge4$ points meets $\{y_i=0\}$ in an even number of points. Checked.

Proposition 1.6, re-derived. Two $(4,1,1)$ flats have disjoint $C_1=X^c$, so WLOG $\{y_5=y_6=1\}$, $\{y_1=y_2=1\}$, meeting in $\{\bar3,\bar4\}$; the other three have $C_1\subseteq\{3,4\}$. A further support $B\ni\bar3$ has $3\in W(B)$, so $3\notin C_1(B)$, $C_1(B)\subseteq\{4\}$, $C_0(B)\subseteq\{3\}$. $|W|=4$ or $3$ is excluded as in the file. $|W|=2$: $C_1=\{4\}$, so $B$ is $(3,2,1)$ with $1$-part $\{4\}$ and $2$-part $\{3,b\}$, $b\in\{1,2,5,6\}$. $W=\{3\}$: every $v\in V\setminus0$ is of weight $2$ avoiding $3$ or of weight $4$ through $3$, and $\mathrm{supp}\,V\supseteq\{1,2,5,6\}$; $\dim V=1$ fails, $\dim V=2$ gives exactly $V=\langle e_x+e_w,e_3+e_x+e_y+e_z\rangle$, $B=\{\bar3,4yz,34w,34x\}$ (computed: $\bar3+e_x+e_w=\{4,y,z\}$ etc.). *Unstated step 1:* $\dim V=3$ is excluded because $8$-point flats have $|W|\in\{0,2,4\}$. *Unstated step 2:* exactly one further support contains $\bar3$ (two would both have $C_1=\{4\}$), likewise for $\bar4$ with $C_1=\{3\}$, so $B_3\ne B_4$. The fifth support has $\le2$ points by (c); a point is excluded ($p_i=0$ for all $i$), so it is a line with direction $\mathbf 1$, $\{T,T^c\}$, $|T|=3$. Weight-3 points outside $B_1\cup B_2$: $20-4-4=12$. A $(3,2,1)$ choice of $B_3$ holds $34x$ ($3$ points) and $4bx$ with $x$ not the partner of $b$ ($2$ points): $5$; the 2-flat choice holds $\le3$; $B_3\cap B_4\supseteq\{34x:x\notin\{b,b'\}\}$ ($\ge2$ points) in the $(3,2,1)$–$(3,2,1)$ case. Totals $\le10,10,8<12$. Checked.

**S34585 ($\rho(6)=6$).** Verdict on the card: **well posed, correctly OPEN**; the reduction stated in the file (left: private-point families with $\le1$ flat of type $(4,1,1)$, and families with a cleaner lacking a private point) is accurate. I did **not** settle it. What I add (PROVED, not carded; all for a $5$-family at $\mu=6$):
- *No private point.* If $\tau_1$ has none, $B_1\subseteq B_2\cup\dots\cup B_5$, so four unit-avoiding flats cover $J_6$; $8+8+4+4<26$, so at least three of $B_2,\dots,B_5$ are 3-partition flats.
- *All private points: size profiles.* Let $k$ be the number of supports with $\le2$ points. By Lemma 1.5(c), for each $i$ an odd number of them have an odd count of points with $y_i=0$ (a point $\{p\}$: $p_i=0$; a line with direction $v$: $v_i=1$). $k\ge3$ leaves $\le16+6<26$. $k=1$: the small support has odd count at every $i$, so it is the line $\{T,T^c\}$, $|T|=3$; profiles $(8,8,8,8,2)$, $(8,8,8,4,2)$, $(8,8,4,4,2)$. $k=2$: three $8$-point supports and, at each $i$, exactly one small support odd: two points $\{T\},\{T^c\}$, or two lines with $v_1+v_2=\mathbf 1$ (a point and a line would need $v=p$, odd). Profiles $(8,8,8,1,1)$, $(8,8,8,2,2)$.
- *Profile $(8,8,8,1,1)$ is impossible.* Incidences total $26$, so all multiplicities are $1$: a partition of $J_6$. The $\bar a$'s are partitioned by the three $8$-point flats: $(4,1,1)+(3,2,1)+(2,2,2)$ or $(3,2,1)^3$. In the first, disjoint $C_1$ forces $X=1234$, $2$-part $56$, $1$-part $z\in X$ (say $1$); the $10$ triples left after $56x$ and $1\{5,6\}\{2,3,4\}$ are $123,124,134,234,235,236,245,246,345,346$, which contain no complementary pair, so $\{T\},\{T^c\}$ cannot be two of them. In the second, the $2$-parts $Y_1,Y_2,Y_3$ partition $[6]$ and $z_i\in Y_{\sigma(i)}$ for a fixed-point-free $\sigma$; if $\sigma$ swaps $i,j$, flats $i$ and $j$ both contain $\{z_i,z_j,x\}$, $x\in Y_k$; if $\sigma$ is a 3-cycle $i\mapsto i+1$, flats $i$ and $i+1$ both contain $\{z_i,z_{i+1},y\}$, $y\in Y_i$. Not a partition either way.
- Left open: profiles $(8,8,8,8,2)$, $(8,8,8,4,2)$, $(8,8,4,4,2)$, $(8,8,8,2,2)$ with private points (signs matter when multiplicities exceed $1$), and the no-private-point case. In all of them $\sum_B(|W(B)|+\#\{\text{triples in }B\})$ is fixed by the profile (an $8$-point flat has $|W|+t_3=8$, a $4$-point flat $4$), so pure counting of weight-3 and weight-5 points cannot close them; the constraints that can are disjoint $C_1$/$C_0$ and the face restrictions, which for $t(d)=1$ are optimal $4$-families for $J_5$.

**S34586 (question $\rho(\mu)\le2\mu-6$ for all $\mu\ge4$).** Verdict: **well posed; the stated consequences are Correct**, with the Description fixes of 1.1.4.
- A yes gives $\rho(\mu)-2\mu\le-6$ for all $\mu$, so it refutes [[S34345]] (which needs $\rho(\mu)-2\mu\to\infty$). Correct. Indeed $\rho(\mu)\le2\mu+C$ for infinitely many $\mu$ already refutes it.
- "Caps the window route at its threshold": with $\rho(\mu)\le2\mu-6$, Corollary 1.3 of line 55 gives at most $1+\rho(\lceil\epsilon n\rceil)\le n-4$ in its first branch for $\epsilon\le\frac12$, and the second branch is $<2(n-1)/(1+2\epsilon)$; so the route of [[S34344]] gives no $h_2(n)\ge n+\omega(1)$. Correct (as referee 61 noted, any $\rho\le2\mu+C$ caps it at $n+C+1$). Wording: "the window lemma cannot give" should read "the route of [[S34344]] cannot give"; the window lemma may still help in other combinations.
- Cases $\mu\le8$ are answered yes by S34583; the first open case is $\mu=9$, $\rho(9)\le12$?, and a no at one $\mu$ proves nothing about [[S34345]]. Correct. With S34791 a yes at $\mu=9$ needs a family that is not one doubling or merge step from smaller families.

### 1.5 The uncarded straddler condition

Verdict: **Correct.** If some optimal family at $\mu$ has a coordinate with $s(a)\le\mu-4$, S34582(a) gives $\Delta(\mu)\ge\rho(\mu)-\rho(\mu-1)\ge\mu-2-s(a)\ge2$; with $s(a)\le\mu-5$, $\Delta(\mu)\ge3$. If the first holds for all $\mu\ge\mu_0$ and the second infinitely often, then $\rho(\mu)-2\mu=\rho(\mu_0)-2\mu_0+\sum_{\nu=\mu_0+1}^{\mu}(\Delta(\nu)-2)\ge\rho(\mu_0)-2\mu_0+\#\{\nu\le\mu:\Delta(\nu)\ge3,\ \nu>\mu_0\}\to\infty$. It is only sufficient, and the author's judgement (not visibly easier; not worth a card) is reasonable: the averaged straddler count is $\frac1\mu\sum_\tau|\mathrm{supp}\,V_\tau|$, about $|\mathcal C|$ when cleaners are big, and the condition asks for a coordinate straddled by fewer than half of about $2\mu$ cleaners.

### 1.6 Other items

- Status line and Hand-back of line 63: accurate, except "doubling and merges both leave this line after $\mu=8$" (1.1.4).
- Section 2, item 4, "it costs $O(1)$ terms, not a slope": a heuristic, should be labelled SKETCH.
- Card `uses`: S34582 lists S34580 (needed only to identify the face family's count with $\rho(\mu-1)$, fine); S34584 lists S33890 (correct, the parity step). No open card in any `uses` list. S34586 has `kind: question`; check that `build.py` accepts it (not checked here, no Bash).

### 1.5 The uncarded straddler condition

(to fill)

## 2 Fix cards

In `cards-70/` (ids S34790–S34791 used, S34792–S34819 unused):
- **S34790** (theorem, proved here): $\rho(7)\ge6$. Needed for the $\mu=9$ claims of S34583/S34586.
- **S34791** (lemma, proved here): one doubling or merge step gives $\ge2\mu-6$ cleaners, equality only from inputs on Lemma J's floor, and $\ge13$ at $\mu=9$. It replaces the unproved "doubling and merges do not continue the line past $8$".

No card of line 63 needs superseding: every fix is to Description text (S34583, S34586, S34580, S34581) or to the file.

## Hand-back

Referee 70 on line 63 (S34580–S34586). All by hand; no 2-adic, NORM-BASED or computational steps.
- **S34583** (small values): **Correct.** All four doubling families written out as partitions of $J_\mu$ into unit-avoiding flats in $O_\mu$ (sizes $26,57,120,247$ check); $\rho(6)\ge5$ re-derived. Fix: "doubling and merges do not continue the line past 8" is unproved as stated; at $\mu=9$ it needs $\rho(7)\ge6$, which I prove (**S34790**); in general see **S34791**.
- **S34580** (phase-free): **Correct.** Card wording drops the weight-1-direction clause; harmless by projection to $O_\mu$.
- **S34581** (unit-avoiding flats): **Correct.** Wording: labelling form needs spanning labels and $\mathbf 1\notin U$; 3-partition flats are the largest, not inclusion-maximal (Hamming flat at $\mu=7$).
- **S34582** (face–slice, merge): **Correct**, (a), (b), (c), (i), (ii), examples. The gloss "a construction with $\rho\le2\mu+O(1)$ cannot be built by merges" is not proved; corrected form in S34791.
- **S34584** (5-families at $\mu=6$, two $(4,1,1)$ excluded): **Correct**; two unstated immediate steps supplied.
- **S34585** ($\rho(6)=6$): **OPEN, not settled.** Added: no-private-point case reduces to a 4-cover of $J_6$ with three 3-partition flats; private-point size profiles classified; profile $(8,8,8,1,1)$ excluded. Left: profiles $(8,8,8,8,2)$, $(8,8,8,4,2)$, $(8,8,4,4,2)$, $(8,8,8,2,2)$ and the no-private-point case.
- **S34586** (question $\rho\le2\mu-6$): **well posed; a yes refutes S34345: Correct.** Wording: "the route of S34344", not "the window lemma"; replace the "constructions do not continue the line" sentence by S34791.
- **Uncarded straddler condition:** **Correct** (telescoping $\Delta(\mu)\ge\mu-2-s(a)$).
- Fix cards: `cards-70/S34790` ($\rho(7)\ge6$), `cards-70/S34791` (one-step floor). File: `attacks/round52-first-rungs/70-referee-63.md`.
