# Route 20: deciding the conditional candidates of route 08 ($b=6$ and $b=7$) by hand

Pure mathematics only (brief `00-brief.md`). No computation.

## Plan

1. Re-derive route 08's framework, Proposition 6 and the rate formula independently.
2. $b=6$ candidate: needs $\nu(T^{\otimes6})=5$, $\chi(T^{\otimes7})\le7$ with a specific shape (five stabilizer states + one odd-ratio Pauli pair; a qubit where two stabilizers are $\ket0,\ket1$ and everything else is mixed), plus a rank-6 decomposition of $T^{\otimes6}$ containing an odd-ratio Pauli pair. Try to refute with: Galois argument (route 09), unit projection lemma (round 13), cheap-Pauli counting, fibre lemma, $\chi(T^{\otimes7})\ge7$.
3. $b=7$ patterns: list precisely, decide each by hand.

## Log

### 2026-09-19, entry 1: independent re-derivation of Proposition 6 and the rate (Proved)

Conventions as route 08: $B$ lives on in-bond $\otimes$ 6 middle qubits $\otimes$ out-bond $q$; $\bra T_{\rm in}B=T^{\otimes7}$ with $\bra T=\bra0+\bar\omega\bra1$. The pattern $(p,D,m,v,w)=(1,3,1,0,0)$ is
$$
B=c_0\ket0_{\rm in}a_0\ket0_q+c_1'\ket1_{\rm in}a_1\ket1_q+\sum_{j\le3}e_j\ket0_{\rm in}s_j+e\big(\ket0_{\rm in}t+\mu\ket1_{\rm in}Pt\big),
$$
$s_j,t,Pt$ mixed on $q$. Contracting a term of $T^{\otimes n}$ (bond type $Z0$, $Z1$, or $O$ = anything not $Z$-pure) with the in-bond:
- $Z0$ input $t'\ket0$: survives against $a_0\ket0_q$ (output $Z0$), the three $s_j$ (output $O$) and the $\ket0t$ half of the pair (output $O$): $1\cdot Z0+4\cdot O$.
- $Z1$ input: survives against $a_1\ket1_q$ ($Z1$) and $\mu Pt$ ($O$): $1\cdot Z1+1\cdot O$.
- $O$ input $t'\ket0+\lambda R t'\ket1$: $a_0$-term gives $t'\otimes a_0\ket0$ ($Z0$), $a_1$-term gives $Z1$, $s_j$ give $3\,O$, the pair gives the single stabilizer state $t'\otimes t+\lambda\mu Rt'\otimes Pt$ (a Pauli pair across the cut is one stabilizer state or $0$): $1\,Z0+1\,Z1+4\,O$. (If some output is actually $Z$-pure it is counted as $O$; since $O$ has the largest descendant count this only over-counts, so the recursion is a valid upper bound.)

Transfer matrix (columns = input type $Z0,Z1,O$, rows = output type):
$$
N=\begin{pmatrix}1&0&1\\0&1&1\\4&1&4\end{pmatrix},\qquad \det(\lambda I-N)=(\lambda-1)\big[(\lambda-1)(\lambda-4)-1\big]-4(\lambda-1)=(\lambda-1)(\lambda^2-5\lambda-1).
$$
Perron root $\lambda=\tfrac{5+\sqrt{29}}2=5.19258$; $3^{3/2}=5.19615$; $\log_2\lambda/6=2.37645/6=0.396075<0.396241=\tfrac14\log_23$. Route 08's Proposition 6 and its rate are **correct as an implication**.

Contracting $\bra T_{\rm in}$ gives the hypothesis
$$
\text{(H7)}\qquad T^{\otimes7}=c_0a_0\ket0_q+c_1a_1\ket1_q+\sum_{j\le3}e_js_j+e\,t+e\zeta\,Pt,\qquad \zeta=\bar\omega\mu ,
$$
seven stabilizer terms, two of which ($t$ and $Pt$) are Pauli related. Note $t\not\propto Pt$: otherwise $T^{\otimes7}$ would be a combination of six stabilizer states, contradicting $\chi(T^{\otimes7})\ge7$ (route 09, or Corollary B below).

