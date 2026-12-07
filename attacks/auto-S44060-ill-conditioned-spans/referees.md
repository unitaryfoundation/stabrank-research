# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s47061

## Referee report: S47061

Referee: fresh independent referee (Read/Write/Edit only), 2026-12-07.
Card: `ledger/cards/S47061-the-span-of-S46340-satisfies-SYN-C-for-every-C-at-least-2-through-one-Pauli-split.md`.
Proof: `attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Sections 0 and 1 (Theorem 1).
Inputs checked against: [[S46340]] (refereed; pieces $A_i,B_j,C_j$, vector $u$, item 2), [[S44060]] (wording of (a), (b), (c)), [[S47062]] (Lemma 0 / defect criterion), [[S0001]].

### Setup check

Pieces as in [[S46340]]: $A_i$ ($3\le i\le n$, $n-2$ of them), $B_j$ ($2\le j\le n$, $n-1$), $C_j$ ($3\le j\le n$, $n-2$): $3n-5$ pieces, plus $\psi_{\mathbb F_2^n}$, so $k=3n-4$ states. By least-index case analysis (first $1$ among $x_3,\dots$ for $x_1=x_2=0$; first $1$ among $x_3,\dots$ for $x_1=0,x_2=1$; first $1$ among $x_2,\dots$ for $x_1=1$) the pieces partition $\mathbb F_2^n\setminus E$, $E=\{0,e_1,e_2\}$. Hence $\mathbf 1_E=\mathbf 1-\sum_P\mathbf 1_P\in W$ and $W$ is exactly the space of functions constant on each of the $3n-4$ blocks (pieces and $E$); the block indicators have disjoint supports, so $d=\dim W=3n-4$ and the $k$ states are independent. Correct.

### Item 1: the only stabilizer code containing W is the whole space

For $n\ge3$, $A_n=\{x:x_1=\dots=x_{n-1}=0,\ x_n=1\}=\{e_n\}$, so $|e_n\rangle=\psi_{A_n}\in W$; and $|{+}\rangle^{\otimes n}\propto\mathbf 1\in W$. If $S$ stabilizes a code containing $W$ and $g=\omega Z(a)X(b)\in S$, then $g|e_n\rangle=\pm\omega|e_n+b\rangle$ equals $|e_n\rangle$ only if $b=0$; then $g=\omega Z(a)$ and $g\mathbf 1=\mathbf 1$ at $x=0$ gives $\omega=1$, and then $(-1)^{a\cdot x}=1$ for all $x$ gives $a=0$. So $S=\{I\}$, $D=n$. Correct (the argument needs only these two vectors of $W$, and $n\ge3$ so that $A_n$ exists).

Consequence used in item 5: (b) of degree $C$ holds iff $\xi^n\le(3n-4)^C$.

### Item 2: |B|/lambda^+ >= 2^n/3 for every in-span spanning list

Let $B$ be any list (repeats allowed, not only a basis) of unit stabilizer states in $W$ with $\mathrm{span}B=W$. With $M$ the $2^n\times|B|$ matrix of columns $b$, $G_B=M^*M$ and $S_B=MM^*=\sum_b|b\rangle\langle b|$ have the same nonzero spectrum, and $\mathrm{range}\,S_B=\mathrm{span}B=W$. So $S_B|_W$ is positive definite with least eigenvalue $\lambda^+(G_B)=\min_{u\in W,\|u\|=1}\langle u|S_B|u\rangle$. Taking $u=3^{-1/2}(|0\rangle+|e_1\rangle+|e_2\rangle)\in W$ (it is $3^{-1/2}\mathbf 1_E$):
$$\lambda^+\le\sum_{b\in B}|\langle b|u\rangle|^2\le|B|\max_{s\in W}|\langle s|u\rangle|^2=|B|\cdot3\cdot2^{-n}$$
by [[S46340]](2), whose maximum is over exactly the class of states allowed in $B$. Hence $|B|/\lambda^+\ge2^n/3$. Correct for every spanning list, as claimed.

### Item 3: dimensions 2n-3 and n

$V_+(Z_1)$ = functions supported on $\{x_1=0\}$. Blocks inside $\{x_1=0\}$: all $A_i$, all $C_j$ ($p=2n-4$). Blocks inside $\{x_1=1\}$: all $B_j$ ($q=n-1$). $E$ is cut ($0,e_2$ have $x_1=0$, $e_1$ has $x_1=1$). A function in $W\cap V_\pm$ must vanish on every block meeting the other half, so $p=2n-4$, $q=n-1$, $c=1$. Lemma 0 (kernel of $\frac12(I+g)|_W$ is $W\cap V_-$) gives $\dim\frac12(I+Z_1)W=d-q=2n-3$, $\dim\frac12(I-Z_1)W=d-p=n$.

Direct cross-check: $\frac12(I+Z_1)W$ is spanned by $\mathbf 1_{A_i},\mathbf 1_{C_j},\mathbf 1_{\{0,e_2\}}$ (images of $\mathbf 1_{B_j}$ vanish), $2n-4+1=2n-3$ disjoint supports; $\frac12(I-Z_1)W$ by $\mathbf 1_{B_j},\mathbf 1_{\{e_1\}}$, $n-1+1=n$. Correct. ($\{0,e_2\}$ is the subcube $x_1=x_3=\dots=x_n=0$, so Theorem 1(4) of the proof file is also right.)

### Item 4: Z_1 is a (c)-certificate for every C >= 2

Conditions of [[S44060]](c) with 16 replaced by $C$, $r=1$, $a_1=Z_1$:
- signed abelian, $-I\notin A=\{I,Z_1\}$: yes;
- $P_{\pm}=\frac12(I\pm Z_1)$, pieces of dimension $2n-3<3n-4$ (iff $n>1$) and $n<3n-4$ (iff $n>2$): yes for $n\ge3$;
- $(2n-3)^C+n^C\le(3n-4)^C$: with $a=\frac{2n-3}{3n-4}\le\frac23$ (iff $6n-9\le6n-8$, always) and $b=\frac n{3n-4}\le\frac35$ (iff $n\ge3$), $a^C+b^C\le(2/3)^2+(3/5)^2=\frac49+\frac9{25}=0.804<1$ for every real $C\ge2$.

Also consistent with [[S47062]]: $p,q\ge1$, $c=1$, $d=3n-4\ge5$, so its "$c\le1$, $d\ge3$" clause gives every $C\ge2$. Correct.

### Item 5: thresholds n >= 142 (frames) and n >= 800 (hull)

(a), $C=16$: by item 2 it fails as soon as $2^n/3>(3n-4)^{16}$, i.e. $n>\log_23+16\log_2(3n-4)$. Recomputed:
- $n=142$: $\log_2422=8+\log_2(1.64844)=8.72110$; RHS $=1.58496+139.538=141.12<142$. Fails.
- $n=141$: $\log_2419=8.71081$; RHS $=140.958<141$. Fails already.
- $n=140$: $\log_2416=8.70044$; RHS $=140.79>140$. The argument gives nothing.
- $n-16\log_2(3n-4)$ has derivative $1-48/((3n-4)\ln2)>0$ for $n\ge25$, so failure persists for all larger $n$.

So "(a) fails for every $n\ge142$" is true; the sharp threshold of this argument is $n\ge141$.

(b), $C=16$: by item 1 it fails iff $n\log_2\xi>16\log_2(3n-4)$, $\log_2\xi=\log_2(4-2\sqrt2)=0.228447$. Recomputed:
- $n=800$: $182.76$ vs $16\log_22396=179.62$. Fails.
- $n=785$: $179.33$ vs $16\log_22351=179.19$. Fails.
- $n=784$: $179.10$ vs $16\log_22348=179.16$. Holds.
- $f(n)=0.228447n-16\log_2(3n-4)$ decreases until $3n-4\approx303$ and increases after, with $f(3)<0$; so $f<0$ on $[3,784]$ and $f>0$ for $n\ge785$.

So "(b) fails for every $n\ge800$" is true (sharp threshold $785$); the proof file's extra claim "holds for every $n\le700$" is also true. Its increment bound $48/((3n-4)\ln2)<0.03$ at $n\ge800$ checks ($0.0289$).

### Hand checks n = 3, 4

$n=3$: blocks $A_3=\{001\}$, $B_2=\{110,111\}$, $B_3=\{101\}$, $C_3=\{011\}$, $E=\{000,100,010\}$; $1+2+1+1+3=8$ points, $d=5$. States $|{+}{+}{+}\rangle,|001\rangle,|11{+}\rangle,|101\rangle,|011\rangle$. Item 1: $|001\rangle=|e_3\rangle$ and $|{+}{+}{+}\rangle$ in $W$, hull trivial. Item 2: $|\langle{+}{+}{+}|u\rangle|^2=(3\cdot2^{-3/2}/\sqrt3)^2=3/8$, matching [[S46340]]'s enumeration value $0.375$; bound $|B|/\lambda^+\ge8/3$. Item 3: on $\{x_1=0\}$ the image is constant on $\{001\},\{011\},\{000,010\}$, dim $3=2n-3$; on $\{x_1=1\}$ on $\{110,111\},\{101\},\{100\}$, dim $3=n$; $p=q=2$, $c=1$. Item 4: $3^2+3^2=18\le25$. ((b) holds at $n=3$, so $Z_1$ is not the only certificate there, as the card allows.)

$n=4$: $A_3=\{001*\}$, $A_4=\{0001\}$, $B_2=\{11**\}$, $B_3=\{101*\}$, $B_4=\{1001\}$, $C_3=\{011*\}$, $C_4=\{0101\}$, $E$; $2+1+4+2+1+2+1+3=16$, $d=8$. $Z_1$: $p=4$ ($A_3,A_4,C_3,C_4$), $q=3$ ($B_2,B_3,B_4$), $c=1$, pieces $5$ and $4$; $5^2+4^2=41\le64$. Item 2 bound $16/3$, matching [[S46340]]'s value $3/16$.

### Description and proof sketch

- "only the exceptional block $E$ is cut by $x_1$", defect 1: verified (item 3).
- "Both pieces have orthonormal stabilizer bases inside them": verified (subcube states $\psi_{A_i},\psi_{C_j},\psi_{\{0,e_2\}}$ and $\psi_{B_j},|e_1\rangle$, disjoint supports). "so the induction of [[S44061]] closes in one step" is supported only by a Remark in the proof file; I did not check [[S44061]], which is not in `uses`. It is commentary, not part of the Statement.
- "$Z_l$ for small $l$ (dimensions $d-3$ and $3l-5$)": recounted. For $3\le l\le n$, $q=3$ ($A_l,B_l,C_l$), $p=3(n-l)+1$ (blocks of index $>l$ and $E$), cut $3l-8$; pieces $d-3$, $3l-5$. Correct.
- "$X_1$ (dimensions $2n-2$ and $2n-3$)": recounted. Invariance under $x\mapsto x+e_1$ forces $a_i=\pm b_i$, $c_j=\pm b_2$, $f(E)=\pm b_2$, and for the minus sign $0\leftrightarrow e_1$ forces $f(E)=0$; $p=n-1$, $q=n-2$, pieces $2n-2$, $2n-3$. Correct. "Cheap" is informal; for $C=2$, $n=3$ it is tight ($4^2+3^2=25=5^2$).
- Sketch (1), (2), (5): match the proof. Sketch (3) cites [[S47062]]; the proof uses Lemma 0 of the same file (the first sentence of [[S47062]]), and item 4 is then done by direct ratios rather than by Lemma 2. Either route is valid. [[S47062]] is in `related` but not `uses`.

### Errors or gaps

None. Every item of the Statement holds as written for every $n\ge3$.

### Minor remarks

1. Thresholds in item 5 are true but not sharp: (a) fails already for $n\ge141$, (b) fails exactly for $n\ge785$. No change needed; optionally note it in the Description.
2. The proof sketch cites [[S47062]] for item 3 while `uses` omits it; either add [[S47062]] to `uses` or say "Lemma 0" in the sketch.
3. The Description's remark about [[S44061]] closing in one step rests on a card outside `uses`; harmless as commentary.
4. The proof file ends with a duplicated empty `## Attempts` heading (line 198).

