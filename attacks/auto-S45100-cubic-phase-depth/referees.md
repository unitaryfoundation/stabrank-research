# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45340

## Referee report on S45340 (fresh context)

Card: `ledger/cards/S45340-Barnes-Wall-depth-of-degree-r-phase-states-is-at-most-max-d-minus-2-ceil-d-over-r.md`
Proof: `attacks/auto-S45100-cubic-phase-depth/README.md#01-depth`
Definition: card S45101 (Barnes–Wall lattice $L_n$)

### 0. Statement as read

$L_n$ is the lattice of S45101: $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2\}$, $(a,w)$ split on the first bit (components with first bit 0 are $a$). Claim: for $r\ge1$ and $\deg_{\mathbb F_2}p\le r$, $\varphi^{j_r(n)}u_p\in L_n$ with $j_r(n)=\max_{0\le d\le n}(d-2\lceil d/r\rceil)$; and $j_2=0$, $j_3=\lfloor n/3\rfloor$, $j_r(n)\le n(1-2/r)$ for $r\ge2$. The definition in the card matches S45101's Statement verbatim.

### 1. Lemma 1 (monomial description)

- Normalisation. $\Lambda_n=2^{n/2}L_n=\{2^{n/2}(a,a+\varphi c)/\sqrt2\}=\{(2^{(n-1)/2}a,\ 2^{(n-1)/2}a+\varphi\,2^{(n-1)/2}c)\}$, and $a,c$ range over $L_{n-1}$ iff $A=2^{(n-1)/2}a$, $C=2^{(n-1)/2}c$ range over $\Lambda_{n-1}$. So $\Lambda_n=\{(A,A+\varphi C):A,C\in\Lambda_{n-1}\}$. Correct.
- Conversion to functions. With $x=(x_1,x')$, the vector $(A,A+\varphi C)$ has value $A(x')$ at $x_1=0$ and $A(x')+\varphi C(x')$ at $x_1=1$, i.e. it is $A(x')+\varphi x_1C(x')$. Correct, and the first bit is the first coordinate, as in S45101.
- Forward inclusion. Substituting the inductive forms of $A,C$ (on coordinates $2,\dots,n$) gives terms $z_{T'}\varphi^{|T'|}x_{T'}$ ($1\notin T$) and $z'_{T'}\varphi^{|T'|+1}x_{T'\cup\{1\}}$ ($1\in T$, $|T|=|T'|+1$). Correct.
- Reverse inclusion. Given $\sum_Tz_T\varphi^{|T|}x_T$, put $A=\sum_{1\notin T}z_T\varphi^{|T|}x_T$ and $C=\sum_{1\in T}z_T\varphi^{|T|-1}x_{T\setminus\{1\}}$; both lie in $\Lambda_{n-1}$ by induction and the sum equals $A+\varphi x_1C$. The proof says only "split by whether $1\in T$", but this is the whole argument. Correct.
- Base $n=0$: $\{z_\emptyset x_\emptyset\}=\mathbb Z[i]=\Lambda_0$. Check $n=1$: $\{z_\emptyset+z_1\varphi x_1\}=\{(z_\emptyset,z_\emptyset+\varphi z_1)\}=\Lambda_1$. Correct.

### 2. Membership test

- The $x_T$ are unitriangular in the subset order against the point indicators: $x_T(1_U)=[T\subseteq U]$. Möbius inversion gives $c_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}f(1_U)$, so the expansion exists and is unique over any commutative ring, in particular over $\mathbb C$.
- If $f\in\Lambda_n$ then $f=\sum z_T\varphi^{|T|}x_T$ and uniqueness forces $c_T=z_T\varphi^{|T|}\in\varphi^{|T|}\mathbb Z[i]$. Conversely, $c_T=\varphi^{|T|}z_T$ with $z_T\in\mathbb Z[i]$ exhibits $f$ in the form of Lemma 1. So membership is coefficientwise. Correct.

### 3. Lemma 2 (product formula, divisibility)

