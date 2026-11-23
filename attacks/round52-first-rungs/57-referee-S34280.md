# Referee line 57: S34280 ($P_0(4,b)\ge\lceil b/2\rceil+3$ for $b\ge5$)

Status (2026-11-22, complete): S34280 **Correct with fixes** (Description wording only, no fix card). The proof of $P_0(4,b)\ge\lceil b/2\rceil+3$ for all $b\ge5$ checks step by step. The upper bounds $8$ at $b=7,8$ check. The comparison with S32941 needs one correction ($b=5,6$). The card is conditional on L5 (S34160). Everything was done by hand; `ledger/` is untouched.

## 0 Inputs read

- Brief `00-brief.md`; the card `cards-53/S34280-*.md`; its proof, `53-referee-S34160.md` Section 3.1 (and 2.1, 2.2, which it cites).
- `41-product-milestone.md` Sections 1.3 (Lemma 5 = S33865), 1.4 (Proposition 6 = S33866), 1.5 (Lemma 7 = S33867); cards `cards-41/S33865`, `S33866`.
- `cards-49/S34160` (L5), `S34161`; `49-referee-41.md` Section 4.3 (scope of L5 only, see 1.6).
- `cards-32/S33590` (definition of $P_0$, monotonicity, odd reduction), `S33594`; `cards-06/S32941`.
- `ledger/cards/S0030`, `S0317`, `S0339`.

## 1 Step-by-step check

Notation as in the proof: $B=\lceil b/2\rceil$, $T=\{c_j,u_j,v_j\}$ with $W_4\otimes W_b=\sum_jc_ju_j\otimes v_j$, $u_j$ ($v_j$) stabilizer states on the $4$ ($b$) qubits, $\Lambda$ ($M$) the matrix with columns $u_j$ ($v_j$), $D=\operatorname{diag}(c_j)$. The claim to prove is: no product decomposition has $|T|\le B+2$ when $B\ge3$.

### 1.1 Reduction and the case $|T|\le B+1$

- Odd reduction. $\Pi^-_{Z_L}\otimes\Pi^-_{Z_R}$ fixes $W_4\otimes W_b$ and sends $c_ju_j\otimes v_j$ to $c_j(\Pi^-u_j)\otimes(\Pi^-v_j)$; a Pauli projector maps a stabilizer state to $0$ or to a multiple of a stabilizer state. So the image is a product decomposition with at most $|T|$ terms, all in $\mathcal O_4\otimes\mathcal O_b$. (Source: line 32, Lemma 1 (b); 49, 1.3 notes the citation "S33590 (b)" does not exist as a part label. Cosmetic.) Checked.
- $|T|\le B+1$ is excluded by S33866 (a), whose proof is $b$-independent apart from $\chi(W_b)=B$ and needs $|T|\ge3$ only (49, 1.3). I rechecked it: contracting with $\theta$, $\theta|_H=0$, $\theta(W_4)=1$, gives $\sum_jc_j\theta(u_j)v_j=W_b$, so at most $|T|-B$ factors lie in any hyperplane $H\not\ni W_4$; any subspace of $\mathcal O_4$ missing $W_4$ extends to such an $H$; hence any $|T|-B+1$ factors span a space through $W_4$. At $|T|\le B$ a single stabilizer state would be $\propto W_4$; at $|T|=B+1$ three distinct factors lie in one plane through $W_4$, against S33865. Correct for every $B\ge2$.
- So if $P_0(4,b)\le B+2$, a minimal decomposition has exactly $B+2$ terms, odd-reduced (no term can vanish under the projection, else $B+1$ terms), with all $c_j\ne0$ (else $B+1$ terms). Correct.

### 1.2 Hyperplane counting at $|T|=B+2$

$|T|-B+1=3$ for every $B$: any three of the $u_j$ (any three indices, repeats allowed) span a space through $W_4$. This is the only place where $|T|$ and $B$ meet on the $L$-side, and the offset $|T|-B$ is the same ($=2$) as at $b\in\{5,6\}$. Correct.

### 1.3 General position (needs $|T|\ge5$, i.e. $B\ge3$)

