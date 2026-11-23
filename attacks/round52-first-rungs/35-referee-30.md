# Line 35 (round 52, wave 3): referee of line 30 (adaptive W-stability)

Status: DONE. Lemma 1 (S33530), Proposition 2 (S33531), Theorem 3 and Corollary 4 (S33532), Corollary 5 (S33533), Lemma 6 and Example 7 (S33534), Lemma 8 and Theorem 9 (S33535): all Correct, with two Description fixes. Proposition 10: both implications Correct, but S33536 joins two alternative hypotheses in one card. S33538 (L2$_\epsilon$) is FALSE: counterexample card S33680. Split-off reduction S33537 ⇒ S33230: card S33681. S33537 is well-posed and open.

Object: `30-adaptive-w-stability.md`, cards `cards-30/` S33530–S33538. Fix cards (if any): `cards-35/`, ids S33680–S33709.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave3.md`; route file `30-adaptive-w-stability.md`; cards S33530–S33538.
- Background: `cards-09/` S33000, S33001, S33003; `09-w-stability-proof.md` Section 1.5; `cards-11/` S33060, S33065; `cards-20/S33171`; `cards-13/S33122`; `cards-23/S33230`; `cards-29/` S33504, S33505.
- Ledger: S4522, S4481, S4532 (E(6) <= 7, refereed), S0039; `ledger/README.md` (reduction protocol), `ledger/TEMPLATE.md`.

## 1 Verdicts

### 1.1 S33530 (Lemma 1): Correct

Checked every step independently.

- (F2). For $q=(a,b)$, $a\ne0$, permute so $a_m=1$. For $x_m=0$, $x+a$ has last bit $1$, so $\mathbf 1_{E_m}(x+a)=1$ iff $x=a+e_m=\bar a$. Hence $(\Pi_{\pm\sigma_q}\mathbf 1_{E_m})|_{x_m=0}=\frac12(\mathbf 1_{E_{m-1}}+c\,\delta_{\bar a})$, $|c|=1$. If $\bar a=0$, S33171 (any $\zeta$, all weights $1$) gives $\ge\lceil(m-1)/2\rceil$. If $\bar a\ne0$, restricting $x_j=0$ for one $j\in\operatorname{supp}\bar a$ removes $\delta_{\bar a}$ and $e_j$ and leaves $\frac12\mathbf 1_{E_{m-2}}$, rank $\lceil m/2\rceil-1$. A weight-one $\bar a=e_j$ (where $1+c$ may vanish) is covered by the same restriction. At $m=3$ both branches are nonzero, so (a) is not vacuous there.
- (a). $\Pi_{-\epsilon\sigma_q}$ kills $t,t'$ and sends the others to multiples of stabilizer states or $0$, so the rank drops to $\le\lceil m/2\rceil-2$. This contradicts (F2). Only $|S|=\lceil m/2\rceil$ is used, not linear independence.
- Gauss sum. On $B$ in affine coordinates, $\bar tt'=\kappa i^{r}$ with $r=\sum c_jy_j+2Q(y)$. Write $\overline{y\oplus u}=y+u-2yu$; then $r(y\oplus u)-r(y)=c_u+2\ell_u(y)$, where $\ell_u(y)=B_Q(y,u)+\sum_j(c_j\bmod2)u_jy_j$ is bilinear in $(y,u)$. So $R=\{u:\ell_u\equiv0\}$ is a subspace. On $R$, $c_{u\oplus v}=c_u+c_v$, so $u\mapsto i^{c_u}$ is a $\pm1$ character and $|\sum i^r|^2\in\{2^\beta|R|,0\}$. Correct.
- $R=X(M)$. For $v\in V_t$, $(v,b)\in L_t$ iff $b|_{V_t}$ equals the linear part of $\lambda^t_v$. A common $b$ exists iff the two functionals agree on $V_t\cap V_{t'}$ (extend from $V_t+V_{t'}$). The difference of the two linear parts is $\ell_u$. Also $X(M)\subseteq V_t\cap V_{t'}=V_B$ automatically. Correct.
- Sign step. For $q\in M$: $\langle t,t'\rangle=\epsilon\langle\sigma_qt,t'\rangle=\epsilon\langle t,\sigma_qt'\rangle=\epsilon\epsilon'\langle t,t'\rangle$. So non-orthogonal terms have equal signs on $M$, and by (a) $X(M)=0$. Then $|R|=1$ and $|\langle t,t'\rangle|=2^{\beta/2}$. Since $\beta\le\min(d_t,d_{t'})$, $\beta-d_t-d_{t'}\le-\max(d_t,d_{t'})$. The card's last sentence is the same bound with the norms $2^{d/2}$ written out.
- Tests. Pairings: disjoint supports, and $X(M)=0$ by inspection. $W_4$ block $\frac12(\mathbf 1_{O_4}+(-1)^{e_2}\mathbf 1_{O_4})$: overlap $4-4=0$; also $X^{1111}$ has opposite signs on the two terms, as (a) requires. 5-gadget pair on $O_5$: $5-10+1=-4$, and $|{-4}|=16^{1/2}$. Its common Lagrangian has $X$-part $V\cap V^\perp=\{0\}$ ($V$ = even words of $\mathbb F_2^5$, $V^\perp=\{0,\mathbf 1\}$), as (b) says. $W_3=\mathbf 1_{O_3}-\delta_{111}$: overlap $1=|\{111\}|^{1/2}$, the equality case.

### 1.2 S33531 (Proposition 2): Correct

- (F1). $E_m$ is affinely independent, so $|A\cap E_m|\le d+1$, and $|\langle\hat W,\hat t\rangle|=m^{-1/2}2^{-d/2}|\sum_{A\cap E}t|$.
- (i). Cauchy–Schwarz on $1=\sum_t\hat c_t\langle\hat W,\hat t\rangle$. Correct for every representation, independent or not.
- (ii). We have $\sum_{t\ne t'}|\hat c_t||\hat c_{t'}|g_{tt'}\le\sum_t|\hat c_t|^2\sum_{t'\ne t}g_{tt'}$ (AM–GM and $g$ symmetric). Correct.
- (iii). $f(d)=(d+1)^22^{-d}$ satisfies $f(d+1)\le f(d)$ iff $\frac{d+2}{d+1}\le\sqrt2$, i.e. $d\ge2$. Values: $f(1)=2<f(2)=\frac94$, so the hypothesis $D\ge2$ is needed and is stated. Correct.
- (iv). Terms with $d_t\ge w+1\ge2$ give at most $f(w+1)$ each; terms with $d_t\le w$ give at most $(w+1)^22^{-d_t}$. Correct for $w\ge1$.
- Calibration. Checked by hand. Pairings: $\hat W=\sum\sqrt{2/m}\,\hat t_i$, so $\|\hat c\|^2=1$. A $W_4$ block: $\hat c=\frac{\sqrt8}4$ twice, block weight $\frac4m$, total $1$. The $W_6$ gadget decomposition: $2\cdot\frac46+\frac26=\frac53$. This equals the stated formula at $H=1$, which is evaluated at $m+1=6$.
- Remark. Every admissible constant satisfies $C\ge1$: pairing decompositions are optimal and have the unique representation with $\|\hat c\|^2=1$. So the thresholds of Proposition 10 always have $w\ge5$, where (iii) and (iv) apply.

### 1.3 S33532 (Theorem 3, Corollary 4): Correct

- Gram row sums. Take a non-orthogonal pair with a high member. By S33530, its normalized overlap is $\le2^{-\max(d,d')/2}\le2^{-D/2}$. Low–low pairs contribute $0$ by (H1). So the row sum is $\le2^{D/2-1}\cdot2^{-D/2}=\frac12$, and S33531(ii) gives $\|\hat c\|^2\le2$. Then (i) gives $\sum_t|A_t\cap E|^22^{-d_t}\ge\frac m2$.
- High part. $f(D)\le f(7)=\frac{64}{128}=\frac12$ for $D\ge7$, and $|S|\le\frac{m+1}2$. So the low part is $\ge\frac m2-\frac{m+1}4=\frac{m-1}4>0$. Correct.
- Corollary 4. With all terms high, (H1) is vacuous. Each term has $\le\lceil m/2\rceil-1\le\frac{m-1}2$ partners, and $\frac{m-1}2\le2^{D/2-1}$ iff $D\ge2\log_2(m-1)$. At $m=2$, $D=7$ and there are no pairs. Then $\mathrm{ex}_w(m)\ge1$ for $w+1\ge D_m$, since $\mathrm{ex}_w$ (S33060) asks for dimensions $>w$. Correct.
- Tests. Pairings and $W_4$ blocks satisfy (H1) and (H2) with no partners, and the low mass is $m\ge\frac{m-1}4$. The 5-gadget families violate (H1): the two dimension-4 terms of a gadget overlap. So Theorem 3 does not apply to them, and Corollary 4 is consistent with them (all terms have dimension $\le4$).
- Wording (no fix card). In the card, "Consequently every such $S$" means every set of $\lceil m/2\rceil$ stabilizer states spanning $W_m$, without (H1) and (H2). The Description should say so, to rule out the weaker reading.
- Sharper use, same proof (PROVED here). Combine S33531(i) and (ii) without the separate halves: an optimal decomposition with all $d_t\ge D$ needs $\frac{m}{|S|\,g(D)}\le\bigl(1-(|S|-1)2^{-D/2}\bigr)^{-1}$, where $g(D)=\min(D+1,m)^22^{-D}$. At $m=6$, $D=5$: the left side is $\ge6/(3\cdot\frac{36}{32})=1.78$ and the right side is $\le(1-2^{-3/2})^{-1}=1.55$. So $W_6$ has no optimal decomposition by terms of dimension $\ge5$, with any supports. Line 29 has more (S33505(b): a term of dimension $\le3$).

### 1.3 S33532 (Theorem 3, Corollary 4)

### 1.4 S33533 (Corollary 5): Statement Correct; one Description claim needs a different proof

- Setup. For even $a$, $1_{E_a}=\sum c_t\tau_t-\sum\lambda_p\delta_p$. Pairing the $b$ points (relative phases in $\{\pm1,\pm i\}$) gives $\frac b2$ two-point stabilizer states, $\frac a2$ terms in all. For odd $a$: $\tau\otimes|0\rangle$, plus pairs from $P\times0\cup\{e_{a+1}\}$, gives $\frac{a+1}2$ terms. Both are optimal (S0030), so S33530 applies to every pair. Correct.
- (a). Two-point states have dimension $1<D$ and pairwise disjoint supports, so (H1) holds. Gadget terms have $d\ge D$. Each term has at most $\lceil m/2\rceil-1\le\frac{a-1}2$ partners, so (H2) holds if $a\le2^{D/2}$. The low part of Theorem 3 is $0$ (even $a$: $P\cap E_a=\emptyset$) or $\frac12$ (odd $a$: one pair contains $e_{a+1}$). Since $D\le a$, we have $m\ge7$ and $\frac{m-1}4\ge\frac32>\frac12$, a contradiction. Correct.
- (b). On a common flat $A$: $E_a\subseteq\operatorname{supp}g\subseteq A$, so $a\le D'+1$. S33530 gives overlaps in $\{0,2^{D'/2}\}$. Cauchy–Schwarz gives $\|c\|^2\ge\frac1s$, and the Gram bound gives $\|g\|^2\ge(2^{D'}-(s-1)2^{D'/2})\|c\|^2$. Rechecked the arithmetic: $18+11.3<32$ at $D'=5$; $24.5+20<64$ at $D'=6$; for $D'\ge7$, $\frac{(D'+1)^2}2\le\frac{2^{D'}}4$ and $D'-1\le2^{D'/2}$. At $D'=4$ I listed all $(a,b)$ with $a\le5$: only $(5,1)$ has $s(a+b)+4(s-1)\ge16$, with equality $12+4$. Correct.
- Comparison with line 29 (S33504: $D\le F(s-1)+2\le2s-4$). The two results are consistent and bound different things: S33504 bounds the number of terms $s$, (a) bounds the number of qubits $a$. At $D=7$, (a) gives $a\ge12$. S33504 gives $s\ge6$ (since $2s-4\ge7$) and hence only $a\ge12$ as well. For large $D$, (a) is exponentially stronger in $a$. Neither result implies the other: (a) says nothing about $s$ when $b$ is large.
- Fix (Description only, no card). "(b) ... excludes $(6,0,5)$ without S4522" does not follow from (b). A $(6,0,5)$-gadget need not have one common support: its three terms lie on 5-flats or on $\mathbb F_2^6$. Example: the three hyperplanes $\{f_1=c_1\},\{f_2=c_2\},\{f_1+f_2=c_1+c_2+1\}$ cover each point of their union exactly twice. The claim is still true, by the sharper Gram combination at the end of 1.3 ($1.78>1.55$), and by S33504 ($s=3\Rightarrow D\le4$) and S33505(b) of line 29. The Description should cite one of these instead of (b).

### 1.5 S33536, S33537, S33538 (Proposition 10, L2 statements)

**S33536: both implications are Correct, but the card is wired wrongly.**
- (a). Suppose all $d_t\ge w+1$ and $|S|\le\lceil m/2\rceil+K\le m$ (true for $m\ge2K+2$). Then S33531(i) gives $m\le C|S|f(w+1)<m$. The step uses $w+1\ge2$; since $C\ge1$ (1.2), $w\ge5$. Correct.
- (b). Apply S33531(iv) with $|S|\le(\frac12+\epsilon')m\le m$ and $f(w_C+1)\le\frac1{2C}$. This gives $\eta=\frac1{2C(w_C+1)^2}$. Correct.
- Wiring. The card has `assumes: [S33537, S33538]` and `concludes: [S33230, S33122]`. In `ledger/README.md`, `assumes` is a joint hypothesis, and "two alternative hypotheses are two cards". S33538 implies S33537, so the joint hypothesis is just S33538, and S33538 is false (below). As wired, the valid part (a) would hang on a false hypothesis.
- Fix: card S33681 (reduction S33537 ⇒ S33230, part (a) alone). Deprecate S33536 with `superseded_by: S33681`. Record in History that (b) is a correct implication from the refuted S33538 (S33680), so it gives nothing.

**S33538 (L2$_\epsilon$): Wrong, refuted (card S33680, PROVED below).** For every $\epsilon>0$ and every $C$ it fails, even for minimal (hence linearly independent) decompositions, while WM holds on the counterexample. The idea: spend the linear excess on cancellation gadgets that are cheap in terms but expensive in $\ell^2$, and keep linearly many pairings.

Construction. Let $m$ be even and $k\ge1$. By S4532, $\delta_0$ on $\mathbb F_2^{6k}$ is a combination of $q\le7^k$ full-support real quadratic phases $h_j$ (the tensor phases; pass to a minimal subfamily spanning $\delta_0$). Pairs $\pi_i=\{2i-1,2i\}$. Choose $r$ pairs $\pi_1,\dots,\pi_r$ to replace and a set $Q$ of $6k$ coordinates inside the other pairs (possible if $m-2r\ge6k$). Put
$$u_{ij}=(|01\rangle+|10\rangle)_{\pi_i}\otimes h_j^{(Q)}\otimes|0\rangle_{\text{rest}},\qquad S'=\{p_l:l>r\}\cup\{u_{ij}\},$$
where $p_l$ is the pairing state on $\pi_l$. Each $u_{ij}$ is a stabilizer state of support dimension $6k+1$, and $p_i=\sum_jc_ju_{ij}$ because $e_{2i-1},e_{2i}$ vanish on $Q$. So $W_m\in\operatorname{span}S'$ and $|S'|=\frac m2+r(q-1)$.

Disjoint supports. $U_i=\operatorname{supp}u_{ij}$ consists of the $x$ with $x_{\pi_i}\in\{01,10\}$, $x_Q$ arbitrary, and all other bits $0$. For $i'\ne i$, $\pi_{i'}$ lies outside $Q\cup\pi_i$, so $x_{\pi_{i'}}=00$ on $U_i$. Hence the $U_i$ are pairwise disjoint and disjoint from every $\operatorname{supp}p_l$. Restrict any representation $\hat W=\sum a_l\hat p_l+\sum b_{ij}\hat u_{ij}$ to $U_i$. This gives $y_i:=m^{-1/2}(\delta_{e_{2i-1}}+\delta_{e_{2i}})=\sum_jb_{ij}\hat u_{ij}$, with $|\langle y_i,\hat u_{ij}\rangle|\le m^{-1/2}\cdot2\cdot2^{-(6k+1)/2}$. Cauchy–Schwarz on $\frac2m=\sum_jb_{ij}\langle y_i,\hat u_{ij}\rangle$ gives
$$\textstyle\sum_j|b_{ij}|^2\ \ge\ \frac2m\cdot\frac{2^{6k}}q\ \ge\ \frac2m\bigl(\frac{64}7\bigr)^k .$$
With $r=\lfloor\epsilon m/(7^k-1)\rfloor$, every representation has $\|\hat c\|_2^2\ge\frac{2r}m(\frac{64}7)^k\to\frac{2\epsilon\,(64/7)^k}{7^k-1}\ge2\epsilon(\frac{64}{49})^k$ as $m\to\infty$, and $|S'|\le(\frac12+\epsilon)m$. Choose $k$ with $2\epsilon(64/49)^k>2C$. For all large even $m$, (L2$_\epsilon$) then fails with $C$. Every $p_l$ and every $u_{ij}$ is needed (disjoint supports and minimality of $\{h_j\}$), so $S'$ is minimal. $S'$ has $\ge\frac m2-\epsilon m$ dimension-$1$ terms, so WM holds for it.

Consequences. The Description of S33538 ("known families satisfy it with $C\le2$") and the route file's "Status of (L2)" are wrong for padded families. Proposition 10(b) is a true implication from a false hypothesis. Any linear-excess coefficient form must allow $\Theta(\epsilon m)$ terms with unbounded $\ell^2$ mass that carry little overlap with $\hat W$. Here the $u_{ij}$ carry total overlap $\sum_i\langle\hat W,y_i\rangle=\frac{2r}m=O(\epsilon7^{-k})$. I do not propose a repaired linear-excess statement; WM (S33122) itself is the honest form.

**S33537 (L2$_K$): well-posed, open; not refuted by this.** At fixed $K$, a local gadget on $q\le K+1$ terms has a bounded dimension gap. For one support this is $E(n)\ge\frac n2+1$ (S0039, S0068); for several supports it is $F(q)\le2q-4$ (S33501, line 29, unrefereed). So the Cauchy–Schwarz pump of S33680 yields only $O(K2^{2K}/m)\to0$ at bounded excess. (This is a heuristic about this construction, not a proof of anything.) A refutation would have to be global, at scale $\Theta(m)$, and that is the question itself. Every valid $C$ is $\ge1$ (pairings). The Description's sentence that the case $K=0$ holds with $C=2$ under (H1), (H2) is correct (proof of S33532). No issue with the statement or the Description.

### 1.6 S33534 (Lemma 6, Example 7): Correct

- Kill multiplicity. S33065(i) gives at most $K+1$ terms per signed $q$ with $X(q)\ne0$. At $m=2$ this is trivial, since $|S|=K+1$. So each $(q,\text{sign of }t)$ is shared by at most $K$ other terms.
- Sign step and overlap. The sign step of S33530 uses only $\langle t,t'\rangle\ne0$, so it holds at any excess. The Gauss-sum part of S33530 holds at any excess: $|\langle t,t'\rangle|^2=2^{\beta+\rho}$ with $\rho=\dim X(M)$. Also $M\cap L_Z=\{(0,b):b\perp V_t+V_{t'}\}$ has dimension $m-d_t-d_{t'}+\beta$. Hence $|\langle\hat t,\hat t'\rangle|^2=|M|/2^m$. Correct (the standard formula).
- Count. $|Q_t|=2^m-2^{m-d_t}$. A non-orthogonal $t'$ shares the $|M|(1-2^{-\rho})$ elements of $M\setminus L_Z$ with their signs. Double counting gives $\sum_{t'}|\langle\hat t,\hat t'\rangle|^2(1-2^{-\rho})\le K(1-2^{-d_t})$, and $1-2^{-\rho}\ge\frac12$ on $N_t$. Correct.
- Example 7. Take $t=\frac12\mathbf 1_{O_5}\otimes|0\rangle$ and $t_1=\frac12\mathbf 1_{O_5}\otimes(|0\rangle+|1\rangle)$ (dimension 5), $t_2=\frac12\mathbf 1_{O_5}\otimes|1\rangle$ (dimension 4), so $t=t_1-t_2$. Then $\langle\hat t_1,\hat t_2\rangle=16/(\sqrt{32}\cdot4)=2^{-1/2}$. The Pauli $X^v$ ($v$ an even word on qubits $1..5$) fixes both with sign $+$, so $t_2\in N_{t_1}$. Extend by pairings and a singleton on qubits $7..m$: $4+\lceil\frac{m-6}2\rceil=\lceil\frac m2\rceil+1$ terms, so $K=1$. The normalized coefficients become $\sqrt2\hat c_t$ and $-\hat c_t$. Correct.
- Title wording. "Sharp in order" is shown only at $K=1$ (squared overlap $\frac12$ against the bound $2(1-2^{-5})$). Nothing is shown about the growth in $K$. The Statement claims only the $K=1$ example, so no fix is needed.

### 1.7 S33535 (Lemma 8, Theorem 9): Correct (logical soundness checked)

- Lemma 8. If $g_A\equiv0$, then $S\setminus S_A$ spans $W_m$, against minimality. Off $E_m$ and off the other supports only $S_A$ contributes, so $g_A=0$ there. This gives the upper bound $d_A+1+\mathrm{ov}(A)$. The lower bound is S4103(3a) (refereed); the terms with support exactly $A$ are Clifford phases on $A$. Correct.
- Theorem 9(a). $d+1+2^{(1-\theta)d}\le(d+2)2^{(1-\theta)d}$, so $12\sqrt{s\log_2(2s)}\ge\theta d-\log_2(d+2)$. Since $s\mapsto\sqrt{s\log_2 2s}$ is increasing, $s_A\le d_A$ contradicts the choice of $D_\theta$. Correct. Numerical check $D_{1/2}\le10^4$: $5000>12\sqrt{10^4\cdot14.29}+13.3\approx4549$, and the gap grows (derivative $\frac12$ against about $0.25$). Correct.
- (b). Every point of $E_m$ lies in some support. Points outside $U_{\mathcal R}$ lie in light flats, and $\sum_{\text{light}}(d_A+1)\ge\sum_{\text{light}}|A\cap E_m|$. Correct.
- (c). With one common support, $\operatorname{supp}g=E_m$ and $d_A\ge m-1$, so $12\sqrt{s\log_2 2s}\ge m-1-\log_2(m+1)$. Correct.
- Description fix (no card). S33532's Description and route Section 1.4 say that before this work $\mathrm{ex}_w(m)\ge1$ was known "for $w\ge m-2$ (Sinha–Lovitz, Theorem 9(c))". Theorem 9(c) needs all terms on one support. Terms of dimension $\ge m-1$ can sit on different hyperplanes and on $\mathbb F_2^m$. So that prior-knowledge claim covers only the single-support case. For $m\ge8$ the general statement does follow from Corollary 4 ($D_m\le m-1$).

## 2 Fix cards

- **S33680** (`cards-35/`, PROVED here, NORM-BASED). Refutes S33538: for every $\epsilon,C$ and all large even $m$, there are minimal decompositions of $W_m$ with $\le(\frac12+\epsilon)m$ terms, $\ge(\frac12-\epsilon)m$ pairings, and $\|\hat c\|^2>C$ for the unique representation. Input: S4532 ($E(6)\le7$, refereed). Proposed: set S33538 to `refuted` and cite S33680 in its History.
- **S33681** (`cards-35/`, PROVED). The reduction S33537 ⇒ S33230 (Proposition 10(a)) in a card of its own. Proposed: deprecate S33536 with `superseded_by: S33681` and record in History that (b) is vacuous by S33680.
- Description-only fixes, no card needed:
  - S33533 (and line 09 Remark 1.5, which has the same "i.e."): "$(6,0,5)$ excluded" does not follow from part (b), because the supports need not coincide. It follows from the sharper Gram combination in 1.3, or from S33504 and S33505(b).
  - S33532: "before this, $\mathrm{ex}_w(m)\ge1$ for $w\ge m-2$" covers only the single-support case. Also, "every such $S$" means without (H1) and (H2).
  - S33538 and route Section 1.8: "holds on every known family" is false for padded families.

Not checked: the novelty claims against the literature, beyond the cards cited.

## Hand-back

File `attacks/round52-first-rungs/35-referee-30.md`; fix cards in `cards-35/`: S33680, S33681 (S33682–S33709 unused).
- S33530 (Lemma 1): **Correct.** (F2), the double-kill step, the Gauss sum, $R=X(M)$ and the sign step all rechecked. Tested on pairings, $W_4$ blocks, the 5-gadget pair (equality $|5-10+1|=4$), $W_3$, and a cross-level pair of the $5^H$ family.
- S33531 (Proposition 2): **Correct.** $(d+1)^22^{-d}$ is nonincreasing only from $d=2$, and that is what is assumed. Every admissible $C$ is $\ge1$.
- S33532 (Theorem 3, Corollary 4): **Correct.** Wording: "every such $S$" means without (H1), (H2). The "before this ... $w\ge m-2$" remark covers only one common support.
- S33533 (Corollary 5): **Correct** as stated. Description fix: "(b) excludes $(6,0,5)$" fails because the supports need not coincide. The claim is still true by the unseparated Gram bound ($1.78>1.55$ at $m=6$, $D=5$) and by S33504, S33505(b). Consistent with line 29: (a) bounds the qubits $a$, S33504 bounds the terms $s$.
- S33536 (Proposition 10): both implications **Correct**. But the card lists two alternative hypotheses jointly, against the ledger protocol, and one of them is false. Fix: S33681 (S33537 ⇒ S33230 alone); deprecate S33536 in its favour.
- S33538 (L2$_\epsilon$): **Wrong (refuted), card S33680.** Replace $\epsilon m/7^k$ pairings by $(|01\rangle+|10\rangle)\otimes\delta_0^{(6k)}$, expanded in the $7^k$ full-support phases of S4532. The supports are disjoint, so Cauchy–Schwarz forces $\|\hat c\|^2\ge\epsilon(64/49)^k\to\infty$, for minimal decompositions with $\le(\frac12+\epsilon)m$ terms. WM still holds on them. So Proposition 10(b) is vacuous, and the line's route through (L2$_\epsilon$) to WM, R1, R2 is closed.
- S33537 (L2$_K$): well-posed, open. The pump gives $O(1/m)$ at bounded excess.
- S33534 (Lemma 6, Example 7): **Correct.** Only the $K=1$ example is shown; nothing on growth in $K$.
- S33535 (Lemma 8, Theorem 9): **Correct** (logic, inequalities, $D_{1/2}\le10^4$). Lemma 8's lower bound is from S4103(3a).
- Not checked: novelty against the literature.