Verdict: Correct with minor remarks

# 03-referee-s47062

## Referee report: S47062 (defect criterion)

Referee: fresh independent agent, 2026-12-07. Read: card S47062 (Statement, Description), card S44060 (wording of (c)), proof file `README.md#01-agent-syn` Section 0 (Lemma 0) and Section 2 (Lemma 2 and its special cases).

### Statement as read

$W$ is any $d$-dimensional subspace, $g$ a signed Pauli $\ne\pm I$, $p=\dim(W\cap V_+(g))$, $q=\dim(W\cap V_-(g))$, $c=d-p-q$. Claims: (i) $\dim\frac12(I+g)W=d-q$, $\dim\frac12(I-g)W=d-p$; (ii) if $p,q\ge1$, $C\ge1$ and $(d-1)^C+(c+1)^C\le d^C$, then $\langle g\rangle$ satisfies (c) of S44060 with $16$ replaced by $C$; (iii) the inequality follows from $c+1\le C^{1/C}(d-1)^{1-1/C}$; (iv) it holds for all $C\ge1$ when $c=0$, and for all $C\ge2$ when $c\le1$, $d\ge3$.

### Checks

1. Dimension formulas. $(I+g)v=0$ iff $gv=-v$, so the kernel of $\frac12(I+g)$ restricted to $W$ is $W\cap V_-(g)$ and rank-nullity gives $d-q$; symmetrically $d-p$. This holds for any linear $g$, so no Hermiticity assumption is needed for (i). Also $W\cap V_+$ and $W\cap V_-$ are independent, so $p+q\le d$ and $c\ge0$. Correct.
2. Pieces below $d$. $p,q\ge1$ gives $x_+=d-q\le d-1$, $x_-=d-p\le d-1$. Correct. (Also $x_+=p+c\ge1$, so neither piece is zero; not needed.)
3. The group $\langle g\rangle$. If $p,q\ge1$ then $g$ has both eigenvalues $+1$ and $-1$, so $g$ cannot carry a phase $\pm i$ (those have eigenvalues $\pm i$); hence $g$ is Hermitian, $g^2=I$, $\langle g\rangle=\{I,g\}$, and $-I\notin\langle g\rangle$ because $g\ne-I$. It is abelian, $r=1$, and $P_{\pm}=\frac12(I\pm g)$ are exactly the $P_\sigma$ of S44060(c). So the hypothesis $p,q\ge1$ by itself rules out the phase issue, whatever "signed" is taken to mean. Correct.
4. Maximisation. $x_++x_-=2d-p-q=d+c$. With $x_-\le d-1$ we get $x_+\ge c+1$, and $x_+\le d-1$; so $x_+\in[c+1,d-1]$. The interval is nonempty because $c=d-p-q\le d-2$; the case $c+1>d-1$ cannot occur under $p,q\ge1$ (the proof file says so correctly). $t\mapsto t^C+(d+c-t)^C$ is convex on this interval for $C\ge1$ (both arguments are $\ge0$), so its maximum is at an endpoint; the two endpoints $(c+1,d-1)$ and $(d-1,c+1)$ give the same value $(d-1)^C+(c+1)^C$. Hence $x_+^C+x_-^C\le d^C$. Correct.
5. Sufficient condition. By the mean value theorem $d^C-(d-1)^C=C\eta^{C-1}$ with $\eta\in(d-1,d)$, which is $\ge C(d-1)^{C-1}$ since $C\ge1$. If $c+1\le C^{1/C}(d-1)^{1-1/C}$ then $(c+1)^C\le C(d-1)^{C-1}\le d^C-(d-1)^C$. Correct for every $d\ge1$ (at $d=1$, $C>1$ the hypothesis is void; at $d=1$, $C=1$ it forces $c=0$ and the inequality $1\le1$ holds). $16^{1/16}=1.1892$. Correct.
6. $c=0$, $C\ge1$. $(d-1)^C+1\le d^C$ by superadditivity of $t^C$ on $t\ge0$ ($a=d-1$, $b=1$). Correct for every $d\ge1$.
7. $c\le1$, $d\ge3$, $C\ge2$. The case $c=0$ is item 6. For $c=1$: $d^C-(d-1)^C\ge C(d-1)^{C-1}\ge C2^{C-1}\ge2^C$, using $d-1\ge2$, $C-1\ge0$, $C\ge2$. Correct. Both hypotheses are needed: $d=2$, $c=1$ gives $1+2^C>2^C$; $d=4$, $c=1$, $C=1.5$ gives $3^{1.5}+2^{1.5}=8.02>8$ (so $C\ge2$ cannot be lowered to $C\ge1$ for $c=1$).