- Repeated factor $u_1\propto u_2$: for each $k\ge3$, $\{1,2,k\}$ spans $\operatorname{span}\{u_1,u_k\}\ni W_4$. $u_k\not\propto u_1$ (else $W_4\in\mathbb Cu_1$). So $\operatorname{span}\{u_1,u_k\}=\operatorname{span}\{u_1,W_4\}$, a plane through $W_4$, which by S33865 holds only one state besides $u_1$; all $u_k$, $k\ge3$, are proportional to it, and the triple $\{3,4,5\}$ spans a line, which must contain $W_4$. Contradiction. This needs three indices besides $1,2$, i.e. $|T|\ge5$; for $B\ge4$ there are more, which only helps.
- Pairwise non-proportional and dependent triple: the span is exactly $2$-dimensional, contains $W_4$ (1.2), and holds three non-proportional stabilizer states, against S33865.
- So all $B+2$ factors are pairwise non-proportional and any three are linearly independent. Correct.

Sanity check of the hypothesis $B\ge3$: at $b=3,4$ ($B=2$) one has $|T|=B+2=4$, the repeated-factor step has no third index, and indeed $P_0(4,3)=P_0(4,4)=4=B+2$ (S33594, pair products). So the bound $B+3$ is false at $b\le4$ and the restriction $b\ge5$ is exactly the $|T|\ge5$ requirement. Consistent.

### 1.4 Sylvester and $\operatorname{rank}M\ge B$

- $\Lambda DM^{\mathsf T}=W_4W_b^{\mathsf T}$ has rank $1$. Sylvester for the product of a $16\times|T|$ and a $|T|\times2^b$ matrix: $\operatorname{rank}\Lambda+\operatorname{rank}(DM^{\mathsf T})-|T|\le1$, and $\operatorname{rank}(DM^{\mathsf T})=\operatorname{rank}M$ because all $c_j\ne0$. So $\operatorname{rank}\Lambda+\operatorname{rank}M\le B+3$. Correct.
- $W_b\in\operatorname{span}\{v_j\}$: apply $\eta\otimes\mathbb 1$ with $\eta(W_4)=1$. A basis of $\operatorname{span}\{v_j\}$ drawn from the $v_j$ has $\operatorname{rank}M$ stabilizer states and spans $W_b$, so $\operatorname{rank}M\ge\chi(W_b)=B$ (S0030, valid for every $n\ge1$). Correct.
- Hence $\operatorname{rank}\Lambda\le3$; with 1.3 (three independent factors), $\operatorname{rank}\Lambda=3$. So $V:=\operatorname{span}\{u_j\}\subseteq\mathcal O_4$ is $3$-dimensional, any three $u_j$ span $V$, and $W_4\in V$ by 1.2. Correct. (By-product: $\operatorname{rank}M=B$ exactly. Not used.)

### 1.5 Application of L5 (S34160)

- L5 is a statement about $4$ qubits only: no $3$-dimensional $V\subseteq\mathcal O_4$ through $W_4$ holds five stabilizer states any three of which are independent. Neither its statement nor its proof (41, 1.5 = S33867; 49, 4.3) mentions $b$, $B$ or the $R$-side. I checked the statement in 49, 4.3 and the reduction S33867 in 41, 1.5: the hypotheses used are exactly "$V$ $3$-dimensional, $W_4\in V\subseteq\mathcal O_4$, five states in general position".
- For $B\ge3$ the configuration of 1.4 has $B+2\ge5$ states; any five of them are in general position in $V$. L5 applies. Line 53's scoping fix to L5 (the "$V_l$ rule" holds for the five chosen states) is harmless here: the proof of L5 is run on the chosen five.
- Conclusion: no decomposition with $|T|=B+2$; with 1.1, $P_0(4,b)\ge B+3$ for all $b\ge5$. Correct.

### 1.6 Where $b$ enters, and why nothing else changes

| step | input | dependence on $b$ |
|---|---|---|
| odd reduction | Pauli projectors | none |
| $\lvert T\rvert\ge B+2$ | S33866 (a), S33865 | $\chi(W_b)=B$ only |
| any three span $W_4$ | contraction by $\theta$ | offset $\lvert T\rvert-B+1=3$ |
| general position | S33865 | needs $\lvert T\rvert\ge5\iff B\ge3$ |
| $\operatorname{rank}\Lambda\le3$ | Sylvester, $\chi(W_b)=B$ | offset $\lvert T\rvert+1-B=3$ |
| contradiction | L5 | none (five of $B+2$ states) |

