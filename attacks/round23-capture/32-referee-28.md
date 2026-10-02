# Referee 32: route 28 (creeping drift, `28-creeping.md`)

**Status (2026-09-27): DONE; see Hand-back.** No Wrong verdict on any theorem, but one sentence is refuted as literally stated. The "Hence" of Thm 2.2, and the §0 and Hand-back summaries of it, drop the non-nesting hypothesis. A nested chain of codimension-1 flats with equal phases is an interval chain without zigzags, and it has $\lambda_{\min}\to(1-2^{-1/2})/(1+2^{-1/2})=0.1716<\tfrac14$. The theorem body is right, and so is Cor 2.3, which is never nested. Everything else is Correct or Correct after small fixes. Prop 4.3 needs an end-cell fix; Cor 2.3 says "$\pi_i=\tfrac14$ exactly" where it should say "$\ge\tfrac14$". The Prop 4.2 "Consequence" and the "never seeds Thm 6.1" sentence rest on Sketches.

Referee: agent 32. I use what has been refereed: 03 Lemma 2.1 (private Gram), 21 Lemma 1.1 (class additivity), 21 Lemma 1.2 (fidelity of a flat vector), 25 Thm 4.1/Lemma 4.2 as verified by 31, and the Gauss modulus lemma (15 §(5), 21 Lemma 2.1). Notation is 28's.

## (1) §2: Lemma 2.1, Thm 2.2, Cor 2.3, Cor 2.4

### Lemma 2.1 (block private mass). Verdict: Correct
- Take any decomposition $x=\sum_Cx_C$. The $P_C$ are disjoint, so $\lVert x\rVert^2\ge\sum_C\lVert\mathbf 1_{P_C}x\rVert^2$. On $P_C$ only $x_C$ survives, so this is $\sum_C\lVert\mathbf 1_{P_C}x_C\rVert^2\ge\sum\pi_C\lVert x_C\rVert^2$.
- The capture bound is Cauchy–Schwarz with weights $\pi_C$. This is correct, and it holds for every decomposition, which Thm 3.1 needs.