### 2026-09-19, entry 2: the repair lemma and the pair bound (Proved by hand, modulo the cited values of $\chi$)

**Lemma R (repair).** Let $(Q,\sigma)$ be a signed Pauli on $n$ qubits of weight $w$ with $1\le w\le n-1$. Then
$$
\chi\big(\Pi_{\sigma Q}T^{\otimes n}\big)\ \ge\ \chi\big(T^{\otimes(n-2)}\big),\qquad \nu\big(\Pi_{\sigma Q}T^{\otimes n}\big)\ \ge\ \nu\big(T^{\otimes(n-2)}\big).
$$
*Proof.* Let $S=\mathrm{supp}\,Q$, pick $j\in S$ and $k\notin S$. Then $\Pi_{\sigma Q}T^{\otimes n}=\tfrac12\big(T^{\otimes S}+\sigma QT^{\otimes S}\big)\otimes T^{\otimes([n]\setminus S)}$. Let $\varphi$ be the one-qubit state orthogonal to $Q_jT$ (for a qubit, $\varphi\propto Y\overline{Q_jT}$). The Bloch vector of $T$ is $(1,1,0)/\sqrt2$; the single-qubit Clifford orbit of it is the 12 points $(\pm1,\pm1,0)/\sqrt2$ and permutations, closed under negation and under the Pauli rotations, so $\varphi$ is a Clifford image of $T$; and $\langle\varphi\vert T\rangle\ne0$ because $\varphi=-\text{Bloch}(Q_jT)$ is antipodal to $T$ only if $Q_jT\propto T$, which never happens. (Examples: $Q_j=Z$: $\varphi=T$, since $\bra TZ\ket T=0$; $Q_j=X$: $XT=\omega\bar T$, $\varphi=\ket0+\omega^3\ket1$, $\langle\varphi\vert T\rangle=1-i$.) Choose a one-qubit Clifford $V$ with $VT\propto\bar\varphi$ ($\bar\varphi$ is a Clifford image of $\bar T=S^\dagger T$, hence of $T$). The map $\psi\mapsto\bra{\Phi}_{jk}V_k\psi$, $\bra\Phi=\bra{00}+\bra{11}$, is a stabilizer operation (sends stabilizer states and units to stabilizer states / units or $0$), and since $\bra\Phi_{jk}(a_j\otimes b_k)=\langle\bar b\vert a\rangle$,
$$
\bra\Phi_{jk}V_k\,\Pi_{\sigma Q}T^{\otimes n}\ \propto\ \tfrac12\Big(\langle\varphi\vert T\rangle\,T^{\otimes(S\setminus j)}+\sigma\langle\varphi\vert Q_j\vert T\rangle\,Q_{S\setminus j}T^{\otimes(S\setminus j)}\Big)\otimes T^{\otimes([n]\setminus(S\cup k))}=\tfrac{\langle\varphi\vert T\rangle}2\,T^{\otimes(n-2)} .
$$
$\chi$ and $\nu$ do not increase under stabilizer operations. $\square$

Sanity checks: $n=5$, $-X_1X_2$ and $Z_1Z_2$ project $T^{\otimes5}$ to rank $3=\chi(T^{\otimes3})$ (tight; note.tex Thm T5); $n=4$: the rank-2 classes $-XX,ZZ$ are tight, and $\pm X^{\otimes4},Z^{\otimes4}$ (rank 2) are full weight. For $n=7$ this gives $\chi(\Pi T^{\otimes7})\ge\chi(T^{\otimes5})=6$ **for every class of weight $1..6$** (note.tex Sec. 6 had this only for weight $\le2$, and listed weights $3..6$ as "each a computation").