### Hand tests

- $d=3$, $W=\mathrm{span}\{|00\rangle,|11\rangle,|{+}{+}\rangle\}$, $g=Z_1$. Direct check: $W\cap V_+=\mathrm{span}|00\rangle$, $W\cap V_-=\mathrm{span}|11\rangle$, so $p=q=c=1$. $P_+W=\mathrm{span}\{|00\rangle,|0{+}\rangle\}$ and $P_-W=\mathrm{span}\{|11\rangle,|1{+}\rangle\}$, both of dimension $2=d-q=d-p$. Sum $2\cdot2^C\le3^C$ iff $C\ge\log 2/\log1.5=1.71$; the card claims $C\ge2$ ($8\le9$). Consistent. Other $d=3$ case: $(p,q)=(1,2)$, $c=0$, pieces $1,2$: $1+2^C\le3^C$ for $C\ge1$ (equality at $C=1$). Consistent.
- $d=4$. $(p,q)=(1,1)$, $c=2$: pieces $3,3$; true threshold $C\ge\log2/\log(4/3)=2.41$; the sufficient condition $3\le C^{1/C}3^{1-1/C}$ gives $C\ge3$, weaker as it should be, never wrong. $(1,2)$, $c=1$: pieces $2,3$: $13\le16$ at $C=2$. $c=0$: pieces $(3,1)$ or $(2,2)$; $3^C+1\ge2^{C+1}$, so $(3,1)$ is the extreme, as the convexity argument says; both $\le4^C$ for $C\ge1$.

### Description

The proof sketch is accurate: kernel identification, $x+y=d+c$, $x,y\le d-1$, convex maximum at the endpoint $(d-1,c+1)$, and the MVT bound. "A Pauli that leaves $W$ invariant ... has defect $0$" is right ($g$ is diagonalisable on an invariant $W$ with eigenvalues $\pm1$, so $W=(W\cap V_+)\oplus(W\cap V_-)$).

### Errors or gaps

None.

### Minor remarks