- The algebraic normal form of $p$ is unique; $\deg p\le r$ means every monomial $x_{S_i}$ has $|S_i|\le r$. Since $(-1)^{a\oplus b}=(-1)^a(-1)^b$, $(-1)^{p}=\prod_i(-1)^{x_{S_i}}$, and for $y\in\{0,1\}$, $(-1)^y=1-2y$. Correct.
- Constant term. If $p$ has constant term 1, one $S_i=\emptyset$ and its factor is $1-2x_\emptyset=-1$, the global sign. The formula then stays valid, and so does the divisibility: an index $I$ that contains the empty monomial still has $|T|\le\sum_{i\in I}|S_i|\le r|I|$ (the empty set adds 0 to the sum and 1 to $|I|$). For $T=\emptyset$ the claim is $1\mid c_\emptyset$, trivially true ($c_\emptyset=\pm1$). Degree-1 monomials need nothing special. Harmless.
- Expansion. $x_Sx_{S'}=x_{S\cup S'}$ holds for $\{0,1\}$-valued indicators, so $\prod_i(1-2x_{S_i})=\sum_{I}(-2)^{|I|}x_{\cup_IS_i}$ and by uniqueness $c_T=\sum_{I:\cup_IS_i=T}(-2)^{|I|}\in\mathbb Z$. Correct.
- Divisibility. Each $I$ with union $T$ has $|I|\ge|T|/r$, hence $|I|\ge\lceil|T|/r\rceil$ as $|I|$ is an integer, and each term is divisible by $2^{\lceil|T|/r\rceil}$. Correct (needs $r\ge1$, which the card assumes).
- Check of the constant-term case: $n=2$, $p=1+x_1+x_1x_2$. Formula: $-(1-2x_1)(1-2x_{12})=-1+2x_1-2x_{12}$. Values at $00,10,01,11$: $-1,1,-1,-1$; direct: $p=1,0,1,1$, so $(-1)^p=-1,1,-1,-1$. Agrees, and $c_{12}=-2$ is divisible by $2^{\lceil2/2\rceil}=2$.

### 4. Depth theorem and the values $j_r(n)$

- $\varphi^2=2i$, so $-i\varphi^2=2$. Correct; hence $2^e=(-i)^e\varphi^{2e}\in\varphi^{2e}\mathbb Z[i]$.
- $\varphi^jc_T\in\varphi^{j+2\lceil|T|/r\rceil}\mathbb Z[i]\subseteq\varphi^{|T|}\mathbb Z[i]$ when $j+2\lceil|T|/r\rceil\ge|T|$. Also implicitly needed: $j\ge0$ so that $\varphi^j\in\mathbb Z[i]$; this holds since $d=0$ gives $j_r(n)\ge0$. Since $|T|\le n$, $j=j_r(n)$ meets the condition for all $T$. Correct.
- Then $\varphi^j(-1)^p\in\Lambda_n$, and as a vector $u_p=2^{-n/2}(-1)^p$, so $\varphi^ju_p\in L_n$. The norm $\|\varphi^ju_p\|^2=2^j$ (proof file only, not in the card) is correct.
- $r=2$: $d-2\lceil d/2\rceil\le0$ with equality at $d=0$; $j_2(n)=0$. Correct.
- $r=3$: $d=3m\mapsto m$, $3m+1\mapsto m-1$, $3m+2\mapsto m$. For $n=3m,3m+1,3m+2$ the maximum is $m$ (at $d=3m$, $3m$, $3m+2$), i.e. $\lfloor n/3\rfloor$; also $n=0,1,2$ give $0$. Correct.
- General: $\lceil d/r\rceil\ge d/r$ gives $d-2\lceil d/r\rceil\le d(1-2/r)\le n(1-2/r)$, the last step using $1-2/r\ge0$, i.e. $r\ge2$. The card states $r\ge2$; line 26 and the last bullet of the proof file omit it. It is needed: $j_1(n)=0>-n$. Wording only; the card is right.

### 5. Hand checks