**Theorem A (pair bound).** Let $n\ge4$ and $T^{\otimes n}\in\mathrm{span}(s_1,\dots,s_r)$ with stabilizer states $s_i$, where $s_2\propto Ps_1$ for a Pauli $P$ and $s_2\not\propto s_1$. Then
$$
r\ \ge\ \chi\big(T^{\otimes(n-2)}\big)+2 .
$$
*Proof.* $P$ is not in $\pm L_{s_1}$ (up to phase), so its centraliser $G$ in the Lagrangian $L_{s_1}$ has dimension $n-1$, and every $(g,\sigma)\in G$ ($gs_1=\sigma s_1$) also satisfies $gs_2\propto gPs_1=Pgs_1=\sigma s_2$. So $\Pi_{-\sigma g}$ kills both $s_1$ and $s_2$ and maps the other $r-2$ terms to stabilizer states or $0$: $\chi(\Pi_{-\sigma g}T^{\otimes n})\le r-2$. The map $G\to\mathbb F_2^2$, $g\mapsto$ (Pauli of $g$ on qubit $1$) is linear, with kernel of dimension $\ge n-3\ge1$; a nonzero kernel element has weight between $1$ and $n-1$. Lemma R gives $\chi(\Pi_{-\sigma g}T^{\otimes n})\ge\chi(T^{\otimes(n-2)})$. $\square$

The coefficient ratio of the pair is irrelevant, and so is everything else about the other terms.