1. "Degree $C$" is not defined in the card; S44060 fixes the exponent $16$. The meaning ((c) with $16$ replaced by $C$, $C$ real $\ge1$) is in Section 0 of the proof file; one clause in the Description would make the card self-contained.
2. The card allows any subspace $W$, while SYN_16 and its induction (S44060 Description, S44061) concern spans of stabilizer states. The conditions of (c) are well-defined for any $W$, so the Statement is true as written; it is a certificate *for SYN* only when $W$ is a stabilizer span. No change of Statement is needed.
3. The Description's "For $C=16$ the condition is roughly $c\le1.19\,d^{15/16}$" is the sufficient condition ($c\le1.189(d-1)^{15/16}-1$), not the exact one; "a sufficient condition is" would be more precise.
4. The proof file has two `## Attempts` headings (lines 189 and 198), the second empty. Cosmetic.

Verdict: Correct with minor remarks

# 04-referee-s47063

## Referee report on S47063

Card: `ledger/cards/S47063-...`. Proof: `attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 3 (Proposition 4).

Read: the card, Sections 0, 2 and 3 of the proof file, [[S44060]] (wording of (c)), [[S47062]], [[S41605]], [[S45940]].

Convention. [[S44060]] states (c) only for degree 16. "Type (c) with degree $C$" is read as in Section 0 of the proof file: a signed abelian Pauli group $A=\langle a_1,\dots,a_r\rangle$, $-I\notin A$, with every $x_\sigma=\dim P_\sigma W<d$ and $\sum_\sigma x_\sigma^C\le d^C$. This is the obvious generalisation, and it is monotone in $C$: since $x_\sigma/d<1$, degree $C$ implies degree $C'$ for every $C'\ge C$.

### Item 1: tensor products and Clifford conjugation

Let $W$ live on $n$ qubits, $V$ on $n'$ qubits, $\dim V=e\ge1$. Then $W\otimes V$ is a span of stabilizer states (products of stabilizer states are stabilizer states) of dimension $de$.

- Group. $A\otimes I=\{a\otimes I:a\in A\}$ is a signed abelian Pauli group on $n+n'$ qubits, generated by $a_j\otimes I$. If $a\otimes I=-I_{n+n'}$ then $a=-I_n\in A$, which is excluded. So $-I\notin A\otimes I$.
- Projectors. For the generators $a_j\otimes I$ the syndrome projector is $\prod_j\frac12(I+\sigma_ja_j\otimes I)=P_\sigma\otimes I$.
- Dimensions. $(P_\sigma\otimes I)(W\otimes V)=(P_\sigma W)\otimes V$, of dimension $x_\sigma e$. Since $x_\sigma<d$ and $e\ge1$, $x_\sigma e<de$. And $\sum_\sigma(x_\sigma e)^C=e^C\sum_\sigma x_\sigma^C\le(de)^C$.

Both conditions of (c) hold. Correct. (The card's sketch writes $P_\sigma(W\otimes V)$ for $(P_\sigma\otimes I)(W\otimes V)$; harmless.)

Clifford. $UAU^\dagger$ consists of signed Hermitian Paulis, is abelian, and $UaU^\dagger=-I$ iff $a=-I$, so $-I\notin UAU^\dagger$. With generators $Ua_jU^\dagger$ the syndrome projectors are $UP_\sigma U^\dagger$, and $UP_\sigma U^\dagger(UW)=U(P_\sigma W)$ has dimension $x_\sigma$. $UW$ is a stabilizer span of dimension $d$. Correct.

Encodings $U(W\otimes|0^N\rangle)$ follow by taking $V=\mathbb C|0^N\rangle$ ($e=1$) and then $U$; the card states only the two parts, and the Description's "encodings" is a correct consequence.

### Item 2: maximal abelian groups

A signed abelian Pauli group with $-I\notin A$ has only Hermitian elements (an element $\pm iP$ squares to $-I$), and is contained in a stabilizer group of order $2^n$; maximality makes $|A|=2^n$. Its joint eigenspaces are the lines $\mathbb Cb_\sigma$ of a stabilizer basis. For any generating list, each $P_\sigma$ is either $0$ (inconsistent syndrome, when the list is redundant) or the rank-one projector onto $b_\sigma$.

- $x_\sigma\le\operatorname{rank}P_\sigma\le1<2\le d$: every piece has dimension below $d$. This uses $d\ge2$, which the item assumes.
- For $\sigma\notin\Sigma$: $W\subseteq\mathrm{span}\{b_\tau:\tau\in\Sigma\}$ and $P_\sigma b_\tau=\delta_{\sigma\tau}b_\tau$, so $P_\sigma W=0$.
- Hence $\sum_\sigma x_\sigma^C=\#\{\sigma\in\Sigma:x_\sigma=1\}\le|\Sigma|\le d^C$.

Correct. Nothing about $W$ being a stabilizer span is used.

### Item 3: orthonormal-eigenstate families

As in item 2, $-I\notin A$ forces every element of $A$ to be a Hermitian signed Pauli, so each $o\in O$ has a syndrome $\sigma(o)\in\{\pm1\}^r$ with $a_jo=\sigma_j(o)o$.

Containment. $P_\sigma o=\prod_j\frac{1+\sigma_j\sigma_j(o)}2\,o$, which is $o$ if $\sigma(o)=\sigma$ and $0$ otherwise. So $P_\sigma\,\mathrm{span}\,O=\mathrm{span}\,O_\sigma$ and $P_\sigma W\subseteq\mathrm{span}\,O_\sigma$. Hence $x_\sigma\le y_\sigma:=|O_\sigma|\le d-1<d$. Correct.

Sum of sizes. The $O_\sigma$ partition $O$, so $\sum_\sigma y_\sigma=d+e$. Note $e\ge0$ automatically, since $W\subseteq\mathrm{span}\,O$ and $O$ is orthonormal (so $d+e=\dim\mathrm{span}\,O\ge d$). (The card says "the dimensions sum to at most $d+e$"; precisely, the sizes $y_\sigma$ sum to exactly $d+e$ and the $x_\sigma$ to at most $d+e$.)

Convexity bound. Put $M=d-1$, $S=d+e$. We need $\max\{\sum_\sigma y_\sigma^C: 0\le y_\sigma\le M,\ \sum y_\sigma=S\}\le M^C+(S-M)^C=(d-1)^C+(e+1)^C$.

- Hypothesis forces $e+1\le d-1$. If $d=1$ every class must be empty while $|O|=1+e\ge1$, so the hypothesis is vacuous. If $d\ge2$ then $(d-1)^C>0$, so $(e+1)^C<d^C$, i.e. $e+1<d$, i.e. $e+1\le d-1$ for integers. So $M<S\le2M$.
- Vertices. $\sum y^C$ is convex, so its maximum over the polytope $\{0\le y\le M,\sum y=S\}$ is at a vertex, and a vertex has at most one coordinate strictly inside $(0,M)$. With $M<S\le2M$ a vertex is, up to order, $(M,S-M,0,\dots)$ (if $S=2M$, $(M,M,0,\dots)$, the same thing). Its value is $(d-1)^C+(e+1)^C$. This needs at least two classes, which the polytope has: one class alone would hold $d+e>d-1$ states.
- Empty classes are allowed throughout ($y_\sigma=0$ contributes $0$ and $x_\sigma=0$).
- The case $e+1>d-1$ (asked about) is excluded by the hypothesis, as shown. Even without that, the bound $\sum y^C\le(d-1)^C+(e+1)^C$ survives: the vertex is $(M,\dots,M,r,0,\dots)$, and splitting $S-M=e+1$ into parts $\le M$ only lowers $\sum(\cdot)^C$ because $t\mapsto t^C$ is superadditive on $[0,\infty)$ for $C\ge1$.

So $\sum x_\sigma^C\le\sum y_\sigma^C\le(d-1)^C+(e+1)^C\le d^C$. Correct.

The proof file's text ("concentrates mass at the extremes") is terse and does not mention $e+1\le d-1$; the argument above fills it in. Not a gap in substance.

### Item 4: Description claims (S41605 gadgets, S45940 random CSS lists)

Source: proof file Section 3, "Consequences".

Growth gadget, unpadded and padded: proved (for $C\ge2$). On $d'$ qubits the gadget span $W$ of [[S41605]] has dimension $R=2^{d'}-1\ge3$ and lies in $\mathbb C^{2^{d'}}$, the span of all $2^{d'}=R+1$ computational basis states. Padding by $|0\rangle$ on extra qubits keeps it inside the span of those $R+1$ basis states of $m$ qubits. Item 2 with $A=\langle Z_1,\dots,Z_m\rangle$ needs $R+1\le R^C$, true for every $C\ge2$ (as $R\ge2$) but false for $C=1$. The alternative via item 3 ($O$ = the $2^{d'}$ basis states, $A=\langle Z_1\rangle$, $e=1$, classes of size $2^{d'-1}\le R-1$) needs $(R-1)^C+2^C\le R^C$, also true for $C\ge2$, $R\ge3$. The same covers the variant with the point mass added (span = whole space, $|\Sigma|=d$) and the $n$-flat chain. So this part is proved, with the restriction $C\ge2$ left implicit.

Growth gadget "spread over orthonormal frames": not proved; conditional. The proof file says only that item 3 applies "whenever one Pauli has all of $O$ as eigenstates with both classes of size at most $d-1$", and "in any case" bounds the capture by the outside frame $O$. That last bound is an (a')-type bound of Section 4, not a certificate (a), (b) or (c) of [[S44060]], so it says nothing about SYN_C. Two further points:
- For general orthonormal stabilizer families $O$ (e.g. disjoint subcube states) there need not be any Pauli with every member of $O$ as an eigenstate with both classes nonempty; nothing in the file shows one exists.
- Sending $\delta_x\mapsto o_x$ maps the gadget functions $f_t,p_t,\dots$ to combinations such as $o_a+o_b+o_c-o_d$, which need not be stabilizer states. So a "spread gadget" is not, in general, a span of stabilizer states, and SYN_16 may not even apply to it. Item 3 itself does not need $W$ to be a stabilizer span, so the conditional statement is fine.

Random CSS lists of [[S45940]]: proved, for linearly independent lists. By item 3 there, each $y_i$ is supported on a $t$-dimensional affine subspace, $2^t<2^{2\log_2k+1}=2k^2$ points, so $W$ lies in the span of at most $2k^3$ computational basis states. If the $y_i$ are independent, $d=k\ge2$ and $2d^3\le d^4$, so item 2 gives a certificate of degree $4$ (hence of degree 16 by monotonicity). The argument uses only item 3 of [[S45940]], not randomness. For dependent lists $d<k$ and nothing is claimed; the parenthesis "for independent lists" is accurate.

Recommended wording for the Description sentence:

> With the defect criterion [[S47062]] this covers tensor products, Clifford images and stabilizer-code encodings of the span of [[S46340]] ([[S47061]]); the growth-gadget spans of [[S41605]] and their paddings (degree $C\ge2$, by item 2); spreads of them over an orthonormal stabilizer family $O$ only when some Pauli has every member of $O$ as an eigenstate with both classes of size at most $d-1$ (item 3); and the random CSS lists of [[S45940]] when their $k$ states are linearly independent (degree $C=4$, by item 2, since they lie in the span of at most $2k^3$ computational basis states).

Also replace "concatenation" by "stabilizer-code encodings": the proof file treats encodings, and "concatenation" is defined nowhere. A direct sum or concatenation of spans is not covered by item 1.

### Item 5: proof sketch in the Description

- (1) Accurate, with $P_\sigma$ read as $P_\sigma\otimes I$. "Dimensions scale by $\dim V$": the first condition is invariant under the scaling and the second is homogeneous of degree $C$. Fine.
- (2) Accurate: $P_\sigma W\subseteq\mathbb Cb_\sigma$, and $P_\sigma W=0$ off $\Sigma$ (implicit in "$\le|\Sigma|$").
- (3) "pieces have dimension at most $d-1$ and the dimensions sum to at most $d+e$; convexity as in [[S47062]]" is accurate in substance, but the convexity step is not the one of [[S47062]]: there are two pieces with fixed sum there, many pieces with upper bound $d-1$ here. Suggested: "the bound is $\sum_\sigma|O_\sigma|^C$, and the convex function $\sum y_\sigma^C$ on $\{0\le y_\sigma\le d-1,\ \sum y_\sigma=d+e\}$ is largest at a vertex $(d-1,e+1,0,\dots)$; the hypothesis forces $e+1\le d-1$."

### Errors or gaps

None in the Statement: items 1, 2 and 3 are correct as stated, for every real $C\ge1$, and the proof in Section 3 (Proposition 4) proves them, with the convexity step of 4(4) filled in as in Item 3 above.

The Description overstates one consequence (Description only; the Statement is unaffected):
- "the growth-gadget spans of [[S41605]] ... spread over orthonormal frames" is not proved. The proof file establishes it only under an extra hypothesis (a Pauli with every member of $O$ as an eigenstate and both classes of size at most $d-1$). Its fallback, the outside-frame capture bound, is not a SYN_C certificate. Use the recommended wording in Item 4.

### Minor remarks

1. [[S44060]] defines (c) only at degree 16. The card should say once that "type (c) with degree $C$" means (c) with 16 replaced by $C$, and may note that it is monotone in $C$ (useful for "C = 4" implying SYN_16).
2. Item 3 says "an abelian Pauli group"; (c) asks for a signed one. Under $-I\notin A$ these agree (all elements are Hermitian), but "signed abelian Pauli group" would match [[S44060]] literally.
3. Item 3 is vacuous for $d=1$, and its hypothesis forces $e+1\le d-1$. Saying so in the proof would preempt the empty-interval question raised in [[S47062]]'s proof.
4. The gadget application needs $C\ge2$ ($R+1\le R^C$ fails at $C=1$); the Description should say so.
5. The Description's "A counterexample to SYN_16 must therefore be built otherwise" is fair for the proved cases. It should not be read as excluding spread gadgets in general (see Errors).
6. The proof file's Section 3 is the correct pointer. Proposition 4(2) (direct sum, $c_g=0$) is not in the card; that is fine, since it is the $c=0$ case of [[S47062]].

Verdict: Correct with minor remarks

# 05-referee-s47064

## Referee report on S47064

Card: `ledger/cards/S47064-decision-tree-block-spans-satisfy-SYN-C-for-every-C-at-least-2-and-capture-at-most-14-d-F-to-the-n.md`. Proof: `attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 2 (Theorem 3), with Section 0. Fresh-context referee; I read the Statement literally and rechecked every step, using [[S47062]], [[S44061]], [[S4550]], [[S4554]], [[S44060]], [[S42940]] and [[S46340]].