- $n=1$, $p=x_1$ ($r=1$ or any $r$; $j_r(1)=0$). $u_p=(1,-1)/\sqrt2$. In $L_1$: $a=1$, $a+\varphi c=-1$ gives $c=-2/\varphi=-(1-i)=-1+i\in\mathbb Z[i]$. Via the test: $(-1)^{x_1}=1-2x_1$, $c_{\{1\}}=-2=i\varphi^2\in\varphi\mathbb Z[i]$. Agrees.
- $n=3$, $p=x_1x_2x_3$, $j_3(3)=1$. $(-1)^p=1-2x_{123}$, $c_{123}=-2=i\varphi^2$. With $j=0$: $\varphi^2\notin\varphi^3\mathbb Z[i]$ (as $1/\varphi=(1-i)/2\notin\mathbb Z[i]$), so by uniqueness $u_p\notin L_3$. With $j=1$: $\varphi c_{123}\in\varphi^3\mathbb Z[i]$, so $\varphi u_p\in L_3$.
  Direct check through the recursion: $\varphi(-1)^p=(A,A+\varphi C)$ with $A=(\varphi,\varphi,\varphi,\varphi)$, $A+\varphi C=(\varphi,\varphi,\varphi,-\varphi)$, so $C=(0,0,0,-2)$. In $\Lambda_2$: $A=((\varphi,\varphi),(\varphi,\varphi)+\varphi\cdot0)$ with $(\varphi,\varphi)\in\Lambda_1$ ($a=\varphi,c=0$); $C=((0,0),(0,-2))$ needs $C'=(0,-2/\varphi)=(0,-1+i)\in\Lambda_1$: $a=0$, $\varphi c=-1+i$, $c=i$. Yes. Squared norm $|\varphi|^2\|u_p\|^2=2$. The depth is exactly 1, matching S45100.
- $n=6$, $p=x_1x_2x_3+x_4x_5x_6$, $j_3(6)=2$. $(-1)^p=1-2x_{123}-2x_{456}+4x_{[6]}$. $c_{[6]}=4=-\varphi^4$ needs $j+4\ge6$; $c_{123},c_{456}=i\varphi^2$ need $j+2\ge3$. So the exact depth is 2 $=j_3(6)$: the bound is attained here.
- $n=4$, $p=x_1x_2x_3+x_1x_2x_4$, $j_3(4)=1$. $(-1)^p=1-2x_{123}-2x_{124}+4x_{1234}$; $c_{1234}=-\varphi^4\in\varphi^4\mathbb Z[i]$ already at $j=0$, but $c_{123}$ needs $j\ge1$. Exact depth 1 $=j_3(4)$. Consistent.

### 6. Summary

Every step checks: Lemma 1 (normalisation $2^{n/2}$, conversion of $(A,A+\varphi C)$ to $A+\varphi x_1C$, both inclusions), the coefficientwise membership test (Möbius uniqueness), the product formula including the constant term (a global sign, handled by the empty monomial), the divisibility $2^{\lceil|T|/r\rceil}\mid c_T$, the identity $2=-i\varphi^2$, and the values of $j_r$. Hand checks at $n=1,3,4,6$ agree with the theorem, and at $n=3$ and $n=6$ the bound is attained.

Minor wording (no effect on the card): the proof file's line 26 and last bullet state $j_r(n)\le n(1-2/r)$ without $r\ge2$, which is needed and is in the card's Statement; the reverse inclusion in Lemma 1 and $j\ge0$ are left implicit.

Verdict: Correct
Every step of the proof in README.md#01-depth is valid, the constant term is a harmless global sign, and hand checks at n = 1, 3, 4, 6 confirm the statement.

# 04-referee-s45342

## Referee report on S45342

Referee: fresh-context agent, 2026-12-03. Did not write the proof.

### Inputs read

- Card S45342 (Statement and Description) and its proof `README.md#02-consequence`.
- Card S45340 (Statement) and its proof `README.md#01-depth` (not re-refereed; used as given).
- Card S2301 (definition of $\xi=\Lambda_S^2$) and card S2300 (where $\Lambda_S$ appears on unnormalised vectors).
- Card S45100 itself could not be opened: this session had no directory listing, and the generated dossiers and object indexes predate it. BWX is checked against the form given in the referee brief and restated in S45342 and `README.md#02-consequence`: constants $A,C$; every $n$; every nonzero $b\in L_n$; $\xi(b)\le A\|b\|^{2C}$. That $L_n$ there is the Barnes–Wall lattice of S45101 also comes from those restatements, not from the card. The coordinator should compare it with S45100's `## Statement` (one line).

### Check 1: hypothesis BWX as stated in S45100

