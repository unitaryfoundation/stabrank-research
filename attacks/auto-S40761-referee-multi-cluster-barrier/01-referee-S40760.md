# Referee report: S40760

Card: ledger/cards/S40760-exact-3-cluster-symplectic-elimination-breaking-factor-two.md
Sources: attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md, 10-referee-07.md

## 1. Statement under review

Four clauses: (1) structure of $V_0\supseteq V_1$, the quadratic form $Q$ on $V_1$, kernels in
$\mathrm{rad}(B_Q)$, the bounds on $\widetilde D_j$ and $2r$; (2) the exact identity for
$4\,\mathbb E_{S_-}Q_{g_1}Q_{g_2}$; (3) the norm inequality for $\Lambda_S$ (and $\Lambda_{\mathrm{fs}}$
under the explicit $b'$ hypothesis); (4) general-position consequences and three example triples.
Refereed exactly as written in the card (corrected $V_0$ via phase-free images).

## 2. Proof as given

07, Section 1.5: Lemma 5 (= S40644, taken as given) and Theorem 6 proof (1)-(4), lines 208-239.
10, Section 2.2: the three statement repairs (definition of $V_0$, explicit $b'$, full-support
triple) and the re-verification. I re-derived every step independently; details below.
Cited inputs actually used: S2300(1) ($\Lambda_S(w)^2\le d\|w\|^2$ on a stabilizer code of
dimension $d$), S40644(3),(4), and the form of S4271 (bound $2^{t_0}f(s)$) for the parenthetical in (3).

## 3. Step-by-step check

### Clause 1

- $V_0$ subgroup, dimension. $g\mapsto\overline g$ is injective on $H_j$ ($-I\notin H_j$), so
  $V_0\cong\ker\Phi$, $\Phi:\overline{H_1}\times\overline{H_2}\to\mathbb F_2^{2n}/\overline{H_3}$, and
  $\dim V_0\ge h_1+h_2-(2n-h_3)=n-\log_2(D_1D_2D_3)$. OK.
- Equivalence of the two descriptions. A Pauli with phase-free image in $\overline{H_3}$ is $c\,h$
  with $h\in H_3$, $c\in\{\pm1,\pm i\}$; $g_1g_2$ is Hermitian iff $[g_1,g_2]=0$, so $c$ real iff
  commuting. Hence both descriptions of $V_0$ and of $V_1$ agree. OK.
- Linearity of $\langle\overline{g_1},\overline{g_2}\rangle_s$ on $V_0$: isotropy of $\overline{H_1},
  \overline{H_2},\overline{H_3}$ gives $\langle\overline{g_1},\overline{g_2'}\rangle_s=
  \langle\overline{g_1'},\overline{g_2}\rangle_s$, and then the cross terms cancel. OK; $[V_0:V_1]\le2$.
- Homomorphisms and $Q$. For $x,y\in V_1$: $(g_1g_1')(g_2g_2')=(-1)^{\langle\overline{g_1'},
  \overline{g_2}\rangle_s}g_1g_2g_1'g_2'$; uniqueness in $H_3$ ($-I\notin H_3$) gives
  $h_3(x+y)=h_3(x)h_3(y)$ and $Q(x+y)=Q(x)+Q(y)+\langle\overline{g_1'},\overline{g_2}\rangle_s$.
  $B_Q$ is bilinear, symmetric (previous bullet), and $B_Q(x,x)=\langle\overline{g_1},\overline{g_2}
  \rangle_s=0$ on $V_1$: alternating. $Q(0)=0$. OK.
- Kernels in the radical: $\ker\pi_1=\{(I,g_2)\}$ gives $B_Q=\langle\overline{g_1},0\rangle$ by symmetry;
  $\ker\pi_2$: $\langle\overline{g_1'},0\rangle$; $\ker\pi_3$: $\overline{g_2}=\overline{g_1}\in\overline{H_1}$,
  isotropic. OK.
- $\widetilde D_j$: $\dim V_1\ge n-\log_2\prod D-1$; $\ker\pi_1\cong\{g_2\in H_2:\overline{g_2}\in
  \overline{H_3}\}$ has dim $\le a_{23}$; $\ker\pi_2\le a_{13}$; $\ker\pi_3=\{\overline{g_1}=
  \overline{g_2}\}\le a_{12}$. So $\widetilde D_j\le2D_1D_2D_3\,2^{a_{kl}}$ with the right index. OK.
- Rank. $\mathrm{rad}(B_Q)=\{x:\overline{g_2}\in\overline{K_1}^\perp\}$; $\overline{H_1}\subseteq
  \overline{K_1}^\perp$ so $\dim(\overline{K_1}^\perp\cap\overline{H_2})\le(2n-\dim K_1)+h_2-
  (h_1+h_2-a_{12})=\log_2\widetilde D_1+\log_2D_1+a_{12}$; plus $\ker\pi_2\le a_{13}$. Subtracting
  and inserting the $\widetilde D_1$ bound gives the display with $\log_2D_1$. I checked the
  "permute" step, which the source only asserts: using $B_Q(x,y)=\langle\overline{h_3(y)},
  \overline{g_2(x)}\rangle_s$ (substitute $\overline{g_1'}=\overline{h_3'}+\overline{g_2'}$) the radical
  is $\{\overline{g_2}\in\overline{K_3}^\perp\}$, which yields the bound with $\log_2D_3$, and the
  symmetric form $\langle\overline{g_1},\overline{g_2'}\rangle_s$ yields $\log_2D_2$. So $\min_j$ is valid. OK.

### Clause 2

- On $S_-$: $Q_{g_1}Q_{g_2}=\frac14(I-g_1-g_2+g_1g_2)=\frac14(I-g_1-g_2-h_3)$. If $g_1=I$, $g_2=I$ or
  $h_3=I$ ($\iff g_2=-g_1$) it is $0$; otherwise $\{I,-g_1,-g_2,-h_3\}$ is closed, of order 4
  ($g_1=g_2$ would force $h_3=-I$), contains no $-I$, so it is a codim-2 code projector. OK.
- Annihilation: $C_1$ by $Q_{g_1}$, $C_2$ by $Q_{g_2}$ (they commute); on $C_3$,
  $g_1g_2w=-w$ gives $g_2w=-g_1w$, so $(I-g_1-g_2-h_3)w=0$. OK.
- Identity: $\mathbb E_{V_1}[\tfrac{1-(-1)^Q}2(I-g_1-g_2-h_3)]=\mu_1I-\tfrac12\sum P_j+\tfrac12\sum T_j$,
  using $\mathbb E_{V_1}\pi_j=\mathbb E_{K_j}g=P_{\widetilde{\mathcal C}_j}$ (uniform push-forward under a
  surjective homomorphism). LHS $=4\mu_1\mathbb E_{S_-}Q_{g_1}Q_{g_2}$. Exact. OK.
- $\mu_1$: $\mathbb E_{V_1}(-1)^Q\in\{0,\pm2^{-r}\}$ for a quadratic form of polar rank $2r$ with
  $Q(0)=0$ (Gauss sum; $0$ iff $Q$ is non-zero on $\mathrm{rad}B_Q$). So the stated set of values and
  $\mu_1\ge(1-2^{-r})/2>0$ for $r\ge1$. OK.
- Hand check, $n=2$, triple $|++\rangle,|00\rangle,|{+i}\rangle^{\otimes2}$: $V_1=\{0,(XX,ZZ)\}$,
  $XX\cdot ZZ=-YY$, $\mu_1=\frac12$, $P_j=\frac{I+\sigma\sigma}2$, $T_j=\frac{I-\sigma\sigma}2$; both sides
  equal $I-XX-YY-ZZ=4\times$(singlet projector), which kills the three symmetric states. OK.

### Clause 3

Normalize $\|v\|=1$ (both sides are 2-homogeneous). From (2),
$v=\frac1{2\mu_1}\sum P_jv-\frac1{2\mu_1}\sum T_jv+4\,\mathbb E_{S_-}Q_xv$, $Q_x:=Q_{g_1}Q_{g_2}$.
- $\Lambda_S$ is a norm, so it is subadditive and convex under $\mathbb E$. OK.
- $\Lambda_S(P_jv)\le\sqrt{\widetilde D_j}\,p_j$: S2300(1). OK.
- $\Lambda_S(T_jv)\le\sqrt{\widetilde D_j}$, $\|T_j\|\le2^{-r}$: S40644(4) with $V=V_1$, $\pi=\pi_j$
  onto $K_j$, $N=\ker\pi_j\subseteq\mathrm{rad}B_Q$ (clause 1), code dimension $\widetilde D_j$. OK.
- $\Lambda_S(Q_xv)\le\sqrt b\|Q_xv\|$: $Q_x$ kills every summand lying in $C_1\cup C_2\cup C_3$ and
  maps each other summand to $0$ or a scaled stabilizer state, so $Q_xv$ has $\le t-(q_1+q_2+q_3)$
  stabilizer summands. OK.
- Jensen: $Q_x$ is an orthogonal projector (commuting product), so
  $(4\mathbb E\|Q_xv\|)^2\le16\,\mathbb E\langle v|Q_x|v\rangle=4(1-S+\frac1{2\mu_1}\sum\langle v|T_j|v\rangle)$;
  $T_j$ Hermitian with $|\langle v|T_j|v\rangle|\le2^{-r}$ and $2\mu_1\ge1-2^{-r}$ give $\le4(1+\varepsilon_r-S)$,
  and $1+\varepsilon_r-S\ge0$ from $\mathbb E_{S_-}Q_x\succeq0$. OK.
- Cauchy-Schwarz on $X$ with weights $(\sqrt{\widetilde D_j/2\mu_1},\,2\sqrt b)$ against
  $(p_j/\sqrt{2\mu_1},\,\sqrt{1+\varepsilon_r-S})$: $X^2\le(\frac{\sum\widetilde D_j}{2\mu_1}+4b)(1+\varepsilon_r)$;
  $Y^2\le\frac{3}{4\mu_1^2}\sum\widetilde D_j$; $(X+Y)^2\le(1+\eta)X^2+(1+1/\eta)Y^2$. Collecting terms
  reproduces the displayed bound exactly, including $C(r,\eta)$. OK.
- Full-support version: $\widetilde{\mathcal C}_j\supseteq\mathcal C_j$ (as $K_j\le H_j$) contains a
  full-support phase, hence an orthonormal full-support phase basis of size $\widetilde D_j$
  (S40644(3) with $r=0$), giving $\Lambda_{\mathrm{fs}}(P_jv)\le\sqrt{\widetilde D_j}p_j$; S40644(4) full-support
  case gives $\Lambda_{\mathrm{fs}}(T_jv)\le\sqrt{\widetilde D_j}$; the $Q_x$ term is the hypothesis $b'$.
  Same algebra. OK.
- Parenthetical "$b'=4b_{\mathrm{fs}}$": $b_{\mathrm{fs}}$ is not defined in the card. Read with S4271
  (bound $2^{t_0}f(s)$ for summands of support codimension $\le t_0$) it is right: a single Pauli
  projector raises the $Z$-subgroup dimension of a stabilizer state by at most 1 (the new group is
  $\langle -g,C_G(g)\rangle$ and $[\,\cdot:C_G(g)]=2$), so $Q_x$ raises codimension by $\le2$ and
  $2^{t_0+2}f=4\cdot2^{t_0}f$. It is marked "for instance" and is not load-bearing. OK.

### Clause 4

- General position ($D_j=1$, $a_{ij}=0$): clause 1 gives $\widetilde D_j\le2$ and $2r\ge n-2$, so
  $r\ge\lceil(n-2)/2\rceil=\lfloor(n-1)/2\rfloor$. OK.
- Triple $|+^n\rangle,|0^n\rangle,|{+i}\rangle^{\otimes n}$: $H_3=\{i^{|u|}X^uZ^u\}$ ($Y=iXZ$); all
  $a_{ij}=0$; $V_0=\{(X^u,Z^u)\}$, $V_1=\{|u|\text{ even}\}$, $X^uZ^u=(-1)^{|u|/2}Y^{u}$, so
  $Q(u)=|u|/2=\sum_{i<j}u_iu_j$ on even weight, polar form $u\cdot v$ on the even-weight space
  $E$; radical $E\cap E^\perp=E\cap\langle\mathbf 1\rangle$, so $2r=n-1$ ($n$ odd), $n-2$ ($n$ even):
  $r=\lfloor(n-1)/2\rfloor$ exactly. $K_j$ = even-weight part, $\widetilde D_j=2$. OK.
- Triple with $|\psi_A\rangle$ ($A$ symmetric, zero diagonal, invertible, $n$ even; e.g. a perfect
  matching): $\overline{H_3}=\{(u,Au)\}$, $a_{ij}=0$ by invertibility, $V_1=V_0=\{(X^u,Z^{Au})\}$
  ($u^TAu=0$), $B_Q(u,v)=v^TAu$ of rank $n$, $r=n/2$, $\widetilde D_j=1$. OK.
- Full-support triple on $n=2m$: phase-free stabilizer images $\{(u,M_ju)\}$ with block matrices
  $M_1=0$, $M_2=I_2$, $M_3=\bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$ (from $S$ and
  $\mathrm{CZ}$ conjugation of $X$); $\overline{H_i}\cap\overline{H_j}=\{(u,M_iu):(M_i-M_j)u=0\}$, and the
  three differences have determinant $1$ over $\mathbb F_2$. All three states are full-support.
  So clause 3's $\Lambda_{\mathrm{fs}}$ version applies; coefficient of $b_{\mathrm{fs}}$ is
  $16(1+\varepsilon_r)(1+\eta)$. OK.
- "Branching factor $4+O(2^{-r/2})$": with $\eta=2^{-r/2}$ the coefficient of $b$ in clause 3 is
  $4(1+\varepsilon_r)(1+2^{-r/2})=4+O(2^{-r/2})$ (e.g. $n=8$, $r=3$: $\approx7.73<8$). True as a
  statement about the coefficient of $b$. See the caveat in Section 4 on the additive term.

## 4. Counterexample attempts / scope

- Degenerate inputs tried by hand, all consistent with the statement:
  $n=1$ ($|+\rangle,|0\rangle,|{+i}\rangle$): $V_0=\{0,(X,Z)\}$, $V_1=\{0\}$, $r=0$, $\widetilde D_j=2$,
  rank bound $2r\ge-1$; clause 2 vacuous ($\mu_1=0$). Codes $X_1,Z_1,Z_2$ on $n=2$ ($D_j=2$):
  $V_0=\{0\}$, $\widetilde D_j=4\le16$. Three copies of $|0^n\rangle$: $Q\equiv0$, $r=0$, $\mu_1=0$,
  bounds hold trivially. No step fails.
- The identity holds for every $x\in S_-$ including the zero projectors; nothing requires
  $Q_{g_1}Q_{g_2}\neq0$.
- Caveat (not a gap in the Statement as written, but important for any use): clause 4's
  "branching factor" is the coefficient of $b$ only. At $\eta=2^{-r/2}$ the additive term is
  $C(r,\eta)\sum_j\widetilde D_j\ge3(1+2^{r/2})\cdot3>9\cdot2^{r/2}$, i.e. $2^{\Theta(n)}$ (about
  $2^{n/4}$ for the general-position triples). In a recursion $b_{\rm new}\le(4+o(1))b+A$ this
  additive term is not negligible: for $T^{\otimes n}$-type targets with $\xi\approx2^{0.228n}$ it
  already exceeds the extent. Any fixed $\eta$ keeps $A=O(1/\eta)$ but makes the factor $4(1+\eta)$;
  "$4+o(1)$ with bounded additive term" is not what is proved, and the card does not claim it.
  Downstream cards that cite clause 4 as a per-state $2^{2/3}$ step must carry this trade-off.
- Minor: `uses` lists S2301 and S4270, which the proof does not invoke (S4270 appears only in the
  source's parenthetical; S4271 is what the $b'=4b_{\mathrm{fs}}$ example actually rests on and is
  listed). Not a correctness issue.

## 5. Conclusion

Every clause checks by hand: the symplectic linearity, the quadratic form and its radical, the
$\widetilde D_j$ and $2r$ bounds (including the $\min_j$ permutation, which the source only
asserted and which I verified), the exact operator identity and the values of $\mu_1$, the
Jensen/Cauchy-Schwarz norm inequality with the exact constant $C(r,\eta)$, the full-support
variant, and all three example triples (with $r$ computed exactly for two of them). The only
reservation is interpretive: the "branching factor $4+O(2^{-r/2})$" of clause 4 is the coefficient
of $b$, paid for by an additive term of order $2^{r/2}$.

Verdict: Correct