The two offsets are $B$-free, which is the whole point: the proof of S33866 (b) at $b\in\{5,6\}$ used $B=3$ only through $|T|=5=B+2$ and $\operatorname{rank}M\ge3=B$. The extension is a literal re-reading. I found no hidden use of $b\in\{5,6\}$; in particular S33866 (b)'s extra sentence "the $v_j$ span a $3$-dimensional space" becomes "$B$-dimensional" and is not needed.

### 1.7 Adversarial attempts

- Could a large $B$ let the decomposition escape through repeated $L$-factors with grouped rows of higher rank (S33860)? No: 1.3 forbids repeats for every $|T|=B+2$, whatever the $R$-factors are.
- Could the extra $R$-dimension ($\operatorname{rank}M$ up to $B+2$) relax $\operatorname{rank}\Lambda$? No: Sylvester caps the sum, and $\operatorname{rank}M\ge B$ is forced; larger $\operatorname{rank}M$ only lowers the cap on $\operatorname{rank}\Lambda$, which is then $<3$, contradicting 1.3 directly.
- Is "product" the same as "rank-$1$ reduced state" (the $P_0$ of S33590)? Yes: a stabilizer state that is a product across the cut is $u\otimes v$ with $u,v$ stabilizer states. Both readings give the same $P_0$.
- The method at $|T|=B+3$: offsets become $4$ (any four factors span $W_4$) and $\operatorname{rank}\Lambda\le4$; L5 does not address this. The card's last bullet is accurate.

Dependencies: S34280 is exactly as sound as S33865 (refereed Correct by 49), S33866 (a) (Correct by 49 and 53), S0030 (refereed) and S34160 (one referee, 53: Correct with wording fixes; card still `referees: []`). I did not re-referee L5's Steps 0–4.

## 2 Upper bounds