### Thm 2.2 (interval chains). Verdict: body Correct; the "Hence" sentence is Wrong as literally stated (fix: add non-nesting)
*Core (the coordinator's check, re-done).*
- If $j<i-1$, then $j<i-1<i$ gives $A_j\cap A_i\subseteq A_{i-1}$, so $A_j\cap A_i\subseteq H_i^-$. The case $j=i-1$ is trivial. Symmetrically, the traces of the $A_j$ with $j>i$ lie in $H_i^+$.
- So $A_i\setminus\bigcup_{j\ne i}A_j=A_i\setminus(H_i^-\cup H_i^+)$, the exact private set.
- A proper affine subflat has fraction $\le\tfrac12$, and fractions are powers of $2$. So either one trace has fraction $\le\tfrac14$ (then $\pi\ge\tfrac14$), or both are hyperplanes.

*Edge cases asked about.*
- **Non-parallel hyperplanes.** Two distinct affine hyperplanes of $A_i$ are either parallel, and then disjoint and complementary, or non-parallel. Non-parallel ones always meet, in a codimension-2 flat, so the union is $\tfrac34$ and $\pi=\tfrac14$ exactly. Equal hyperplanes give $\pi=\tfrac12$. The only case left is the parallel one, which is the zigzag. The case split is exhaustive.
- **Affine offsets.** Nothing in the proof uses linearity. Correct.
- **Empty traces.** If $H_i^-=\emptyset$ (an end piece, or a non-meeting neighbour), then every $A_j$ with $j<i$ misses $A_i$, and $\pi_i\ge\tfrac12$ provided $H_i^+\ne A_i$. Correct.
- **Nesting (a neighbour trace equal to all of $A_i$).** The theorem excludes it ("$A_i\not\subseteq A_{i\pm1}$"), rightly, since then $\pi_i=0$. But the next sentence, "Hence, if no piece is a zigzag, $\lambda_{\min}(G)\ge\tfrac14$ for every choice of phases", drops that hypothesis. §0 item 2 and Hand-back item 2 drop it as well ("a piece whose two neighbour traces are not complementary hyperplanes has private fraction $\ge\tfrac14$").

**Counterexample to the literal "Hence" (Proved).**
- Take $A_1\subset A_2\subset\dots\subset A_L$ linear, with $\dim A_{i+1}=\dim A_i+1$, and all phases $1$.
- It is an interval chain: $A_i\cap A_k=A_i\subseteq A_j$.
- No piece is a zigzag. $H_i^+=A_i$ is not a hyperplane of $A_i$, and $H_i^-=A_{i-1}$ is a hyperplane of it. The two are not disjoint.
- The Gram is $G_{ij}=2^{-\lvert i-j\rvert/2}$, which is KMS with $r=2^{-1/2}$. So $\lambda_{\min}\to(1-r)/(1+r)=0.1716<\tfrac14$. In fact every $\pi_i=0$ except $\pi_L=\tfrac12$.

**Fix.** Define the exceptional set as "zigzag or nested": $A_i\subseteq A_{i-1}$ or $A_i\subseteq A_{i+1}$. With that, the Gram and capture conclusions follow exactly as written, via 03 Lemma 2.1 with singletons. This matters downstream: route 25's window (W) families, the nested ladders, are interval chains, and they must stay outside the theorem.

*Gram and capture.* 03 Lemma 2.1 gives $G\succeq\mathrm{diag}(\pi_i)$. With $\kappa_i=\lvert\langle\tau_i,u'\rangle\rvert^2=F_i$, 28's Lemma 2.1 gives $\mathrm{cap}\le\sum F_i/\pi_i\le4\sum F_i$. Correct, once no piece is nested. Only $\lvert\tau_i\rvert$ is used, so any phases are allowed, stabilizer or not. Correct.

### Cor 2.3 (monotone coordinate-window chains). Verdict: Correct after one wording fix ("$=\tfrac14$ exactly" becomes "$\ge\tfrac14$")
*Consistency step (checked in detail).*
- For flats $p+V_W$ and $p'+V_{W'}$: they meet iff $p(s)=p'(s)$ for all $s\notin W\cup W'$.
- Claim: $p_j(s)=p_{j'}(s)$ whenever $r_j,r_{j'}<s$. Take $j<j'$. Every $t\in[j,j']$ has $r_t\le r_{j'}<s$, so $s\notin W_t\cup W_{t+1}$ for $t<j'$. Consecutive intersection then gives $p_t(s)=p_{t+1}(s)$. This defines $a_s$.
- The claim with $l_j,l_{j'}>s$ is symmetric: intermediate $t$ have $l_t\ge l_j>s$. This defines $b_s$.
- Correct. Only the strict monotonicity of $l$ and $r$ is used. Widths and steps are otherwise free.

*Interval property.* Take $x\in A_i\cap A_k$ with $i<j<k$, and $s\notin W_j$. Since $W_j$ is an interval, $s<l_j$ or $s>r_j$.
- If $s<l_j$: then $s<l_k$, so $x_s=p_k(s)=b_s=p_j(s)$.
- If $s>r_j$: then $s>r_i$, so $x_s=a_s=p_j(s)$.
- Correct.

*Traces.*
- $H_i^-$ is the set of $x\in A_i$ with $x_s=a_s$ for $s\in S^-:=W_i\cap(r_{i-1},r_i]$.
- $H_i^+$ is the set with $x_s=b_s$ for $s\in S^+:=W_i\cap[l_i,l_{i+1})$.
- Both $S^\pm$ are nonempty, since $r_i\in S^-$ and $l_i\in S^+$. So no piece is nested. This also settles the non-nesting hypothesis I added to Thm 2.2.
- 28's formula writes $r_{i-1}<s\le r_i$ without intersecting with $W_i$. The extra $s<l_i$ (when windows are disjoint) are automatically consistent, as the consistency step shows. Harmless.
- **Direct proof.** The set $\{x_{r_i}\ne a_{r_i},\ x_{l_i}\ne b_{l_i}\}$ avoids both traces and has fraction exactly $\tfrac14$, since $r_i\ne l_i$. This needs neither Thm 2.2's case analysis nor the "disjoint when both are hyperplanes" remark. It is the cleanest proof.

*Wording.*
- "Every piece has $\pi_i=\tfrac14$ exactly" is false in general. End pieces have $\pi\ge\tfrac12$. A step of $2$ on one side gives, for example, $\pi=1-\tfrac12-\tfrac14+\tfrac18=\tfrac38$.
- Equality holds iff $S^-=\{r_i\}$ and $S^+=\{l_i\}$ (unit steps on both sides of piece $i$). Replace "$=$" by "$\ge$".
- The hypothesis $r_i>l_i$ (width $\ge2$) is necessary. For width-1 windows with $a_s\ne b_s$ the piece is a genuine zigzag.

### Cor 2.4 (cluster level, arbitrary thickening and frames). Verdict: Correct, with two remarks
- *$y$-uniformity of glued thickened clusters.* $x=\sum_fc_f\tau_f=2^{-(m+1)/2}Q_C(y,z)\mathbf 1_{A_C}(y)g(z)$ with $g=\sum c_f\mathbf 1_{\{0,f\}}$. Since $\lvert Q_C\rvert=1$, $\lvert x\rvert^2=2^{-(m+1)}\mathbf 1_{A_C}(y)\lvert g(z)\rvert^2$, whose $y$-marginal is constant on $A_C$. Correct for **any** $L_C$ and any frame, **provided the frame is common to the cluster**. If the pieces of a cluster carried different phases, $x(y,0)=\sum_fc_f\omega_f(y,0)$ would depend on $y$ and uniformity would fail. 28 states "glued by frames", so this is consistent.
- *The single-piece example.* "Fibres over its $y$-projection are translates of one subspace" is automatic for every affine flat. So every single stabilizer piece is $y$-uniform. This is not an error, only a vacuous hypothesis.
- *Proof.* $P_C$ is disjoint from the $y$-support of every other class, and uniformity gives $\lVert\mathbf 1_{P_C}x\rVert^2=\pi_C\lVert x\rVert^2$ exactly. Correct.
- **Remark 1 (non-nesting again).** "An interval chain without zigzags" must also exclude nesting at the $y$-level, which the fix above does.
- **Remark 2 (a real limitation).** Two classes on the **same** $y$-flat (e.g. two differently framed clusters on one window, which is natural in 25's multi-frame assignments) are mutually nested, so $\pi=0$. Merging them into one class breaks $y$-uniformity when the frames differ. So Cor 2.4 needs distinct $y$-flats, one class per window. In Cor 2.3/3.3 this holds.
- The contrast with 25 Lemma 4.2 (no common $L$ needed) is right.

### Answer to 31's reduction and the Bloch-wave identity. Verdict: Correct, with a cosmetic error term
- The $u=1$ points are exactly those whose support has span $m$, i.e. both window ends set. There are $2^{m-2}$ of them per window, a fraction $\tfrac14$. Only one window contains each of them.
- Per unit length, the points of span $w=m+1-u$ carry weight $2^{-m}\cdot2^{w-2}=2^{-u-1}$. Two checks pass: $\int f/2\pi=\tfrac12\sum_uu2^{-u}=1$, and with trivial phases $f(0)=\tfrac12\sum u^22^{-u}=3=1+2\sum2^{-d}$.
- *Cosmetic.* The error is not $O(2^{-m})$. The point $y=0$ lies in all $L$ windows and contributes $2^{-m}L^{-1}\lvert\sum_te^{it\theta}\omega_t(0)\rvert^2\in[0,L2^{-m}]$, and there are $O(m/L)$ boundary effects. Both are nonnegative or vanish in the limit, so the lower bound $f\ge\tfrac14$ is unaffected.
- The conclusion "31's obstruction $\epsilon_{ij}\approx-\bar u_iu_j$ is unreachable, by a margin of $\tfrac14$, on monotone chains" is Correct. It is Cor 2.3 in Fourier form.

## (2) Thm 2.5 (Harris–Kraft). Verdict: Correct

*FKG check (the coordinator's question).*
- Fix $C$ and the reference point $a^C\in A_C$, and put $w=y+a^C$. Then $w$ is uniform on $\{0,1\}^{W_C}$ and vanishes off $W_C$.
- Let $C'$ satisfy $A_{C'}\cap A_C\ne\emptyset$. The coordinates outside $W_C\cup W_{C'}$ agree (that is what meeting means). Those in $W_{C'}\setminus W_C$ are fixed on $A_C$ and free on $A_{C'}$, so they impose no constraint. Those in $D_{C'}=W_C\setminus W_{C'}$ impose $y_s=p_{C'}(s)=a^C_s$, i.e. $w_s=0$. So $A_C\cap A_{C'}=\{w\vert_{D_{C'}}=0\}$, a **down-set** in the coordinatewise order of $\{0,1\}^{W_C}$.
- The offset hypothesis is exactly what makes every intersection a down-set **for the same order**. Without it, a coordinate with $p_{C'}(s)\ne p_{C''}(s)$ would be "up" for one event and "down" for another, and Harris fails. That is 28's "conflicting offsets".
- The private event is the intersection of the complements $\{w\vert_{D_{C'}}\ne0\}$, which are up-sets. It contains $\bigcap_{D\in\mathcal D_C}\{w\vert_D\ne0\}$, since each $D_{C'}$ contains some $D$. Harris' inequality for increasing events under product measure gives the product bound. Correct.
- *No containment* makes every $D_{C'}$ nonempty: if $D_{C'}=\emptyset$ and the flats meet, then $A_C\subseteq A_{C'}$. So $\lvert D\rvert\ge1$, $2^{-\lvert D\rvert}\le\tfrac12$, and $-\ln(1-x)\le2x$ applies on $[0,\tfrac12]$ (at $x=\tfrac12$: $0.693\le1$). Correct.
- Repeated blockers only weaken the product, so they are harmless.

*Remarks.*
- **Weaker hypothesis (Proved, same proof).** Harris needs only the *chosen blockers* to be monotone in one order. It suffices that there are blockers $D\subseteq D_{C'}$ and a point $a^C$ such that $p_{C'}(s)=a^C_s$ for $s\in D$ only, not on all of $D_{C'}$. For example, Cor 2.3 with offsets has $D=\{\{l_C\},\{r_C\}\}$ and needs consistency only at $r_C$ (value $a_{r_C}$) and at $l_C$ (value $b_{l_C}$). As stated, Thm 2.5 needs consistency on all of $D_{C'}$, and that can fail for offset chains with large steps, where some $s\in W_C$ is right of a left neighbour and left of a right neighbour with $a_s\ne b_s$. So "(Cor 2.3 again)" is literally true only for linear chains, or under the weakened hypothesis.
- "Where Harris fails" is Correct.
  - Three hyperplanes $\ell_1,\ell_2,\ell_1+\ell_2=0$ cover $A_C$: the point with $\ell_1=\ell_2=1$ has $\ell_1+\ell_2=0$.
  - Johnson ball: $D_{C'}=\{s'\}$ for $W_{C'}=U\setminus\{s'\}$, so $\pi=2^{-m}$. The Gram of equal-phase pieces is $\tfrac12(I+J)$, so $\lambda_{\min}=\tfrac12$.
- "Kraft sums of order $m$ affordable": $e^{-2K}\ge2^{-(1-\epsilon)m}$ when $K\le(1-\epsilon)\tfrac{\ln2}2m$. Correct.

## (3) §1: exact chain Grams

### Lemma 1.1 (entries). Verdict: Correct
- The supports meet in $V_O$, $\lvert O\rvert=m-d$, and $2^{-m}\cdot2^{m-d}=2^{-d}$.
- For $d\ge m$ the entry is $2^{-m}\bar\omega_i(0)\omega_j(0)$.
- $\gamma$ is $0$ or of modulus $2^{-\mathrm{rk}/2}$. "Eighth root of unity" holds up to the global constants of $\omega_i,\omega_j$. That is cosmetic.

### Example 1.2 (stalled rank 2). Verdict: Correct (every number re-derived)
*Entries.*
- For $d=1$, $\omega_i\vert_O=(-1)^{\mu y_{j+1}}$. For $d\ge2$ it is $1$. $\omega_j\vert_O=(-1)^{ab+\sigma a+\mu b}$ needs $j+2\le i+m$, i.e. $d\le m-2$.
- $\sum_{a,b}(-1)^{ab+\lambda a+\mu b}=2(-1)^{\lambda\mu}$: sum over $b$ first, which forces $a=\mu$.
- The other $m-d-2$ coordinates contribute $2^{m-d-2}$, so $G_{i,i+d}=2^{-d-1}(-1)^{\lambda\mu}$ with $\lambda=\sigma+\mu$ ($d=1$) or $\sigma$ ($d\ge2$). The signs $\epsilon_1,\epsilon_{\ge2}$ are as stated.

*Symbol and minima.*
- $f=1+\sum\epsilon_d2^{-d}\cos d\theta$.
- $P=\mathrm{Re}\,\frac{w}{1-w}$ with $w=e^{i\theta}/2$: $P=\frac{c/2-1/4}{5/4-c}=\frac{2c-1}{5-4c}$. Also $dP/dc=6/(5-4c)^2>0$.
- $(0,0),(1,0)$: $f=1+P$, increasing, $f(-1)=1-\tfrac13=\tfrac23$. Checked.
- $(0,1)$: $f=1-c+P$. $f'=0$ at $(5-4c)^2=6$, $c=(5-\sqrt6)/4=0.6376$; $f''=48/(5-4c)^3>0$. $f=0.3624+0.2753/2.449=0.4748$. The endpoints give $1.667$ and $1$. Checked.
- $(1,1)$: $f=1+c-P$. Here the critical point $c=0.6376$ is a **maximum** ($f''<0$), so the minimum is at an endpoint: $f(-1)=\tfrac13$, $f(1)=1$. Checked. (28 says "minimum at $c=-1$", which is right; I note it only because the stationary point is a maximum.)

*Finite sections.*
- The non-Toeplitz entries are at $d=m-1$ (value $2^{-(m-1)}$ or $0$, depending on $\sigma$) and at $d\ge m$ (value $2^{-m}$). Their total norm is $O(L2^{-m})$; more precisely, $2^{-m}J$ is PSD, so only an $O(m2^{-m})$ band is lost.
- So $\lambda_{\min}\ge\tfrac13-O(m2^{-m})$. Correct.
- "All signs negative is not realisable": $\epsilon_{\ge2}=-1$ forces $\sigma=\mu=1$, and then $\epsilon_1=+1$. Correct within the family.

### Example 1.3 ($\Z_4$ drift at rate 1). Verdict: Correct
- $\omega_i=i^{\,y_{i+1}+\dots+y_{i+h}}$ is a product of single-qubit $S$-type phases, so it is a stabilizer phase. (The imaginary unit and the index are both written $i$ in 28; this is cosmetic.)
- For $d\le h'=\min(h,m-h)$: $\omega_i\vert_O$ uses $y_{i+d+1..i+h}$, and $\omega_j\vert_O$ uses $y_{i+d+1..i+d+h}$ (inside $O$ since $d\le m-h$). The quotient is $i^{\,y_{i+h+1}+\dots+y_{i+h+d}}$. Correct.
- The sum is $(1+i)^d\,2^{m-2d}$, so $G=2^{-2d}(1+i)^d=z^d$ with $\lvert z\rvert=2^{-1/2}/2=2^{-3/2}$. Correct.
- The symbol $\mathrm{Re}\frac{1+w}{1-w}=\frac{1-\lvert w\rvert^2}{\lvert1-w\rvert^2}\ge\frac{1-r}{1+r}$, with $r=0.35355$: $0.64645/1.35355=0.4776$. Correct.
- *Remainder.* For $\lvert d\rvert>h'$, true entries are $\le2^{-d}$ and KMS entries are $\le2^{-3d/2}$, so the difference is $\le2\cdot2^{-d}$. Its row sum is $\le2\sum_{d>h'}2\cdot2^{-d}=4\cdot2^{-h'}$, and $h'=\lfloor m/2\rfloor$. 28's $2^{3-\lfloor m/2\rfloor}$ is looser than needed, which is fine.
- Gershgorin: $2\cdot2^{-3/2}/(1-2^{-3/2})=1.094$. Correct.

### Lemma 1.4 (Markov Grams). Verdict: Correct
- With $\langle\cdot,\cdot\rangle$ linear in the second slot and $u_{j}\perp v_i$ for $i<j$: $\langle v_i,v_j\rangle=g_{j-1}\langle v_i,v_{j-1}\rangle=\prod_{t=i}^{j-1}g_t$, and $\lVert v_t\rVert=1$.
- $u_{t+1}=(v_{t+1}-g_tv_t)/s_t$, so $B^{-1}$ is lower bidiagonal as stated.
- $\lVert B^{-1}\rVert\le\lVert\mathrm{diag}\rVert+\lVert\mathrm{subdiag}\rVert\le(1+r)/\sqrt{1-r^2}=\sqrt{(1+r)/(1-r)}$.
- So $\lambda_{\min}=\sigma_{\min}(B)^2\ge(1-r)/(1+r)$. It is sharp: KMS attains it in the limit.

### Calibration paragraph. Verdict: Correct
- With a common $L$, $\lambda_{\min}(G_{\rm chain}\otimes G_L)=\lambda_{\min}(G_{\rm chain})\cdot\tfrac12\ge\tfrac18$.
- The stationary limits $2/3$, $0.4748$, $1/3$, $0.4776$ are all $\ge\tfrac14$, consistent with Cor 2.3. They also agree with 31's $\lambda_{\min}\ge\tfrac23$ for positive signs.

## (4) §3: Thm 3.1, Cor 3.2, Cor 3.3

### Thm 3.1 (coordinate super-classes). Verdict: Correct
- *Block cost.* 28's Lemma 2.1, second bullet, applied inside the block gives $\mathrm{cap}(\mathrm{span}\,\mathcal W;u')\le\kappa(\mathcal W)$. Correct.
- *Block against class.* Take a unit $x\in\mathrm{span}\,\mathcal W$ with **any** decomposition $x=\sum x_C$. Lemma 2.1, first bullet, gives $\sum\pi_C\lVert x_C\rVert^2\le1$. Then
$$\lvert\langle x,y\rangle\rvert\le\sum_C\epsilon(C,X)\lVert x_C\rVert\le\Big(\sum_C\epsilon^2/\pi_C\Big)^{1/2}\Big(\sum\pi_C\lVert x_C\rVert^2\Big)^{1/2}.$$
  Correct.
- *Block against block.* Put $p_C=\sqrt{\pi_C}\lVert x_C\rVert$ and $q_{C'}=\sqrt{\pi_{C'}}\lVert x'_{C'}\rVert$. Then $\sum a_{CC'}p_Cq_{C'}\le\lVert a\rVert_{\rm HS}\lVert p\rVert\lVert q\rVert$, with $a_{CC'}=\epsilon(C,C')/\sqrt{\pi_C\pi_{C'}}$. Correct. The Hilbert–Schmidt norm is lossy, and the operator norm of $(a_{CC'})$ would do. That is an optional improvement.
- *Assembly.* 21 Lemma 1.1 needs a symmetric nonnegative $\mathcal B$ dominating the sup-cosines between node spans, with $\lVert\mathcal B\rVert<1$. Both hold. Correct.
- The reading "no internal Gershgorin condition" is right. The internal condition is replaced by the private-fraction condition, which is where the $1/\pi$ weights come from.

### Cor 3.2. Verdict: labelled correctly (high part Proved; low/private combination Sketch)
- **Consequence sentence overstated.** §0 item 3 says "(C1) in coordinate or interval geometry therefore never seeds Thm 6.1", and Cor 3.2 has "never seeds, whatever its Gauss ranks". Both hold only for the **modified** Thm 6.1 with block nodes. That version's low/private combination is the unproved part of Cor 3.2.
- Under 25's Thm 6.1 as written (singleton or cluster nodes, rows from Prop 2.1, threshold $\tfrac12$ per 31), stalled chains still seed: their row is $1$.
- Relabel both sentences as conditional on Cor 3.2's Sketch.
- The explicit family (Cor 3.3) does not need this, since it is closed directly.

### Cor 3.3 (route 25's family, arbitrary drift and thickening). Verdict: Correct
Every step re-derived.
- *$y$-uniformity.* Each cluster has one frame $\omega_{p,i}(y,z)$ and pieces $\tau_f$ supported on $V_W\times\{0,f\}$. So Cor 2.4's computation applies for any nonempty $L_{p,i}$.
- *Harris setting.* All $y$-flats $V_{W_{p,i}}$ are linear coordinate flats in one basis, so $a=0$ and the offset hypothesis is trivial.
- *No containment.* Distinct same-ordering windows are distinct $m$-sets, and different orderings meet in $\le m/4$ coordinates (Prop 5.1(e), verified by 31). So no two clusters share a $y$-flat, which avoids my Remark 2 on Cor 2.4.
- *Blockers.*
  - A left neighbour $j<i$ in the same ordering misses $\pi_p(i+m)$. A right neighbour misses $\pi_p(i+1)$. This includes the far ones ($d\ge m$), which meet at $0$ with $D=W_i$.
  - Cross-ordering clusters have $\lvert W\setminus W'\rvert\ge3m/4$.
  - So $\pi\ge\tfrac14(1-2^{-3m/4})^{2n^2}\ge\tfrac14(1-2n^22^{-3m/4})\ge\tfrac15$ for $m=\lceil\sqrt n\rceil$ and $n\ge n_0$.
- *Costs.* Each cluster is strictly glued by $\omega_{p,i}$ with core $V_W$. If $\lvert L\rvert=1$ the core is $V_W\oplus\langle f\rangle$, and the cost is only smaller. 25 Thm 4.1's cost bound (31: Correct) gives $\kappa_C\le\Sigma(V_W)/N\le D(m)2^{-m}\le m^32^{-m}$.
- *Assembly.* Lemma 2.1 with one block gives $\mathrm{cap}\le5\cdot2n^2\cdot m^32^{-m}$. There are $\le P(n'-m+1)\le2n^2$ clusters.
- $M\le8n^{2+\epsilon}$ and coverage $\ge N/3$ are unchanged, since they use only $L\ne\emptyset$ (the $z=0$ points).
- **Assessment.** This is a genuine strengthening of 25 Thm 5.2. No Gauss entries, no markers and no drift hypotheses are used, and no Gershgorin condition either. It supersedes 25 Remark 3.
- **Caveat.** "Arbitrary frames" means one stabilizer frame per cluster. A cluster whose near-duplicates carry different phases is not covered. Split it into several clusters on the same window and they are mutually nested (Remark 2 on Cor 2.4).

## (5) §4: Props 4.1–4.3 and the residual

### Prop 4.1. Verdict: Correct
- $\lvert\langle\sum c_j\tau_j,u\rangle\rvert^2\le\sum\lvert c_j\rvert^2\sum F_j$ by Cauchy–Schwarz, and $\lVert v\rVert^2\ge\lambda_{\min}\sum\lvert c_j\rvert^2$.
- 21 Lemma 1.2 gives $F_j\le D(m_j)^22^{-m_j}/N$, and $m^{2k}2^{-m}$ is eventually decreasing. The threshold statement follows.
- The bound is vacuous when $\lambda_{\min}=0$ (dependent pieces), which is fine as a statement.

### Prop 4.2 (stationary chains). Verdict: the Proved part is Correct; the "Consequence" is conditional on the uniformity Sketch
- *Toeplitz.* $G_{ij}=\langle U^i\tau_0,U^j\tau_0\rangle=g(j-i)$. Correct.
- *$f\ge0$.* This deserves a line, because $T_L(f)=G_L-(\text{rank-one tail})$ is not obviously PSD. Stationarity forces $u_i=\omega_i(0)=u_0e^{i\alpha i}$, so the tail is Toeplitz with the point mass $2^{-m}\cdot2\pi\delta$ as symbol. The full symbol $f\,d\theta+2^{-m}2\pi\delta$ is a nonnegative measure (bi-infinite Gram). So its absolutely continuous part satisfies $f\ge0$, and $f$ is continuous. With this line, Correct.
- *Zeros.* A real-analytic, nonnegative, not identically zero $f$ has finitely many zeros, each of even order. $f/\lvert p\rvert^2$ is continuous and positive. Correct.
- *Inversion.* $c_t=\zeta^{-1}(c_{t-1}-e_t)$ gives $\lvert c_t\rvert\le\sum_{s\le t}\lvert e_s\rvert$. Then $\lVert c\rVert\le\sqrt{L(L+1)}\lVert e\rVert$, and iterating $K$ times gives $(L+K)^{-2K}$. Correct.
- *Band correction.* If one subtracts $2^{-m}uu^\ast$ minus a band, the band adds $-O(m2^{-m})$ to $\lambda_{\min}$. That should be stated, but it is negligible.
- **Consequence ("reach the threshold only if $L\ge2^{m/(2K)}$") is conditional.** The symbol depends on $m$ (entries up to $d<m$), and $c_f$ can be tiny without any zero: $f$ may nearly vanish, e.g. a factor $\lvert z-(1+\delta)\rvert^2$ with $\delta=2^{-m}$. The uniform statement needs the Sketch: zeros of the analytic continuation in an annulus of fixed width, counted with Jensen, plus a Cartan/Harnack lower bound. Since $\lvert g(d)\rvert\le2^{-d}$ for all stabilizer chains, $C=1$ and $\varrho=2$ are uniform, so the Sketch is plausible. But "exponential ill-conditioning needs non-stationarity" should be labelled Sketch.
- *Bidiagonal remark.* $v_1=u_1$, $v_i\propto u_i-2u_{i-1}$ has first-pair cosine $2/\sqrt5$, and $\lambda_{\min}\sim4^{-L}$. It is correct that this is forbidden. The cleaner reason: two distinct stabilizer states always have $\lvert\langle s,t\rangle\rvert\le2^{-1/2}<2/\sqrt5$, at any step.

### Prop 4.3 (zigzag chains). Verdict: Correct after an end-cell fix
- *Cells.* For interior zigzag $i$, put $K_i=H_i^-=A_{i-1}\cap A_i$. Then $A_i=K_i\sqcup K_{i+1}$ with $K_{i+1}=H_i^+=H_{i+1}^-$. Consecutive cells are complementary cosets in $A_i$, so all interior cells are parallel of one dimension.
- *Disjointness.* $j=i+1$ is immediate. For $j\ge i+2$: $i-1<i+1<j$ gives $K_i\cap K_j\subseteq A_{i+1}$, hence $\subseteq K_i\cap H_i^+=\emptyset$. Correct (for $i\ge2$).
- *Each cell lies in exactly two pieces.* For $j>i$, $A_j\cap A_i\subseteq H_i^+=K_{i+1}$, which is disjoint from $K_i$. So summands are $\le2$-dimensional. Correct.
- *Cosines.* Two stabilizer states on the same flat $K$ have cosine $1$ (equal up to scalar), $0$ (nonconstant character on the radical), or $\le2^{-1/2}$. Gershgorin gives $\le2F_K/(1-2^{-1/2})\le6.83F_K$. Orthogonal summands have additive captures. Correct.
- **Gap (end cells).** The ends $A_1,A_L$ are not zigzags. $K_2=A_1\cap A_2$ is a hyperplane of $A_2$, but it can have **any** codimension in $A_1$, so $A_1\setminus K_2$ is not a flat in general. "$\mathrm{span}\{\tau_i\}\subseteq\bigoplus_K$ (flat cells)" then fails at the ends.
- **Fix (Proved).**
  - Split $\tau_1=\mathbf 1_{K_2}\tau_1+r_1$. The first part joins the $K_2$ summand, which stays 2-dimensional, since $A_j\cap A_1\subseteq A_2$ for $j>2$ gives $A_j\cap A_1\subseteq K_2$.
  - $r_1$ is supported on $A_1\setminus K_2$, which is private, so it is orthogonal to everything else.
  - Its capture is $\le\lvert A_1\cap\Lambda\rvert^22^{-m_1}N^{-1}/\lVert r_1\rVert^2\le2F_1$, since $\lVert r_1\rVert^2\ge\tfrac12$. The same holds at $A_L$.
  - So $\mathrm{cap}\le7\sum_KF_K+2F_1+2F_L$.
- *Remark on the Gram.* The tridiagonal Gram $I+\tfrac12\mathrm{adj}$ with $\gamma=1$ has $\lambda_{\min}=1-\cos(\pi/(L+1))$. Correct.

### Mixed chains, the residual (a)–(c), and Conj 4.4. Verdict: labels appropriate
- The mixed-chain paragraph is a Sketch, correctly labelled. It needs the same end-cell care: an end cell of a stretch lies in a trace of the neighbouring non-zigzag piece, and its complement in that piece is not a flat.
- *(b) test.* The three neighbours $A_1,A_2,A_3$ must be hyperplanes of $B$ **other than** $A$ whose traces on $A$ are $\{\ell_1=0\},\{\ell_2=0\},\{\ell_1+\ell_2=0\}$. Take for example $A=\{x_{m+1}=0\}$ and $A_i=\{\lambda_i+x_{m+1}=0\}$ with $\lambda_1=\ell_1$, $\lambda_2=\ell_2$, $\lambda_3=\ell_1+\ell_2$. Then $K=\{\ell_1=\ell_2=0\}$ has codimension $2$ in $A$, not in $B$ (only three hyperplanes of $B$ contain a given codimension-2 flat of $B$). With that reading, all four pieces pairwise meet in $(m-1)$-flats, $G=\tfrac12(I+J)$ and $\lambda_{\min}=\tfrac12$. Correct. The words "codimension-2 flat $K$" should say "codimension 2 in $A$".
- *(a) test.* Heuristic; it should be labelled Sketch. "Wrap-around pairs have codimension $\ge p-m$" is fine for periodic coordinate sequences, but "loops matter only if the return period is $\le m+O(1)$" is not proved in general.
- Conj 4.4 is a Conjecture, and the missing structure lemma is correctly identified.

## Adversarial checks (brief rule)
- **Nested chains:** break the literal "Hence" of Thm 2.2 (above). They are excluded once non-nesting is added. This is the (W) window, so it must stay excluded.
- **Fibonacci plane chain:** not interval (dependent directions), so outside Thm 2.2. 28 lists it under (a). Consistent.
- **Kerdock duals / common-support clusters:** all supports equal, so nested. Excluded. Consistent with (C2) being untouched.
- **Path basis:** exactly Prop 4.3. Closed after the end-cell fix.
- **Rigid 3-dimensional subspaces:** dependent traces, (b). Outside the theorems. Consistent.
- **Sliding frustrated cycle (15/21):** its open (non-wrapping) stretches are coordinate window chains with unit steps, so Cor 2.3 gives $\lambda_{\min}\ge\tfrac14$ there. 21 reports the spectrum in $[3/5,5/3]$. Consistent. The wrap-around, if any, is case (a).

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 2.1 (block private mass) | **Correct.** |
| Thm 2.2, body | **Correct.** Traces of $A_j$, $j\ne i$, lie in $H_i^\pm$. The case split (a trace $\le\tfrac14$; equal hyperplanes; non-parallel hyperplanes meeting in codim 2; parallel = zigzag) is exhaustive. Affine offsets and empty traces are fine. |
| Thm 2.2, "Hence" sentence; §0 item 2; Hand-back item 2 | **Wrong as literally stated** (they drop non-nesting). Counterexample: a codim-1 nested chain with equal phases is interval and zigzag-free, with $\lambda_{\min}\to(1-2^{-1/2})/(1+2^{-1/2})=0.1716<\tfrac14$. **Fix:** the exceptions are "zigzag **or** nested ($A_i\subseteq A_{i\pm1}$)". |
| Cor 2.3 | **Correct after wording fix.** The consistency step and the interval property check out. $S^\pm\ni r_i,l_i$ are nonempty, so there is no nesting. The direct witness $\{x_{r_i}\ne a_{r_i},x_{l_i}\ne b_{l_i}\}$ gives $\pi_i\ge\tfrac14$. "$\pi_i=\tfrac14$ exactly" is false (ends give $\ge\tfrac12$, a step of 2 gives $\tfrac38$); it should say $\ge\tfrac14$, with equality iff unit steps on both sides. Width $\ge2$ is necessary. |
| Cor 2.4 | **Correct.** It needs one frame per cluster, distinct $y$-flats, and non-nesting. Two differently framed clusters on one window are mutually nested ($\pi=0$), and merging them breaks $y$-uniformity: a real limitation. |
| Bloch identity / answer to 31 | **Correct.** The error term is a nonnegative $y=0$ term plus $O(m/L)$ boundary terms, not $O(2^{-m})$. The bound $f\ge\tfrac14$ is unaffected. |
| Thm 2.5 (Harris–Kraft) | **Correct.** FKG applies: with the common $a^C$, every trace is a down-set $\{w\vert_{D_{C'}}=0\}$ in one coordinatewise order, and blocker events are up-sets. Improvement: offsets need to agree only on the chosen blockers. As stated, "(Cor 2.3 again)" holds for linear chains only. |
| Lemma 1.1, Ex 1.2, Ex 1.3, Lemma 1.4 | **Correct**, every number re-derived: $2^{-d}\gamma$; $\epsilon_1,\epsilon_{\ge2}$; $P=(2c-1)/(5-4c)$; minima $2/3$, $0.4748$ (at $c=0.6376$), $1/3$ (in class $(1,1)$ the stationary point is a maximum; the minimum is at $c=-1$); $z=(1+i)/4$, $0.4776$, row sum $1.094$; Markov bound $(1-r)/(1+r)$, sharp. |
| Thm 3.1 | **Correct.** The HS norm in the block–block entry could be replaced by the operator norm (optional). |
| Cor 3.2 | Labels right. **But** "(C1) never seeds Thm 6.1" (§0 item 3, and the Cor 3.2 consequence) holds only for the block-node Thm 6.1, whose low/private part is a Sketch. Under 25's Thm 6.1 as written, stalled chains still seed. Mark it conditional. |
| Cor 3.3 | **Correct.** Harris with $a=0$, blockers $\{\pi(i+1)\},\{\pi(i+m)\}$ and $W\setminus W'$ ($\ge3m/4$): $\pi\ge\tfrac15$, costs $\le m^32^{-m}$, $\le2n^2$ clusters, $\mathrm{cap}\le10n^2m^32^{-m}$ for any drift, any nonempty $L_{p,i}$ and any one-frame-per-cluster phases. It supersedes 25 Remark 3. |
| Prop 4.1 | **Correct.** |
| Prop 4.2 | **Proved part Correct**; add the one line proving $f\ge0$ (a nonnegative measure minus the point mass of the rank-one tail). **The "Consequence" (only non-stationary chains can be exponentially ill-conditioned) is conditional on the uniformity Sketch**, since $c_f$ can be tiny without zeros. |
| Prop 4.3 | **Correct after end-cell fix.** $A_1\setminus K_2$ need not be a flat. Treat $r_1=\mathbf 1_{A_1\setminus K_2}\tau_1$ as a private orthogonal vector with capture $\le2F_1$; the same at $A_L$. Then $\mathrm{cap}\le7\sum_KF_K+2F_1+2F_L$. |
| (b) test | **Correct** once "$K$ of codimension 2 in $A$" is read (not in $B$). |
| (a) test, mixed chains, Conj 4.4 | Heuristic or Sketch or Conjecture. The (a) paragraph should carry a Sketch label. |

**Net effect.** (C1) on monotone coordinate-window and interval geometry is closed by private mass, with no phase input and without the Gram at all, **provided no piece is nested in a neighbour**. That proviso is exactly the (W) nested-ladder window, which remains open. The strongest new unconditional statement is Cor 3.3: route 25's covering family captures $2^{-\sqrt n(1-o(1))}$ for any drift, thickening and per-cluster frames.

**Best exponent.** Unchanged: $a=1+o(1)$ on the enlarged class (interval or Harris blocks plus glued clusters via Thm 3.1). Nothing unconditional, and nothing transfers to $T$.

**For the coordinator / REPORT.**
- Record Thm 2.2 as "interval chain, no zigzag **and no nesting**, gives $\pi_i\ge\tfrac14$ and $\lambda_{\min}\ge\tfrac14$".
- Record Cor 2.3 as "$\pi_i\ge\tfrac14$".
- Record the (C1)-never-seeds claim as conditional on Cor 3.2.
- Record Prop 4.3 with the $+2F_1+2F_L$ end terms.

**Next steps.**
1. Conj 4.4's structure lemma, together with nested-chain handling. The two open residuals of 28 (loops, and mixed or nested pieces) both sit next to (W).
2. Route 27 numerics: test $\lambda_{\min}\ge\tfrac14$ on unit-step windows with adversarial phases, and also include a nested-step variant as a sanity check. The expected value there is $0.1716$ with equal phases.