Conventions: $Z_j|x\rangle=(-1)^{x_j}|x\rangle$, so $V_+(Z_j)$ is spanned by $\{x_j=0\}$. For a subcube $Q$, $\mathbf 1_Q$ is a multiple of the product stabilizer state $\psi_Q$ (letters $|a\rangle$ on fixed coordinates, $|{+}\rangle$ on free ones).

### Setup

- $W$ is spanned by stabilizer states: $\mathbf 1_{\mathbb F_2^n}\propto|{+}\rangle^{\otimes n}$ and each leaf $P$ is a subcube, so $\mathbf 1_P\propto\psi_P$. ($\mathbf 1_E$ need not be a stabilizer state, but it is not among the spanning vectors.) Correct.
- Dimension. The $\mathbf 1_P$, $P\in\mathcal P$, have disjoint supports, hence are independent. $\mathbf 1_{\mathbb F_2^n}=\sum_P\mathbf 1_P+\mathbf 1_E$, so $\mathbf 1_{\mathbb F_2^n}$ lies in their span iff $E=\emptyset$; if $E\ne\emptyset$, $\mathbf 1_E\ne0$ is orthogonal to every $\mathbf 1_P$. So $d=|\mathcal P|+[E\ne\emptyset]$. Correct.
- Independence of the generators: the spanning list has $|\mathcal P|+1$ vectors; it is a basis iff $E\ne\emptyset$, and has one redundant vector when $E=\emptyset$. The Statement only claims the span and its dimension, so this is fine.
- Block description. $W$ is exactly the set of functions constant on each block of the partition $\mathcal P\cup\{E\}$ (drop $E$ if empty): the span is contained in it, and it has dimension equal to the number of blocks, which is $d$. Hence, for any coordinate $j$, $W\cap V_\pm(Z_j)$ is spanned by the indicators of the blocks lying inside the corresponding half, and $c_{Z_j}$ is the number of blocks meeting both halves. I rechecked this; it is what the proof uses.
- $E=\emptyset$. Then $\mathcal P$ is the set of all leaves, the deepest common ancestor is the root, every block fixes the root coordinate, and $c_{Z_j}=0$. All three items go through (item 1 with defect 0). $d=|\mathcal P|\ge2$.
- Since $|\mathcal P|\ge2$, the deepest common ancestor $v$ of $\mathcal P$ is an internal node, so $j$ is well defined, and $d\ge2$ always.