$\pi_{ij}=|e_i\rangle+|e_j\rangle$ is, on qubits $i,j$, the Bell-type state $|01\rangle+|10\rangle$ tensored with $|0\rangle$ elsewhere: a stabilizer state (support the affine line $\{e_i,e_j\}$, equal amplitudes). $|e_7\rangle$ is a basis state.
- $W_4=\pi_{12}+\pi_{34}$.
- $W_7=\pi'_{12}+\pi'_{34}+\pi'_{56}+|e'_7\rangle$ and $W_8=\pi'_{12}+\pi'_{34}+\pi'_{56}+\pi'_{78}$ (each $e'_i$ appears once, coefficient $1$).
- Expanding $(\pi_{12}+\pi_{34})\otimes W_b$ gives $2\cdot4=8$ terms $u\otimes v$, each a product of stabilizer states. So $P_0(4,7)\le8$ and $P_0(4,8)\le8$. Checked term by term.

With 1.5 ($B=4$ at $b=7,8$, so $P_0\ge7$): $P_0(4,7),P_0(4,8)\in\{7,8\}$. Correct. In general the same pairing gives $P_0(4,b)\le2B$, so S34280 is tight at $B=3$ (it is S34161) and leaves a gap $B-3$ beyond.

Remark on the Statement's wording: "In particular $P_0(4,7)\in\{7,8\}$" uses the upper bound $8$ as well, which is not a consequence of the lower bound. The proof file contains it, so the Statement is true and complete as a pair; no change needed (and the Statement is immutable anyway).

Is $7$ attainable at $(4,7)$? Not decided by anything I found. Subadditivity gives only $P_0(4,5)+P_0(4,2)=8$, $P_0(4,3)+P_0(4,4)=8$; $P_0(4,b)\le P_0(3,b)+P_0(1,b)$ gives $7+4$. OPEN, and outside the card.

## 3 Comparison with S32941

S32941 (1): a product decomposition of $W_3\otimes\phi$ with $Z_L$-odd terms has $|T|\ge\frac{14}{11}\chi(\phi)$; at $\phi=W_b$ (after odd reduction) $P_0(3,b)\ge\lceil\frac{14}{11}B\rceil$. Monotonicity in $a$ (S33590 (1): $\langle0|$ on one qubit of $W_4$ gives $W_3$) gives $P_0(4,b)\ge\lceil\frac{14}{11}B\rceil$.

Write $\lceil\frac{14}{11}B\rceil=B+\lceil\frac{3B}{11}\rceil$. Then $B+3$ vs this is $3$ vs $\lceil 3B/11\rceil$:
- $\lceil3B/11\rceil\le2$ iff $3B\le22$ iff $B\le7$: S34280 strictly better;
- $\lceil3B/11\rceil=3$ iff $8\le B\le11$: tie;
- $B\ge12$: $3B/11>3$, S32941 strictly better, by $\lceil3B/11\rceil-3$, growing linearly.

| $B$ | $b$ | $\lceil\frac{14}{11}B\rceil$ | $B+3$ |
|---|---|---|---|
| 3 | 5, 6 | 4 | 6 |
| 4 | 7, 8 | 6 | 7 |
| 5 | 9, 10 | 7 | 8 |
| 6 | 11, 12 | 8 | 9 |
| 7 | 13, 14 | 9 | 10 |
| 8–11 | 15–22 | 11, 12, 13, 14 | 11, 12, 13, 14 |
| 12 | 23, 24 | 16 | 15 |

So S34280 is strictly better than S32941 for $b\in\{5,\dots,14\}$, ties for $b\in\{15,\dots,22\}$, and loses from $b=23$ on. It is new (beyond S34161) for $b\in\{7,\dots,14\}$.

Discrepancy with the card. The Description says "It beats the bound ... exactly for $b\in\{7,\dots,14\}$". Literally false at $b=5,6$, where it also beats S32941 ($6>4$). The intended content is "new exactly for $b\in\{7,\dots,14\}$" (at $b=5,6$ it is S34161). Line 53's file (3.1) says it correctly ("new exactly for $b\in\{7,\dots,14\}$ (and gives S34161 at $b=5,6$)"). Description-only fix; see Section 4.

Other lower bounds on $P_0(4,b)$ in the round and the ledger, for completeness (grep of the round directory for $P_0(3,\cdot)$, $P_0(4,\cdot)$, $\lambda_0(3)$, $\lambda_0(4)$, and the product-class cards):
- S0317: $\gamma(4,b)\ge B+1$; S33862 (robust rank): $P_0(4,b)\ge\chi^{(2)}(W_b)\ge B+1$; S33866 (a): $B+2$.
- S33590 (3): $\lambda_0(4)\ge\max(\frac7{11},\frac{24}{41})=\frac7{11}$ per qubit of $b$, i.e. $P_0(4,b)\ge\frac{7}{11}b$, which is $\le\frac{14}{11}B$; no better.
- S33594: exact small cells ($b\le6$) only.
None beats $B+3$ on $b\in\{7,\dots,14\}$. So the novelty claim stands, with the caveat (as in 53) that I searched for these symbols, not every file line by line.

### 3.1 Bearing on S0339 in the product class (PROVED here from cited cards)

$ab/4$ at $a=4$ is $b$, and $B+3\ge b$ iff $b\le7$. With S33594 ($P_0(4,b)$ for $b\le4$: $2,2,4,4$) and S34161 ($6,6$ at $b=5,6$), the product-class form $P_0(4,b)\ge b$ of S0339 holds for every $b\le7$; at $(4,7)$ it is exactly S34280 ($7=ab/4$). The first cell of row $4$ where it is open in the product class is $(4,8)$, where S34280 gives $7<8$ (and S32941 gives $6$). The card's bullets on $(4,7)$ and $(4,8)$ are correct. For $\gamma$ itself nothing changes at $(4,7)$, $(4,8)$; the card's "says nothing about $\gamma(4,b)$" is accurate.

## 4 Verdict

**S34280: Correct with fixes.** The Statement and its proof (53, 3.1, with 2.1 and 2.2) are correct for every $b\ge5$. Every step was rechecked independently (Section 1): odd reduction; S33866 (a) for all $B\ge2$; hyperplane counting with the $B$-free offset $|T|-B+1=3$; general position (needs exactly $|T|\ge5$, i.e. $b\ge5$, and the bound is false at $b=3,4$, so the range is sharp); Sylvester with $\operatorname{rank}M\ge\chi(W_b)=B$, giving the $B$-free cap $\operatorname{rank}\Lambda\le3$; L5, which is $b$-free. Upper bounds $8$ at $b=7,8$ verified term by term (Section 2). $P_0(4,7)\ge7=ab/4$ correct; $(4,8)$ gives $7<8$, correct.

Fixes (Description only; the Statement is right, so no fix card):
- F1 (card S34280, Description, second "Bearing" bullet). Replace "It beats the bound $P_0(4,b)\ge P_0(3,b)\ge\lceil\frac{14}{11}\lceil b/2\rceil\rceil$ from [[S32941]] exactly for $b\in\{7,\dots,14\}$." by "It is strictly larger than the bound $P_0(4,b)\ge P_0(3,b)\ge\lceil\frac{14}{11}\lceil b/2\rceil\rceil$ from [[S32941]] exactly for $b\in\{5,\dots,14\}$, and new beyond [[S34161]] exactly for $b\in\{7,\dots,14\}$." (The tie range $15$–$22$ and loss from $23$ are right.)
- F2 (cosmetic, proof file 53, 3.1 and 2.1). The odd reduction should cite line 32, Lemma 1 (b) (or the Description of S33590), as 49, 1.3 already noted for line 41.

Conditionality. S34280 is exactly as sound as S34160 (L5). L5 has one referee (53, Correct with wording fixes) and `referees: []` on its card; I did not re-referee its Steps 0–4. Suggest: S34280 may take this file as its referee, but the coordinator should promote it to `refereed` only together with (or after) S34160, since a failure of L5 would taint S34280 and S34161 alike.

No other card is affected. Ids S34400–S34429 are unused.

## Hand-back

Referee line 57 on S34280 (proof: 53, 3.1). All by hand; `ledger/` untouched; no fix cards (S34400–S34429 unused).
- Verdict: **Correct with fixes** (Description wording only). The lower bound $P_0(4,b)\ge\lceil b/2\rceil+3$ holds for every $b\ge5$.
- Why it extends: both offsets are $B$-free. Hyperplane counting gives "any $|T|-B+1=3$ factors span $W_4$", and Sylvester with $\operatorname{rank}M\ge\chi(W_b)=B$ gives $\operatorname{rank}\Lambda\le|T|+1-B=3$. General position needs only $|T|\ge5$. L5 is a 4-qubit statement with no $b$ in it. S33866 (a) holds for all $B\ge2$. I found no hidden use of $b\in\{5,6\}$.
- The range is sharp: at $b=3,4$, $P_0(4,b)=4=B+2$ (S33594), so the $|T|\ge5$ step really is needed.
- Upper bounds: $(\pi_{12}+\pi_{34})\otimes W_b$ with $W_7=\pi'_{12}+\pi'_{34}+\pi'_{56}+|e'_7\rangle$ and $W_8=\pi'_{12}+\pi'_{34}+\pi'_{56}+\pi'_{78}$; eight products each, checked. So $P_0(4,7),P_0(4,8)\in\{7,8\}$, and $P_0(4,7)\ge7=ab/4$.
- In the product class, row 4 of S0339 now holds for all $b\le7$; the first open product cell in that row is $(4,8)$. Nothing changes for $\gamma$.
- Against S32941 ($\lceil14B/11\rceil=B+\lceil3B/11\rceil$): S34280 is strictly better for $b\le14$ ($B\le7$), ties for $b=15..22$, and loses from $b=23$. It is new only for $b=7..14$. The other bounds I found (S0317, S33862, S33866 (a), S33590 (3)) do not beat it in that range.
- F1: the card says it "beats S32941 exactly for $b\in\{7..14\}$". It also beats it at $b=5,6$. Reword to "strictly larger exactly for $b\in\{5..14\}$; new beyond S34161 exactly for $b\in\{7..14\}$". F2 (cosmetic): the odd reduction should cite line 32, Lemma 1 (b).
- Caveat: S34280 is only as sound as L5 (S34160). L5 has one referee (53) and its card shows `referees: []`. Promote S34280 together with S34160, not before it.