- The proof applies BWX to one vector, $b=\varphi^{j}u_p$, $j=j_r(n)$, on the same $n$ as $p$.
- It needs $b\in L_n$ and $b\ne0$. Membership is S45340, used for the same $L_n$ (S45101's recursion $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2\}$) and the same $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$. Nonzero is clear: $\|u_p\|=1$ and $\varphi\ne0$.
- $j_r(n)\ge0$ (take $d=0$), so $\varphi^{j}$ is a Gaussian integer power and $b$ makes sense for every $r\ge1$; for $r=1$, $j_1(n)=0$.
- $\|b\|^2=|\varphi|^{2j}\|u_p\|^2=2^{j}$. S45340's Statement gives only membership, but this norm is immediate. Then BWX reads $\xi(b)\le A(2^{j})^{C}=A2^{jC}$.
- So BWX is used exactly in the stated form, with the same $(A,C)$ for all $n$. No uniformity beyond what BWX gives is needed.

### Check 2: homogeneity of the extent, $|\phi|^2 = 2$

- S2301 writes $\xi(|v\rangle)=\Lambda_S(|v\rangle)^2$ and states bounds $\xi(v)\le(\cdot)\|v\|^2$ for arbitrary, not normalised, $v$. S2300(1) does the same ($\xi(v)\le d_1\|v\|^2$ for every $v$ in a code).
- $\Lambda_S$ is the atomic $\ell^1$ norm: the least $\sum|c_j|$ over $v=\sum c_js_j$ with normalised stabilizer states $s_j$ and complex $c_j$. That is the Bravyi et al. extent, extended to all vectors. A decomposition of $v$ scales to one of $\lambda v$ with $\ell^1$ mass multiplied by $|\lambda|$, and back. So $\Lambda_S(\lambda v)=|\lambda|\Lambda_S(v)$ and $\xi(\lambda v)=|\lambda|^2\xi(v)$ for every $\lambda\in\mathbb C$.
- $|\varphi|^2=|1+i|^2=2$, so $\xi(b)=|\varphi^{j}|^2\xi(u_p)=2^{j}\xi(u_p)$. Correct.
- The definition is invariant under the qubit order, so the convention that $(a,w)$ splits on the first qubit does not matter.

### Check 3: main inequality and corollary

**Main inequality.**
- From Checks 1 and 2: $2^{j}\xi(u_p)=\xi(b)\le A2^{jC}$. Dividing by $2^{j}>0$ gives $\xi(u_p)\le A2^{(C-1)j_r(n)}$.
- No sign condition on $C-1$ is used. The step holds for every real $C$.
- It holds for every $n$, every $r\ge1$ and every $p$ of degree at most $r$, as stated, because S45340 covers exactly that range.

**Value $j_3(n)=\lfloor n/3\rfloor$** (rechecked, although S45340 is given).
- $d-2\lceil d/3\rceil$ equals $m$ at $d=3m$, $m-1$ at $d=3m+1$, and $m$ at $d=3m+2$.
- For $n=3m$, $3m+1$ or $3m+2$, the maximum over $0\le d\le n$ is $m=\lfloor n/3\rfloor$.
- The main inequality uses $j_3(n)$ exactly. So the sign of $C-1$ does not matter in this step either.

**Corollary $C\ge1+3\alpha$.**
- Fix the infinite set $N$ of $n$ with $\log_2\xi(u_{p_n})\ge\alpha n-o(n)$. "Cubic" means degree at most 3, which is the case $r=3$ of the main inequality.
- For $n\in N$: $\alpha n-o(n)\le\log_2A+(C-1)\lfloor n/3\rfloor$.
- Divide by $n$ and let $n\to\infty$ in $N$. $\log_2A/n\to0$, $o(n)/n\to0$, and $\lfloor n/3\rfloor/n\to1/3$. So $(C-1)\lfloor n/3\rfloor/n\to(C-1)/3$ whatever the sign of $C-1$.
- Hence $\alpha\le(C-1)/3$, that is $C\ge1+3\alpha$. No assumption $C\ge1$ is needed.
- For $\alpha\le0$ the conclusion is weak but still true as stated.

**Bookkeeping (not a mathematical issue).**
- The card is `kind: theorem` and its Statement assumes the open conjecture S45100. But S45100 is only in `related`, and the card has no `assumes`/`concludes` fields.
- CLAUDE.md asks that an implication between open statements be a reduction card with `assumes`. The conclusion here is not a card, so the rule does not strictly apply.
- Still, `assumes: [S45100]` would keep the ledger graph from treating S45342 as unconditional. The coordinator may want to add it. The title already begins "reduction -".

### Check 4: Description remarks (not part of the Statement)

**CCZ value.**
- $|{\rm CCZ}\rangle={\rm CCZ}|{+}{+}{+}\rangle=u_p$ with $p=x_1x_2x_3$, so it is a cubic phase state.
- $\xi(|{\rm CCZ}\rangle)=16/9$ and extent is multiplicative on tensor products of states of at most 3 qubits. Both facts are from Bravyi, Browne, Calpin, Campbell, Gosset and Howard, "Simulation of quantum circuits by low-rank stabilizer decompositions" (Quantum 2019). I accept both as known published facts. I did not re-derive them here.
- So with $n=3m$, $\xi(u_{p})=(16/9)^m$ exactly, and $\alpha=\frac13\log_2\frac{16}9=\frac13(4-2\log_23)=0.27669\ldots$ for $n\in3\mathbb N$. "Infinitely many $n$" allows this.
- $1+3\alpha=1+\log_2(16/9)=1.8301$. The directly computed bound is the same: $(16/9)^m\le A2^{(C-1)m}$ for all $m$ gives $C-1\ge\log_2(16/9)$.
- "$C\ge1.83$" is correct, as a rounding of $1.8301$.

**Threshold.**
- $\log_2(12/5)=\log_212-\log_25=3.58496-2.32193=1.26303$, so $1+\log_2(12/5)=2.26303$.
- $1+3\alpha>2.26303$ iff $\alpha>0.42101$. "$\alpha>0.421$" and "$C>2.263$" are correct.
- That S42214 gives $C\ge2.263$ "through S45103" rests on S45103 turning BWX$(A,C)$ into rank-extent of degree $C-1$. This is consistent with S42214's title ($S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$). I did not open S45103.

**Question CUBX remark.**
- $\xi(u_p)\le A2^{\beta n}$, $\beta=(C-1)/3$, follows from $\xi(u_p)\le A2^{(C-1)\lfloor n/3\rfloor}$ only when $C\ge1$.
- For $C<1$ one needs $\lfloor n/3\rfloor\ge(n-2)/3$ and $A$ replaced by $A2^{2(1-C)/3}$.
- The point is moot: the CCZ family already forces $C\ge1.83$ under BWX. It is a minor imprecision, not an error.
- The window "$C\in[4,4.2635]$" uses S45103's threshold $C\le4.2635$ ($=1+3.2635$), which I did not check. The arithmetic is consistent with S43105's dossier (extent degree $\le3.2635$).

**Proof-file remarks.** These are in `README.md#02-consequence` only, not on the card.
- The average over quadratic phases of $|E_x(-1)^{p+q}|^2$ is at least $2^{-n}$ by Parseval over the linear part alone. The bound $\xi(u_p)\le2^n$ (squared $\ell^1$ of the computational expansion) is also correct.
- The Liu–Winter "collapse" remark ($\xi=1/F$ for Clifford+CCZ lattice states) was not checked. It is not used.

### Summary

- The proof is three lines and each is correct:
  - membership from S45340;
  - homogeneity of degree 2 of $\xi=\Lambda_S^2$, with $|\varphi|^2=2$;
  - one application of BWX at $\|b\|^2=2^{j}$.
- The corollary follows by a limit along the given infinite set. It is valid for either sign of $C-1$, since $\lfloor n/3\rfloor/n\to1/3$.
- The Description's numbers (1.83, 0.277, 0.421, 2.263) are correct. The CCZ inputs are published facts that I accept.
- Residual caveat: S45100's card was not opened directly (see Inputs). The match of BWX's form rests on the brief and the restatements.

### Verdict

Verdict: Correct — the bound follows from S45340's membership, the degree-2 homogeneity of $\xi=\Lambda_S^2$ with $|1+i|^2=2$, and one use of BWX at $\|b\|^2=2^{j_r(n)}$, and the corollary is a valid limit for either sign of $C-1$.