### Item 1

- Both children of $v$ contain a $\mathcal P$-leaf: otherwise one child would be a deeper common ancestor. Every leaf below $v$ lies on a path through $v$, so it fixes $x_j$. Hence each half $\{x_j=a\}$ contains a whole $\mathcal P$-block, giving $p_{Z_j},q_{Z_j}\ge1$ ("both eigenspaces meet $W$"). Correct.
- Every $\mathcal P$-block lies below $v$ and fixes $x_j$, so it is not cut; the only block that can be cut is $E$. So $c_{Z_j}\le1$. Correct.
- Certificate. By [[S47062]] (proved in Section 2, Lemma 2; I rechecked it): $x_+=d-q=p+c$, $x_-=d-p=q+c$, both in $[c+1,d-1]$ with $x_++x_-=d+c$; convexity puts the maximum of $x_+^C+x_-^C$ at $(d-1,c+1)$. With $c\le1$, $d\ge3$, $C\ge2$: $d^C-(d-1)^C\ge C(d-1)^{C-1}\ge C2^{C-1}\ge2^C\ge(c+1)^C$. Every piece has dimension $\le d-1<d$, and $A=\{I,Z_j\}$ does not contain $-I$. So $\langle Z_j\rangle$ is a (c)-certificate of degree $C$ in the sense of [[S44060]] (with $16$ replaced by $C$, as in [[S44061]]). Tight case $d=3$, $C=2$: $(2,2)$ gives $8\le9$. Correct.

### Item 2