**Corollary B.** $\chi(T^{\otimes n})\ge\chi(T^{\otimes(n-2)})+1$ for $n\ge3$ (a term's Lagrangian has dimension $n$, so it contains an element of weight $1..n-1$ as soon as $n-2\ge1$; kill that term with the projection-separation argument). With $\chi(T^{\otimes5})=6$ (note.tex, computer-assisted) this re-proves $\chi(T^{\otimes7})\ge7$ **without** $\chi(\mathrm{cat}_7)=6$, and gives $\chi(T^{\otimes9})\ge\chi(T^{\otimes7})+1\ge8$. Unit version: $\nu(T^{\otimes n})\ge\nu(T^{\otimes(n-2)})+1$ (weak).

### 2026-09-19, entry 3: the $b=6$ candidate is CLOSED (Proved, modulo $\chi(T^{\otimes5})=6$)

**Theorem C.** (H7) is impossible. More strongly: no decomposition of $T^{\otimes7}$ into $7$ stabilizer states contains two non-proportional Pauli-related terms, whatever the coefficients, the ratio $\zeta$, or the behaviour on the qubit $q$.

*Proof.* Theorem A with $n=7$: $r\ge\chi(T^{\otimes5})+2=8>7$. In (H7) $t\not\propto Pt$ (entry 1). $\square$

So Proposition 6 of route 08 is vacuous. Neither the Galois structure, nor $\nu(T^{\otimes6})$, nor the $\ket0/\ket1$ structure on $q$ is needed; the requirement (R1) (a rank-6 decomposition of $T^{\otimes6}$ with an odd-ratio pair) is **not** refuted by this argument (Theorem A at $n=6$ gives only $r\ge\chi(T^{\otimes4})+2=6$) but is no longer relevant.

**The whole $b=6$ pattern family (Proved).** In route 08's bookkeeping every wired, unwired or $v$-term of $B$ contracts under $\bra T_{\rm in}$ to a Pauli pair of stabilizer terms in the "F-decomposition" of $T^{\otimes(b+1)}$, and every unwired or $v$-term contributes a Pauli pair to the out-slice ("S-decomposition") of $T^{\otimes b}$ (by the fibre lemma the two $\gamma$-slices of $t$ and of $Pt$ are again Pauli related). Theorem A adds two constraints to route 08's list:
- (F-pair) if $w+m+v\ge1$ and some F-pair is non-degenerate: $2p+D+2(2v+w+m)\ge\chi(T^{\otimes(b-1)})+2$;
- (S-pair) if $m+v\ge1$ and some S-pair is non-degenerate: $s''+v+m\ge\chi(T^{\otimes(b-2)})+2$.

(A degenerate pair is one stabilizer term, so it lowers the count by one; when the count is already at $\chi$ this is impossible.) Route 08 showed that at $b=6$ the only pattern with $\lambda<3^{3/2}$ is $(p,D,m,v,w)=(1,3,1,0,0)$ (I re-checked: $s''=5$ is forced, F-$\nu$ and S-$\chi$ force $K=(p+v)(v+m)\ge1$, the interaction $\tfrac12(\sqrt{Y^2+4K}-Y)<0.19615$ forces $K=1$, $Y=5$, so $v=w=0$, $p=m=1$, $D=3$). Its F-count is $2+3+2=7<\chi(T^{\otimes5})+2=8$, and degeneracy would give $6<\chi(T^{\otimes7})$. **Closed.** Together with route 08 steps 5-6: within route 08's $Z$-compatible symmetric patterns nothing beats QPG for $b\le6$.

### 2026-09-19, entry 4: the $b=7$ patterns

Target $\lambda<3^{7/4}=6.8385$. Route 08 step 7 ($D=v=0$): $s'=p+m+w=6=\nu(T^{\otimes7})$ is forced, $\lambda(p,m,w)=w+\tfrac12\big(p+m+\sqrt{p^2+6pm+m^2}\big)$ (re-checked for every row below). The exact finite statement behind a row is:

> **(P$_{p,m,w}$)** There is a 9-qubit $B$ (in-bond, 7 middle qubits, out-bond) with $\bra T_{\rm in}B=T^{\otimes8}$ of the form
> $$B=\sum_{\beta\in\{0,1\}}\sum_{i\le p}\ket\beta_{\rm in}a_{\beta i}\ket\beta_{\rm out}+\sum_{k\le w}\big(\ket0_{\rm in}x_k\ket0_{\rm out}+\mu_k\ket1_{\rm in}P_kx_k\ket1_{\rm out}\big)+\sum_{l\le m}\big(\ket0_{\rm in}y_l+\mu_l\ket1_{\rm in}R_ly_l\big),$$
> $a,x,y$ stabilizer, $P_k,R_l$ Paulis, $y_l,R_ly_l$ mixed on out, no $\pm Z_{\rm in}Z_{\rm out}$ in the unwired terms (coefficients absorbed).

It implies **(S)** $T^{\otimes7}=$ ($p+w$ stabilizer states) $+$ ($m$ Pauli pairs), i.e. $6+m$ stabilizer terms, and **(F)** $T^{\otimes8}=$ ($2p$ stabilizer states $Z$-pure on out) $+$ ($w+m$ pair units), so $\nu(T^{\otimes8})\le2p+w+m$.

**Lemma D (Proved).** (S) with $m=1$ is impossible; with $m\ge2$ at least two of the S-pairs are non-degenerate and $\chi(T^{\otimes7})\le6+m$ is needed with that shape.
*Proof.* Let $d$ S-pairs be degenerate (single stabilizer state). The S-decomposition has $6+m-d$ terms, so $6+m-d\ge\chi(T^{\otimes7})\ge7$ gives $m-d\ge1$; then a non-degenerate pair is present and Theorem A gives $6+m-d\ge\chi(T^{\otimes5})+2=8$. $\square$

(F) is never excluded by Theorem A at $b=7$: its count $2(p+m+w)=12\ge\chi(T^{\otimes6})+2=8$.

| $(p,m,w)$ | $\lambda$ | rate | status | what is still needed |
|---|---|---|---|---|
| $(1,1,4)$ | $5+\sqrt2=6.414$ | 0.3830 | **CLOSED** (Lemma D) | |
| $(2,1,3)$ | $6.562$ | 0.3877 | **CLOSED** (Lemma D) | |
| $(3,1,2)$ | $4+\sqrt7=6.646$ | 0.3904 | **CLOSED** (Lemma D) | |
| $(4,1,1)$ | $6.702$ | 0.3921 | **CLOSED** (Lemma D) | |
| $(5,1,0)$ | $3+\sqrt{14}=6.742$ | 0.3933 | **CLOSED** (Lemma D) | |
| $(1,2,3)$ | $3+\tfrac{3+\sqrt{17}}2=6.562$ | 0.3877 | OPEN | (S) $T^{\otimes7}$ = 4 stab + 2 non-degenerate pairs ($\chi(T^{\otimes7})\le8$); (F) $T^{\otimes8}$ = 2 $Z$-pure singletons + 5 pair units ($\nu(T^{\otimes8})\le7$); plus the joint realisation (P) |
| $(1,3,2)$ | $4+\sqrt7=6.646$ | 0.3904 | OPEN | (S) 3 stab + 3 pairs (9 terms, $\ge2$ non-degenerate); (F) $\nu(T^{\otimes8})\le7$ with 2 $Z$-pure singletons |
| $(1,4,1)$ | $6.702$ | 0.3921 | OPEN | (S) 2 stab + 4 pairs; (F) $\nu(T^{\otimes8})\le7$ as above |
| $(1,5,0)$ | $3+\sqrt{14}=6.742$ | 0.3933 | OPEN | (S) 1 stab + 5 pairs; (F) $\nu(T^{\otimes8})\le7$ as above |
| $(2,2,2)$ | $4+2\sqrt2=6.828$ | 0.3959 | OPEN | (S) 4 stab + 2 non-degenerate pairs ($\chi(T^{\otimes7})\le8$); (F) $T^{\otimes8}$ = 4 $Z$-pure singletons + 4 pair units ($\nu(T^{\otimes8})\le8$) |

So every row that needed only "$\chi(T^{\otimes7})\le7$ plus structure" is closed, including the best one ($0.383$). All surviving rows have $p\le2$, $m\ge2$ and need a **new value** on the F-side ($\nu(T^{\otimes8})\le7$, or $\le8$ with four $Z$-pure singletons for $(2,2,2)$); the S-side of $(1,3,2),(1,4,1),(1,5,0)$ allows $\chi(T^{\otimes7})=9$ (known) but with the specific shape. The best surviving rate is $(1,2,3)$, $0.3877$.

$D>0$ row of route 08, $(p,D,m,w)=(1,3,2,0)$, $\lambda=3+\sqrt{11}=6.317$: S-count $1+3+4=8$ with 2 pairs (Lemma D: both non-degenerate, $\chi(T^{\otimes7})\le8$), F-count $2+3+4=9\ge8$: OPEN; needs $\chi(T^{\otimes8})\le9$, which alone already gives exactly $\log_2 9/8=\tfrac14\log_23$ (ties QPG), plus $\nu(T^{\otimes8})\le7$.

Necessary conditions for the open (S) shapes with two non-degenerate pairs (Proved, from the proof of Theorem A): for a pair $(t_1,P_1t_1)$ with agreement group $G_1$, every $g\in G_1$ of weight $\le6$ projects $T^{\otimes7}$ to rank $\ge6$ while killing two terms, so with $8$ terms it kills nothing else: such $g$ lie outside $L_{t_2}$ and outside the correctly signed Lagrangian of every singleton. Hence $G_1\cap L_{t_2}$ consists of full-weight elements only, so $\dim(G_1\cap L_{t_2})\le2$ (the qubit-1 restriction is injective on it) and $\dim(L_{t_1}\cap L_{t_2})\le3$. I found no contradiction from this.

### 2026-09-19, entry 5: scope and adversarial checks

- Lemma R only uses: $\bra\Phi_{jk}$ contraction and one-qubit Cliffords are stabilizer operations; the one-qubit state orthogonal to $Q_jT$ is a Clifford image of $T$ with nonzero overlap with $T$. Checked explicitly for $Q_j=Z$ ($\varphi=T$) and $Q_j=X$ ($\varphi=\ket0+\omega^3\ket1$, $\langle\varphi\vert XT\rangle=\langle\varphi\vert\omega\bar T\rangle\propto1+\omega^{-3}\omega^{-1}=1+\omega^{-4}=0$, $\langle\varphi\vert T\rangle=1+\omega^{-3}\omega=1-i$); $Y$ follows from $Y=$ Clifford conjugate of $X$ under the $T$-fixing $XS^\dagger$.
- Theorem A needs a kernel element of the qubit-1 restriction on an $(n-1)$-dimensional $G$: dimension $\ge n-3$, fine for $n\ge4$. It does not need the pair to be "odd-ratio".
- Consistency with known data: QPG ($b=4$) has F-count $6\ge\chi(T^{\otimes3})+2=5$ and S-count $5\ge\chi(T^{\otimes2})+2=4$, so Theorem A does not wrongly kill it; the rank-9 decompositions of $T^{\otimes7}$ are allowed ($9\ge8$); $\chi(T^{\otimes4})=4\ge\chi(T^{\otimes2})+2$; $\chi(T^{\otimes6})=6\ge\chi(T^{\otimes4})+2$.
- Dependencies: $\chi(T^{\otimes5})=6$ (note.tex Thm T5, computer-assisted) is the only external input for the closures; $\chi(T^{\otimes7})\ge7$ is re-derived from it (Corollary B).
- Scope: "closed" refers to route 08's $Z$-compatible, $0\leftrightarrow1$-symmetric one-qubit-bond patterns (classical / $d$ / wired / unwired / $v$ terms). Theorem A itself applies to any $B$: every Pauli-pair term of $B$ produces a Pauli pair in both slices.

**Small computations that would settle the open rows** (not run): (i) is there a rank-8 decomposition of $T^{\otimes7}$ with two non-degenerate Pauli pairs (a restricted version of the open "$\chi(T^{\otimes7})\le8$"); (ii) $\nu(T^{\otimes8})\le7$ with two $Z_{\rm out}$-pure singletons. Either NO closes all $(1,m,w)$ rows; (i) NO also closes $(2,2,2)$ and $(1,2,3)$.

## Verdict

- **Proved (hand, given the computer value $\chi(T^{\otimes5})=6$).** Lemma R: every signed Pauli of weight $1\le w\le n-1$ projects $T^{\otimes n}$ to stabilizer rank $\ge\chi(T^{\otimes(n-2)})$ (and $\nu\ge\nu(T^{\otimes(n-2)})$). Theorem A: a stabilizer decomposition of $T^{\otimes n}$ containing two non-proportional Pauli-related terms has $\ge\chi(T^{\otimes(n-2)})+2$ terms. Corollary B: $\chi(T^{\otimes n})\ge\chi(T^{\otimes(n-2)})+1$, giving $\chi(T^{\otimes7})\ge7$ independently of $\chi(\mathrm{cat}_7)$, and $\chi(T^{\otimes9})\ge8$.
- **$b=6$ candidate (Proposition 6 of route 08): CLOSED.** Its hypothesis writes $T^{\otimes7}$ as 7 stabilizer terms including a Pauli pair; Theorem A needs $\ge8$. It is the only $b=6$ pattern with $\lambda<3^{3/2}$, so the route-08 pattern family cannot beat QPG for $b\le6$. The rate formula and implication of Prop. 6 are correct but vacuous.
- **$b=7$:** the five rows with $m=1$, including the best one (rate $0.383$), are **CLOSED** (Lemma D). **OPEN:** $(1,2,3)$ ($0.3877$), $(1,3,2)$, $(1,4,1)$, $(1,5,0)$, $(2,2,2)$, and the $D>0$ row $(1,3,2,0)$. Each needs a new value on the 8-qubit side: $\nu(T^{\otimes8})\le7$ with two $Z$-pure singletons, or $\nu(T^{\otimes8})\le8$ with four for $(2,2,2)$. Exact statements are (P$_{p,m,w}$) in entry 4.
- Confidence: Lemma R and Theorem A correct, 92%. $b=6$ closure correct, 90%. $b=7$ classification correct, 85%. That any open row is realisable, i.e. beats QPG: at most 3%.