- $P_{x_j=a}=\frac12(I\pm Z_j)$ sends $\mathbf 1_{\mathbb F_2^n}\mapsto\mathbf 1_{\{x_j=a\}}=|a\rangle_j\otimes\mathbf 1_{\mathbb F_2^{n-1}}$, fixes $\mathbf 1_P$ for $\mathcal P$-leaves in the half (each equals $|a\rangle_j\otimes\mathbf 1_{P'}$ with $P'$ a subcube of $\mathbb F_2^{n-1}$), and kills the other $\mathcal P$-leaves. No $\mathcal P$-leaf has $x_j$ free, so nothing else occurs. Correct.
- Restricted tree. Every root-to-leaf path queries $j$ at most once, and no ancestor of $v$ queries $j$. Pruning every node that queries $j$ to its $a$-branch gives a decision tree $\mathcal T_a$ on $\mathbb F_2^{n-1}$ (the no-repeat rule is inherited), whose leaves are the nonempty $L\cap\{x_j=a\}$. The $\mathcal P$-leaves in the half are leaves of $\mathcal T_a$, and $E\cap\{x_j=a\}$ is the union of the others. So $P_{x_j=a}W=|a\rangle_j\otimes W(\mathcal T_a,\mathcal P_a)$, where $\mathcal P_a$ is the set of $\mathcal P$-leaves in the half. Correct.
- "Of the same form" and the hypothesis $|\mathcal P|\ge2$. Item 1 gives only $|\mathcal P_a|\ge1$, and $|\mathcal P_a|=1$ happens (example in the section on small cases). Then $W'$ has the shape of the Setup except $|\mathcal P_a|\ge2$, and $\dim W'=1+[E_a\ne\emptyset]\le2$. Read literally, item 2 claims the restricted span meets the Setup, which fails in this case. Conversely, $\dim W'\ge3$ forces $|\mathcal P_a|=\dim W'-[E_a\ne\emptyset]\ge2$. So the restricted span satisfies the Setup exactly when its dimension is at least 3, which is exactly when the recursion splits it again. The proof file's definition of $W(\mathcal T,E)$ (before Theorem 3) has no condition on $|\mathcal P|$, so there "the same form" is literally right. This is a wording issue in the card, not a gap: item 3 stops at dimension $\le2$ (minor remark 1).
- $|\mathcal P_a|=0$ cannot occur ($p,q\ge1$). The restricted span has one exceptional block $E_a$ (possibly empty), so the class is closed.

### Item 3

- Splitting. Split every piece of dimension $\ge3$ by item 1, and stop at dimension $\le2$. A piece of dimension $x\ge3$ has the Setup form (previous paragraph), so its split exists, and the pieces are of the form $|a_S\rangle_S\otimes W(\mathcal T',\mathcal P')$, all inside the $n$-qubit space.
- Split arithmetic. Here $x_a=|\mathcal P_a|+[E_a\ne\emptyset]$, so $x_0+x_1=|\mathcal P|+[E_0\ne\emptyset]+[E_1\ne\emptyset]$. That is $d$ if $E=\emptyset$, and $d$ or $d+1$ otherwise. $x_a\le x-1$ is Lemma 0 with $p,q\ge1$. So $x\le x_0+x_1\le x+1$ and $1\le x_a\le x-1$. Correct.
- Potential $g(1)=0$, $g(x)=2x-3$ for $x\ge2$. Both $x_a\ge2$: $g(x_0)+g(x_1)\le2(x+1)-6=g(x)-1$. $x_0=1$: then $x_1\ge x-1$ and $x_1\le x-1$, so $x_1=x-1\ge2$ and the drop is $2$. Both equal to $1$ is impossible since $x\ge3$. So every split lowers $G\ge0$ by at least $1$. From $G=g(d)=2d-3$ there are at most $2d-3$ splits, hence at most $2d-2$ final pieces. Correct.
- Capture. By [[S44061]], proof step 1 (an unconditional lemma), the $P_\sigma W$ are pairwise orthogonal and $W\subseteq\bigoplus_\sigma P_\sigma W$. So $P_W\le\sum_\sigma P_{P_\sigma W}$, and iterating, $\|P_WT^{\otimes n}\|^2\le\sum_{\text{final}}\|P_{W_i}T^{\otimes n}\|^2$. Correct.
- Dimension 1: $|\mathcal P'|=1$ and $E'=\emptyset$, so the piece is spanned by the product state $|a_S\rangle\otimes|{+}\rangle^{\otimes(n-|S|)}$. Its capture is at most $F^n$ ([[S4550]] with $\ell=n$). Dimension 2: spanned by two product subcube states on distinct rays, with $|\langle s|t\rangle|^2\in\{0\}\cup\{2^{-k}:k\ge1\}$, so $|\langle s|t\rangle|\le2^{-1/2}$ and the Gram floor is $1-|\langle s|t\rangle|$. The frame bound ($S_B\ge\lambda^+P_W$, $\langle T|S_B|T\rangle\le|B|F^n$) gives at most $2F^n/(1-2^{-1/2})=6.828F^n$. Total: $(2d-2)\cdot6.83F^n=13.66(d-1)F^n<14dF^n$. If $d=2$, $W$ is itself a final piece. Correct.
- $T$ and $F$. [[S42940]] fixes $F=\cos^2(\pi/8)$ as the one-qubit stabilizer fidelity of $T$. For $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ the Bloch vector is $(2^{-1/2},2^{-1/2},0)$, so [[S4550]] gives $F_T=\frac12(1+2^{-1/2})=\cos^2(\pi/8)$. The same holds for any Clifford-equivalent convention. Consistent.

### The S46340 claim

The first-one tree queries $x_1$, then $x_2$. On $(x_1,x_2)=(1,1)$ it stops with leaf $B_2$; on the other three branches it queries $x_3,x_4,\dots$ until the first $1$. Its leaves are $A_i$ ($3\le i\le n$; branch $(0,0)$), $B_j$ ($j\ge3$; branch $(1,0)$), $B_2$, $C_j$ ($j\ge3$; branch $(0,1)$), and the all-zero ends $\{0\},\{e_1\},\{e_2\}$. That is $3n-2$ leaves partitioning $\mathbb F_2^n$, matching [[S46340]](1). With $\mathcal P$ the $3n-5$ pieces and $E=\{0,e_1,e_2\}$, $W=\mathrm{span}(\psi_{\mathbb F_2^n},\psi_P)$ is the [[S46340]] span, and $d=3n-4=k$. The deepest common ancestor is the root ($A_i$ and $B_j$ lie on opposite sides), so $j=1$, in agreement with Section 1, Theorem 1(3). Correct for $n\ge3$.

At $n=2$ (allowed in [[S46340]]) the only piece is $B_2=\{11\}$, so $|\mathcal P|=1$ and the span lies outside the Setup. The Statement should say $n\ge3$ (minor remark 2). The proof file says "$n\ge3$ throughout" in Section 1, but not in the sentence of Section 2.

### Small cases n = 2, 3

- $n=2$: root $x_1$, both children query $x_2$, $\mathcal P=\{\{00\},\{01\}\}$, $E=\{10,11\}$, $d=3$. The deepest common ancestor is the node $x_1=0$, so $j=2$. Blocks: $\{00\}$ in $x_2=0$, $\{01\}$ in $x_2=1$, and $E$ is cut, so $p=q=c=1$ and $x_\pm=2$. Directly, $P_{x_2=0}W=\mathrm{span}(\mathbf 1_{\{00,10\}},\mathbf 1_{\{00\}})$ has dimension 2. Certificate: $2^C+2^C\le3^C$ for every $C\ge2$ ($8\le9$ at $C=2$). The image is $|0\rangle_2\otimes\mathrm{span}(\mathbf 1,\mathbf 1_{\{0\}})$ on qubit 1, with $|\mathcal P_0|=1$: this is the case of item 2 discussed above. Both pieces have dimension 2, so the recursion stops. One split; the bound $2d-3=3$ holds.
- Same tree, $\mathcal P=\{\{00\},\{11\}\}$: the deepest common ancestor is the root, $j=1$. $E=\{01,10\}$ is cut, $x_\pm=2$. Consistent.
- $n=3$, [[S46340]] span: $A_3=\{001\}$, $B_2=\{110,111\}$, $B_3=\{101\}$, $C_3=\{011\}$, $E=\{000,100,010\}$, $d=5$. $Z_1$: $p=2$ ($A_3,C_3$), $q=2$ ($B_2,B_3$), $c=1$, $x_\pm=3$. Directly, $P_{x_1=0}W=\mathrm{span}(\mathbf 1_{001},\mathbf 1_{011},\mathbf 1_{000}+\mathbf 1_{010})$ has dimension 3. This matches $2n-3=3$ and $n=3$, and $9+9\le25$.
  - Half $x_1=0$: $\mathcal P_0=\{A_3,C_3\}$, $E_0=\{000,010\}$, $d'=3$. The deepest common ancestor is the $x_2$ node; $Z_2$ cuts $E_0$; the pieces have dimension $2,2$.
  - Half $x_1=1$: $\mathcal P_1=\{B_2,B_3\}$, $E_1=\{100\}$, $d'=3$. The deepest common ancestor is the $x_2$ node; $E_1$ lies in $x_2=0$, so $c=0$, and the pieces have dimensions $2$ ($B_3$, $E_1$) and $1$ ($B_2$).
  - In total 3 splits and 4 final pieces (dimensions $2,2,2,1$), within $2d-3=7$ and $2d-2=8$. Capture $\le(3\cdot6.83+1)F^3<70F^3$.

### The Description's proof sketch

- (1) Accurate in substance. The defect bound comes from block counting ($c_{Z_j}$ is the number of blocks cut), not from [[S47062]]; [[S47062]] turns $c\le1$, $d\ge3$ into the certificate. "Only $E$ and $\mathbf 1$ can straddle" is loose: $\mathbf 1$ is a spanning vector, not a block, and the only block that can be cut is $E$.
- (2) Accurate.
- (3) What the proof actually uses:
  - iterated orthogonal splitting, i.e. [[S44061]] proof step 1. This is an unconditional lemma inside a reduction card; the Statement of [[S44061]] itself (SYN_C implies $f^*\le d^C$) is not applicable to a single class and is not used;
  - the potential function;
  - [[S4550]] only at $\ell=n$, i.e. the stabilizer fidelity bound $|\langle s|T^{\otimes n}\rangle|^2\le F^n$, used for dimension-1 pieces and inside the frame bound for dimension-2 pieces;
  - [[S4554]](1) only to say that the final pieces are stabilizer spans. Here this is visible directly: each final piece is spanned by one or two product subcube states. So [[S4554]] is not needed, and "the Pauli-recursion bookkeeping of [[S4554]]" overstates its role. Harmless, but the sketch should say what is used.
  - "Induction along (2)" is really an iterated split with a counting potential, not an induction on $d$.
- The Description's extension to $k$ exceptional blocks ($k\lesssim1.19d^{15/16}$, i.e. $C=16$) matches the proof file's remark ($c_{Z_j}\le k$, and $p,q\ge1$ still holds). It is not part of the Statement.

### Errors or gaps

None. Every item of the Statement holds as written once "of the same form" in item 2 is read as "of the form $W(\mathcal T',E')$", without the condition $|\mathcal P|\ge2$ (see minor remark 1). The capture bound does not depend on that reading, because pieces of dimension at least 3 do satisfy the Setup.

### Minor remarks

1. Item 2: the restricted span can have $|\mathcal P_a|=1$ (the $n=2$ example above), which the Setup excludes. Suggested wording: "with $W'=W(\mathcal T_a,E\cap\{x_j=a\})$, which satisfies the Setup whenever $\dim W'\ge3$". Since the Statement is immutable, record this in History or in the Description.
2. The last sentence of the Statement should say $n\ge3$. At $n=2$ the [[S46340]] span has a single piece, so $|\mathcal P|=1$.
3. In the Description's sketch: remove the "Pauli-recursion bookkeeping" attribution to [[S4554]], or say it is used only to know the pieces are stabilizer spans. Say that [[S4550]] is used at $\ell=n$, and that [[S44061]] enters through its unconditional step 1, not its Statement. Keeping [[S4554]] in `uses` is harmless, but it is not load-bearing.
4. The proof file's phrase for the first-one tree ("query $x_1$, then $x_2$, then $x_3,\dots$ until the first $1$ after the first two coordinates") omits that branch $(1,1)$ stops at once (leaf $B_2$). The leaf list it gives is right.
5. Optional sharpening: dimension-2 pieces have capture at most $2F^n$ ($f^*(2)=2$, [[S42940]] via [[S41819]]). That would give $4(d-1)F^n$ instead of $14dF^n$. The stated constant is valid as is.
6. Proof file housekeeping: it ends with a second, empty `## Attempts` heading.

Verdict: Correct with minor remarks
