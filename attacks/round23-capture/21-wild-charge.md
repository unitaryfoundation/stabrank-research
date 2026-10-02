# Route 21: a one-shot charge per wild piece

**Status (2026-09-27): DONE; see Hand-back.** Does NOT close the problem.
- The charge per wild piece is free ($\le F$, and $\ll F$ when high); only conditioning matters.
- The radical lemma makes Kraft-full covers harmless.
- Uncrowded wild pieces are fully paid (Cor 3.2, Thm 3.3).
- Residual: crowded non-tight wild clusters, plus the radical window.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed/verified lemma), **Sketch**, **Conjecture**, **Refuted**. Notation as in `10-webs.md`: $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$, $\hat F_S=\mathrm{span}\{\chi_\xi:\xi\in S\}$, $\hat P_S$ its projection. For a stabilizer phase $\psi$ on a flat $A$, $\beta_\psi$ is its symmetric second-difference form on $\vec A$ (referee 15 (L1)), $R(\psi)=\ker\beta_\psi$ its radical, $\mathrm{rk}(\psi)=\dim A-\dim R(\psi)$. A **global stabilizer frame** is a stabilizer phase $Q$ on all of $\F_2^n$; every stabilizer phase on a flat extends to one. For a piece $\tau$ and a frame $Q$, the **$Q$-radical** is $R_Q(\tau)=R(\bar Q\omega\vert_A)$; its form is $(\beta_\omega+\beta_Q)\vert_{\vec A}$.

## 0. Verdict

**Does not close the problem.** What this route adds:

1. **The charge is free; only conditioning matters (Proved, §1).** Any bounded-norm Gram decomposition into "classes" pays each class only its own capture. A single stabilizer vector on a flat $Z$ pays $F_Z\le\min(\rho_k,D(z)^22^{-z})/N$, which is $\ll F$ for $z\gtrsim2k\log_2z$. So "charge $O(F)$ per wild piece" is automatic. The entire content of the question is a **lower bound on $\lVert v\rVert$**: the angle between the wild pieces and everything else.
2. **Radical lemma (Proved, §2).** In a frame in which a wild piece $s$ is a single stabilizer function, its cosine with *any* Fourier-tame space is
$$\cos^2(s,Y)\ \le\ \sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R(s))},$$
where $R(s)$ is the twisted radical of $s$. **Kraft-full near-duplicate covers are invisible in this bound.** Only tame blocks nearly nested inside the (small) radical of $s$ count, i.e. only the window (R1). This answers the question of the brief: yes, the cross-class norm is bounded when a wild piece has many near-duplicate neighbours, provided the frame is a stabilizer phase on $A_s$.
3. **Bad-block Gershgorin (Thm 3.1, Proved).** One frame, tame blocks plus any number of "bad blocks" (stabilizer functions on flats), with a Gauss-weighted Kraft condition among the bad blocks. Combined with private and low pieces (Thm 3.3, Proved).
4. **Gauss–Kraft singleton theorem (Cor 3.2, Proved).** If every heavy high piece has $\gamma_j=\sum_{l\ne j}2^{-\mathrm{codim}_{A_j}(A_j\cap A_l)-\mathrm{rk}(\psi_{jl})/2}\le\gamma<1$, then $\mathrm{cap}\le(1-\gamma)^{-1}\sum_jF_j$ plus the low/private terms. **Any geometry, any holonomy, any frustration.** Referee 15's sliding-window frustrated cycle has $\gamma=2/3$ and exact Gram spectrum in $[3/5,5/3]$. 17's disjoint translates (Example 4.3) are block-diagonal. Both are closed with no kills and no classes.
5. **Global frames remove (R2) and (R3) as separate issues (Thm 3.3 + §5, Proved/Sketch).** In a global stabilizer frame $Q$, tameness is a property of each piece alone (its $Q$-radical). No gluing, no cocycle, no lattice. The sliding-window cycle is $Q$-tame for $Q=(-1)^G$. Webs with many small disagreeing overlaps are tame if their pieces are.
6. **Multi-frame (Prop 3.4, Lemma 3.5, Thm 3.6, Proved).** Two global frames interact through a tight-hull Gauss bound. Either a cluster merges into the main frame, or it is nearly orthogonal to it: a **merge-or-separate dichotomy**, up to a radical window.
7. **Residual (§5, precise).** Only **crowded** wild pieces matter: those with Gauss-weighted compatible Kraft mass $\ge\tfrac14$ among the wild pieces themselves. They must additionally defeat every assignment of tight global frames: drifting crowded clusters whose hull excess exceeds the radical margins, plus the radical window. Conjecture 5.2 (frame covering) would close the problem.

## 1. The charge is free

**Lemma 1.1 (class additivity). Proved.** Let $V=V_1+\dots+V_p$ be subspaces with $\mathrm{cap}(V_i;u')\le\kappa_i$ for a unit target $u'$. Let $B$ be the symmetric matrix with zero diagonal and $B_{ii'}\ge\sup\{\lvert\langle x,y\rangle\rvert:x\in V_i,y\in V_{i'}\text{ unit}\}$. If $\lVert B\rVert<1$, then
$$\mathrm{cap}(V;u')\ \le\ \frac{\sum_i\kappa_i}{1-\lVert B\rVert}.$$
*Proof.* Write $v=\sum v_i$. Then $\lVert v\rVert^2\ge\sum\lVert v_i\rVert^2-\sum_{i\ne i'}B_{ii'}\lVert v_i\rVert\lVert v_{i'}\rVert\ge(1-\lVert B\rVert)\sum\lVert v_i\rVert^2$. Also $\lvert\langle v,u'\rangle\rvert\le\sum_i\lVert v_i\rVert\sqrt{\kappa_i}\le(\sum\lVert v_i\rVert^2)^{1/2}(\sum\kappa_i)^{1/2}$ by Cauchy–Schwarz. Square and divide. $\square$

This is 10 Thm 5.3 stripped to its skeleton. A class may be one vector. Then $\kappa=\lvert\langle s,u'\rangle\rvert^2$ and there is nothing to prove about the charge.

**Lemma 1.2 (fidelity of a stabilizer vector on a flat). Proved.** Let $f=\lvert Z\rvert^{-1/2}\sigma\mathbf 1_Z$, with $Z$ a $z$-flat and $\lvert\sigma\rvert=1$ arbitrary; it need not be a stabilizer phase. For every sub-target $u'=N^{-1/2}\sigma'\mathbf 1_{\Lambda'}$ with $\Lambda'\subseteq\Lambda$ and $\lvert\sigma'\rvert\le1$,
$$F_Z:=\lvert\langle f,u'\rangle\rvert^2\ \le\ \frac{\lvert Z\cap\Lambda\rvert^2}{2^zN}\ \le\ \frac{\min(\rho_k,\ D(z)^22^{-z})}N .$$
*Proof.* Use the triangle inequality, the definition of $\rho_k$ and 04 Lemma 2.1 (rigidity: $\lvert Z\cap\Lambda\rvert\le D(z)$). $\square$

**Consequence.** $D(z)^22^{-z}\le\rho_k/M$ once $z\ge2k\log_2z+\log_2M+O_k(1)$. So, in the residual regime (wild dimension $\ge T=n^{\Omega(1)}$), a wild piece or any flat cell of it **costs far less than $F$**. The sum of the charges of all $\le M^2$ high cells is $o(F)$. What fails in all the known arguments is never the charge. It is the denominator $1-\lVert B\rVert$. The coefficients can blow up: the junk of high pieces cancels.

**Gram–Schmidt form (Proved, one line).** For a single extra vector $s$,
$$\mathrm{cap}(V+\mathbb Cs)=\mathrm{cap}(V)+\frac{\lvert\langle r,u'\rangle\rvert^2}{\lVert r\rVert^2},\qquad r=s-P_Vs .$$
The true charge of $s$ is therefore $\lvert\langle s,u'\rangle-\langle P_Vs,u'\rangle\rvert^2/\mathrm{dist}(s,V)^2$. It is $O(F)$ whenever $\mathrm{dist}(s,V)\ge c$ and $\lvert\langle P_Vs,u'\rangle\rvert\lesssim\sqrt F$. The first condition is the angle; §2 computes it. This is the precise form of 10's "Next step" question: *is $\mathrm{cap}(Y+\mathbb Cs)\le\mathrm{cap}(Y)+C\lvert\langle s,u\rangle\rvert^2/\mathrm{dist}(s,Y)^2$?* With the $\langle P_Vs,u'\rangle$ term included it is an identity. Lemma 1.1 is the robust version.

## 2. The radical lemma: the angle between a wild block and a tame space

**Lemma 2.1 (radical lemma). Proved.** Let $g=c\,\psi\mathbf 1_Z$ with $Z$ a $z$-flat, $\psi$ a stabilizer phase on $Z$ with radical $R_Z$, and $\lVert g\rVert=1$. Let $S=\bigcup_t(\xi_t+R_t^\perp)$, with $\dim R_t=r_t$. Then
$$\lVert\hat P_Sg\rVert^2\ \le\ \sum_t2^{\dim(R_t\cap R_Z)-r_t}\ =\ \sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R_Z)} .$$
*Proof.*
- By 10 Lemma 1.2 with $\Phi=1$, $\hat g$ is supported on one coset $\eta+R_Z^\perp$, of size $2^{n-\dim R_Z}$.
- By the Gauss-sum computation refereed in 15 §(5), $\lvert\hat g\rvert$ is constant on that coset. So by Parseval each Fourier point of the coset carries the fraction $2^{\dim R_Z-n}$ of $\lVert g\rVert^2$.
- $\lVert\hat P_{\xi_t+R_t^\perp}g\rVert^2$ is the fraction carried by $(\xi_t+R_t^\perp)\cap(\eta+R_Z^\perp)$. This is empty or a coset of $(R_t+R_Z)^\perp$, of size $2^{n-\dim(R_t+R_Z)}$.
- So the fraction is $\le2^{\dim R_Z-\dim(R_t+R_Z)}=2^{\dim(R_t\cap R_Z)-r_t}$.
- Finally, $\hat P_S\preceq\sum_t\hat P_{\xi_t+R_t^\perp}$, since these are commuting coordinate projections (10 Thm 1.4). $\square$

**Corollary 2.2 (wild singleton against a tame class, local frame). Proved.** Let $C$ be a family with union $U_C$ and $\bar\Phi\,\mathrm{span}(C)\subseteq\hat F_S$ for a unimodular $\Phi$. Let $s=2^{-m/2}\omega\mathbf 1_{A}$ be a stabilizer piece. Suppose $\Phi\vert_{A\cap U_C}$ is the restriction of $\lambda Q_s$, with $Q_s$ a stabilizer phase on $A$ and $\lvert\lambda\rvert=1$. Then
$$\epsilon(s,C)^2:=\sup_{0\ne v\in\mathrm{span}(C)}\frac{\lvert\langle s,v\rangle\rvert^2}{\lVert v\rVert^2}\ \le\ \sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R_s)},\qquad R_s=R(\bar Q_s\omega).$$
*Proof.*
- Every $v\in\mathrm{span}(C)$ vanishes off $U_C$, so redefining $\Phi$ off $U_C$ changes neither $\bar\Phi v$ nor the hypothesis. Set $\Phi=\lambda Q_s$ on $A\setminus U_C$.
- Then $\langle s,v\rangle=\langle\bar\Phi s,\bar\Phi v\rangle=\langle\hat P_S\bar\Phi s,\bar\Phi v\rangle$, so $\epsilon\le\lVert\hat P_S\bar\Phi s\rVert$.
- $\bar\Phi s=\bar\lambda2^{-m/2}\bar Q_s\omega\mathbf 1_A$ satisfies Lemma 2.1 with $Z=A$ and $R_Z=R_s$. $\square$

The hypothesis holds automatically when $\Phi=Q$ is a global stabilizer frame. Then $R_s=R_Q(s)$.

**Corollary 2.3 (Kraft-full covers are invisible). Proved.** In Cor 2.2, suppose every block has $r_t\ge\dim R_s+g$. Then
$$\epsilon(s,C)^2\ \le\ B_C\,2^{-g},\qquad B_C=\#\text{blocks}.$$
This holds whatever the overlap pattern of $A$ with the supports in $C$. In particular it holds if $A$ is covered many times over by near-duplicates at codimension $1$. More precisely, only blocks $R_t$ with $\dim R_t-\dim(R_t\cap R_s)<\log_2(4B_C)$ can contribute more than $1/(4B_C)$. These blocks are **nearly nested inside $R_s$**: low-dimensional, since $\dim R_t\le\dim R_s+\log_2(4B_C)$, and nearly contained in the small radical of $s$.
*Proof.* $\dim(R_t\cap R_s)\le\dim R_s\le r_t-g$. $\square$

**Reading.** A heavy wild piece $s$ has, for the frame in question, $\dim R_s<r_\ast=O(\log n)$. The glued web's blocks all have dimension $\ge r_\ast+g$ (the tame threshold of 10 Cor 3.4). So a single wild piece is nearly orthogonal to the **entire** span of a glued web in its frame, however many near-duplicates of $A$ the web contains.
- The Gauss factor per near-duplicate is $2^{-\mathrm{rk}}$ (squared cosine), not $2^{-\mathrm{rk}/2}$. For a block $R_t=\vec A_l\supseteq R_s$ the term is $2^{\dim R_s-m_l}$.
- Kraft-fullness would need about $2^{\mathrm{rk}}$ blocks, and $B_C\le M\ll2^{\mathrm{rk}}$.
- Near-duplicate-induced ill-conditioning *inside* the web is irrelevant, because Thm 1.4 needs no conditioning.

**Remark 2.4 (why this avoids referee 15's transverse-block gap).** Prop 6.3 of route 10 bounds the approximation of $\mathbf 1_Fs$ by $\mathbf 1_FY$. Restricting $Y$ to a subflat $F$ enlarges it: a block transverse to $\vec F$ restricts to *all* $F$-characters and contributes $1$. Cor 2.2 instead bounds the cosine between $s$ and $Y$ on all of $\F_2^n$. A transverse block ($R_t\cap R_s=0$) contributes $2^{-r_t}$, which is tiny. The price is the frame hypothesis: $\Phi$ must restrict to a stabilizer phase on $A_s\cap U_C$. This holds for global frames, and for any $\Phi$ on the part of $A_s$ lying in a single label region. When it fails, cut $A_s$ into cells (§3, Thm 3.1).

**Corollary 2.5 (frame-free fallback). Proved.** With no hypothesis on $\Phi$,
$$\epsilon(s,C)^2\ \le\ \frac{\lvert A\cap U_C\rvert}{\lvert A\rvert}\sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap\vec A)} .$$
*Proof.*
- $\langle s,v\rangle=\langle\bar\Phi\mathbf 1_{U_C}s,\bar\Phi v\rangle$, so $\epsilon\le\lVert\hat P_Sg\rVert$ with $g=\bar\Phi\mathbf 1_{U_C}s$.
- For one block, $\lVert\hat P_{\xi+R^\perp}g\rVert^2=2^{-r}\sum_{C'\in\F_2^n/R}\lvert\sum_{C'}\chi_\xi g\rvert^2$.
- Bound each inner sum by $\lvert C'\cap A\cap U_C\rvert\,2^{-m/2}$, and use $\lvert C'\cap A\rvert\le2^{\dim(R\cap\vec A)}$.
- This gives $2^{-r}2^{-m}\lvert A\cap U_C\rvert\,2^{\dim(R\cap\vec A)}$. Sum over blocks. $\square$

This is useful when the web is directionally transverse to $A_s$. It has no Gauss gain, so it fails exactly on near-duplicate contact.

## 3. Capture theorems with a per-block charge

### 3.1 One frame: tame blocks plus bad blocks

**Setting.** Fix a unimodular $\Phi$. A **bad block** is a unit vector $b_Z=c_Z\psi_Z\mathbf 1_Z$, with $Z$ a flat and $\psi_Z$ a stabilizer phase on $Z$ with radical $R_Z$. A family of pieces is **(tame + bad)-represented** if
$$\bar\Phi\,\mathrm{span}(\text{pieces})\ \subseteq\ \hat F_S+\mathrm{span}\{b_Z:Z\in\mathcal B\},\qquad S=\textstyle\bigcup_t(\xi_t+R_t^\perp).$$
This covers:
- every $\Phi$-tame piece (one block, 10 Lemma 1.2);
- every piece whose twist is a stabilizer function on its own flat (one bad block, $Z=A_j$);
- every piece cut into flat cells, each tame or bad. For example: $\bar\Phi\tau_j$ is tame on the cells of $A_j$ where $\Phi$ agrees with a compatible neighbour, and a stabilizer function on the cells where it agrees with an incompatible one.

Define
- $\mathrm{cost}=\sum_tD(r_t)2^{-r_t}$ (10 Thm 1.4);
- $F_Z$ as in Lemma 1.2, with $\Phi b_Z$ in place of $f$;
- $\theta_Z^2=\sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R_Z)}$ and $\beta^2=\sum_{Z\in\mathcal B}\theta_Z^2$;
- $\gamma=\lVert G_{\mathcal B}-I\rVert$, with $G_{\mathcal B}$ the Gram matrix of the $b_Z$.

**Theorem 3.1 (bad-block Gershgorin). Proved.** If $\beta+\gamma<1$, then for every sub-target $u'$,
$$\mathrm{cap}(\mathrm{span};u')\ \le\ \frac{\mathrm{cost}+\sum_{Z\in\mathcal B}F_Z}{1-\beta-\gamma} .$$
*Proof.* Write $\bar\Phi v=y+w$, with $y\in\hat F_S$ and $w=\sum_Za_Zb_Z$, and put $A^2=\sum\lvert a_Z\rvert^2$.
- $\lVert w\rVert^2\ge(1-\gamma)A^2$.
- $\lvert\langle y,w\rangle\rvert\le\sum_Z\lvert a_Z\rvert\lvert\langle y,b_Z\rangle\rvert=\sum_Z\lvert a_Z\rvert\lvert\langle y,\hat P_Sb_Z\rangle\rvert\le\lVert y\rVert\sum_Z\lvert a_Z\rvert\theta_Z\le\beta\lVert y\rVert A$, by Lemma 2.1 and Cauchy–Schwarz.
- So $\lVert v\rVert^2\ge\lVert y\rVert^2+(1-\gamma)A^2-2\beta\lVert y\rVert A\ge(1-\beta-\gamma)(\lVert y\rVert^2+A^2)$.
- $\lvert\langle v,u'\rangle\rvert=\lvert\langle y+w,\bar\Phi u'\rangle\rvert\le\lVert y\rVert\lVert\hat P_S\bar\Phi u'\rVert+\sum_Z\lvert a_Z\rvert\sqrt{F_Z}\le(\lVert y\rVert^2+A^2)^{1/2}(\mathrm{cost}+\sum_ZF_Z)^{1/2}$. Here $\lVert\hat P_S\bar\Phi u'\rVert^2\le\mathrm{cost}$ is 10 Thm 1.4 / Lemma 1.3. $\square$

*Tools for $\gamma$.* For two bad blocks, $\lvert\langle b_Z,b_{Z'}\rangle\rvert=2^{\dim(Z\cap Z')-(z+z')/2-\mathrm{rk}_{ZZ'}/2}$, where $\mathrm{rk}_{ZZ'}$ is the rank of $\bar\psi_Z\psi_{Z'}$ on $Z\cap Z'$ (Gauss modulus, 15 §(5)), and it is $0$ if $Z\cap Z'=\emptyset$. The Schur test with weights $2^{z/2}$ gives
$$\gamma\ \le\ \max_{Z}\ \sum_{Z'\ne Z}2^{-\mathrm{codim}_Z(Z\cap Z')-\mathrm{rk}_{ZZ'}/2}.$$
*Check.* $\lvert G_{ZZ'}\rvert2^{z'/2}/2^{z/2}=2^{\dim(Z\cap Z')-z-\mathrm{rk}/2}$. The Schur test for a symmetric nonnegative kernel $K$ with $Kp\le\lambda p$ gives $\lVert K\rVert\le\lambda$.

**Corollary 3.2 (Gauss–Kraft singleton theorem). Proved.** Let $\mathcal H$ be any family of stabilizer pieces. For $j\in\mathcal H$ put
$$\gamma_j=\sum_{l\ne j}2^{-c_{jl}-\rho_{jl}/2},\qquad c_{jl}=\mathrm{codim}_{A_j}(A_j\cap A_l),\quad \rho_{jl}=\mathrm{rk}(\psi_{jl}\text{ on }A_j\cap A_l),$$
with the term $0$ for disjoint supports. If $\max_j\gamma_j\le\gamma<1$, then $\lambda_{\min}(G_{\mathcal H})\ge1-\gamma$ and $\mathrm{cap}(\mathcal H)\le(1-\gamma)^{-1}\sum_jF_j$.
*Proof.* Theorem 3.1 with $\Phi=1$, no tame blocks, and one bad block per piece. $\square$

This is 03 Cor 6.2 (Kraft) with the Gauss factor $2^{-\rho/2}$ inserted. That factor is what makes it useful. Pairs with $\rho_{jl}\ge2\log_2(4M)$ contribute $\le1/(4M)$ each, so at most $\tfrac14$ in total. So $\gamma_j>\tfrac12$ forces **compatible Kraft mass**
$$\kappa^{\rm c}_j:=\sum_{l:\ \rho_{jl}<2\log_2(4M)}2^{-c_{jl}}\ >\ \tfrac14 .$$
Call such a piece **crowded**. Uncrowded families of any size, dimension, phase pattern, holonomy and frustration are closed, with charge $F_j$ per piece.

### 3.2 One global frame, with low and private pieces

**Theorem 3.3 (global-frame hybrid with wild singletons). Proved.** Let $Q$ be a global stabilizer frame and $\eta\in(0,1]$. Partition the pieces as $L\sqcup H_{\rm lo}\sqcup H_{\rm t}\sqcup H_{\rm w}$:
- $L$: private fraction $\ge\eta$;
- $H_{\rm lo}$: arbitrary, with union $U$ and flats $\mathcal A_{\rm lo}$;
- $H_{\rm t}$: $Q$-tame, with blocks $R_t=R_Q(\tau_t)$ of dimension $r_t$;
- $H_{\rm w}$: $Q$-wild, used as bad blocks $b_j=\bar Q\tau_j$, with $Z=A_j$ and $R_Z=R_Q(\tau_j)$.

Let $\beta,\gamma$ be as in Thm 3.1 for $\mathcal B=H_{\rm w}$. Let $\theta$ be 10 Lemma 3.2's directional Kraft sum of $\mathcal A_{\rm lo}$ against $\{R_t\}$. Put $\theta_b^2=\sum_{j\in H_{\rm w}}\sum_{A\in\mathcal A_{\rm lo}}2^{\dim(A\cap A_j)-m_j}$ and $\kappa^2=2\max(\theta,\theta_b)^2/(1-\beta-\gamma)$. If $\beta+\gamma<1$ and $\kappa<1$, then
$$\sqrt{\mathrm{cap}}\ \le\ \sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{\frac{\mathrm{cost}+\sum_{j\in H_{\rm w}}F_j}{(1-\beta-\gamma)(1-\kappa^2)}} .$$
*Proof.* This is 10 Thm 3.5 (refereed Correct) with $\tilde v_{\rm hi}$ replaced by the tame-plus-bad vector.
- Write $v=v_L+v_{\rm lo}+v_{\rm hi}$, $y=v-v_L$, and $\bar Qv_{\rm hi}=t+w$ as in Thm 3.1.
- By Thm 3.1's Gram step, $\lVert t+w\rVert^2\ge(1-\beta-\gamma)(\lVert t\rVert^2+A^2)$.
- Mass on $U$: $\lVert\mathbf 1_Ut\rVert\le\theta\lVert t\rVert$ by 10 Lemma 3.2. Also $\lVert\mathbf 1_Uw\rVert\le\sum\lvert a_j\rvert\lVert\mathbf 1_Ub_j\rVert\le A\theta_b$, because $\lVert\mathbf 1_Ub_j\rVert^2=\lvert U\cap A_j\rvert/\lvert A_j\rvert$. Hence $\lVert\mathbf 1_U(t+w)\rVert\le\kappa\lVert t+w\rVert$.
- Off $U$, $\bar Qv_{\rm hi}=\bar Qy$. So $\lVert t+w\rVert^2\le\lVert y\rVert^2+\kappa^2\lVert t+w\rVert^2$, i.e. $\lVert t+w\rVert\le\lVert y\rVert/\sqrt{1-\kappa^2}$.
- Decompose $\langle v,u\rangle=\langle v,\Pi_Uu\rangle+\langle v_L,\Pi_{U^c}u\rangle+\langle v_{\rm hi},\Pi_{U^c}u\rangle$, exactly as in 10 Thm 3.3 step 4.
- The last term is $\langle t+w,\bar Q\Pi_{U^c}u\rangle$. Bound it as in Thm 3.1: $\le(\lVert t\rVert^2+A^2)^{1/2}(\mathrm{cost}+\sum F_j)^{1/2}$.
- Finish with $\lVert y\rVert\le(1+\sqrt{M_L/\eta})\lVert v\rVert$ (03 Lemma 2.1). $\square$

**Caution on the private factor.** The factor $(1+\sqrt{M_L/\eta})^2\approx M_L/\eta$ multiplies the bad-block charges. In 10 Thm 3.3 it multiplies only the exponentially small Fourier cost. Here it would turn $\sum F_j\le MF$ into $M^2F$, **unless the wild pieces are high-dimensional**. Then Lemma 1.2 gives $F_j\le D(m_j)^22^{-m_j}/N\le F/M^2$, which is the regime of interest. With $L=\emptyset$ there is no factor, and the charge $F_j\le F$ may be used for wild pieces of any dimension.

**Corollary 3.3' (explicit class). Proved.** Take $\eta=\tfrac12$ and suppose:
- $H_{\rm lo}$ has dimension $\le T$, where $T\ge2k\log_2T+2\log_2M+C_k$ (so $D(T)^22^{-T}\le\rho_k/M^2$);
- every $Q$-wild piece has dimension $\ge T+2\log_2M+3$ and $\dim R_Q<r_\ast$;
- every $Q$-tame piece has $r_t\ge\max(r_\ast+2\log_2M+4,\ T+2\log_2M+3)$, with total cost $\le F/(8M)$;
- the wild pieces satisfy $\gamma\le\tfrac14$ (uncrowded among themselves).

Then the conditions of Theorem 3.3 hold:
- $\beta^2\le M\cdot M\cdot2^{r_\ast-r_t}\le\tfrac1{16}$;
- $\theta^2,\theta_b^2\le M^22^{T-(T+2\log_2M+3)}=\tfrac18$;
- $\kappa^2\le2\cdot\tfrac18/\tfrac12=\tfrac12$;
- $\sum_{\rm w}F_j\le F/M$.

Hence
$$\mathrm{cap}\ \le\ C\Big(\frac{M\,D(T)}N+MF\Big),\qquad \chi_\delta\ \ge\ c\,(1-\delta^2)\frac{N}{D(T)+\rho_k}.$$
*Proof.* Substitute into Theorem 3.3. Use $\dim(R_t\cap R_Q(s))\le\dim R_Q(s)<r_\ast$ for $\beta$, and $2^{\dim(A\cap A_j)-m_j}\le2^{T-m_j}$ for $\theta_b$. The third term squared is $\le(1+2\sqrt M)^2\cdot4\cdot(F/(8M)+F/M)\le C F$. $\square$

**What is new here.** The wild set $H_{\rm w}$ is **unbounded in number** (up to $M$). It has any transverse excess, including **0**: wild pieces may be near-duplicates of web pieces with Kraft-full contact. It has any disagreement pattern with the web: quadratic holonomy, many small overlaps, deep lattice flats. The only conditions are that wild pieces do not crowd *each other*, and a radical gap between wild radicals and tame blocks.
- Compare 17 Thm 3.2: $\le\eta n/(k+1)$ arbitrary pieces.
- Compare 10 Thm 5.3: needs every class glued.
- In the global frame, 17's "embedded wild pieces" (§5 of 17) are closed unless they are crowded.

**Why a global frame removes gluing issues. Proved (observation).** Thm 1.4 needs no cocycle condition: each piece is represented by *its own* twisted radical. For a global $Q$, $\bar Q\omega_j$ is a stabilizer phase on $A_j$ with form $(\beta_{\omega_j}+\beta_Q)\vert_{\vec A_j}$. So $Q$-tameness is a property of the pair (piece, $Q$) alone.
- Constant and character holonomy (Prop 2.3, Thm 2.4) never enters.
- Disagreements on small overlaps never enter.
- Deep lattice flats (15 (F3)) never enter.

The price: a web glued only by a non-stabilizer $\Phi$ need not be tame for any global $Q$. That requires different Hessians on the same directions in different places ("direction holonomy", e.g. 17 Example 2.3's parallel cosets).

### 3.3 Several global frames

**Proposition 3.4 (tight-hull cross-frame bound). Proved.** Let $C_1,C_2$ be families with $\bar Q_i\,\mathrm{span}(C_i)\subseteq\hat F_{S_i}$ for global frames $Q_1,Q_2$. Let $C_i$ have $B_i$ blocks, all of dimension $\ge r^{(i)}_{\min}$. Suppose $U_2=\bigcup_{C_2}A_l$ lies in a flat $Z$ of dimension $z$. Let $r_Z=\dim R(\bar Q_1Q_2\vert_Z)$. Then
$$\epsilon_{12}^2\ \le\ B_1B_2\,2^{\,z+r_Z-r^{(1)}_{\min}-r^{(2)}_{\min}} .$$
*Proof.* This is 10 Prop 5.2 (refereed Correct) with the single cell $W=Z$.
- The partition hypothesis there is used only to write $\langle v_1,v_2\rangle=\sum_x\bar g_1\,\psi\,g_2$ with $\psi$ a stabilizer phase on each cell.
- Here $v_2$ vanishes off $Z$, so $\langle v_1,v_2\rangle=\sum_{x\in Z}\bar g_1\,(\bar Q_1Q_2)\,g_2$ exactly, with $g_i=\bar Q_iv_i$. The phase $\bar Q_1Q_2\vert_Z$ is a stabilizer phase because both frames are global.
- Prop 5.2 gives $\epsilon^2\le\alpha_{12}\alpha_{21}$, with $\alpha_{12}=\sum_{t\in C_2}2^{\frac{z+r_Z}2-\dim(R^{(2)}_t+R_Z)}$ and symmetrically for $\alpha_{21}$.
- Bound $\dim(R_t+R_Z)\ge\dim R_t$. $\square$

*Reading.* Put $e_2=z-r^{(2)}_{\min}$, the **hull excess** of $C_2$ plus the worst $Q_2$-rank inside it. Then $\epsilon_{12}^2\le B_1B_2\,2^{e_2+r_Z-r^{(1)}_{\min}}$. Two frames are nearly orthogonal when the second cluster is tight ($e_2$ small), their relative form is nearly full rank on its hull ($r_Z$ small), and the first frame's blocks are larger than both.

**Lemma 3.5 (merge or separate). Proved.** In the setting of Prop 3.4, let $l\in C_2$ have $Q_2$-radical $R^{(2)}_l$. Then
$$R_{Q_1}(\tau_l)\ \supseteq\ R^{(2)}_l\cap R_Z,\qquad\text{so}\qquad\dim R_{Q_1}(\tau_l)\ \ge\ \dim R^{(2)}_l+r_Z-z .$$
*Proof.* Take $h\in R^{(2)}_l\cap R_Z$ and $h'\in\vec A_l\subseteq\vec Z$. Over $\F_2$,
$$(\beta_{\omega_l}+\beta_{Q_1})(h,h')=(\beta_{\omega_l}+\beta_{Q_2})(h,h')+(\beta_{Q_2}+\beta_{Q_1})(h,h').$$
The first term is $0$ because $h\in R^{(2)}_l$, the radical of the first form on $\vec A_l$. The second is $0$ because $h\in R_Z$ and $h'\in\vec Z$. So $h\in\ker(\beta_{\omega_l}+\beta_{Q_1})\vert_{\vec A_l}=R_{Q_1}(\tau_l)$. Both subspaces lie in $\vec Z$. $\square$

**Dichotomy.** Let $e=z-\min_lr^{(2)}_l$ and fix thresholds $s$ and $r_\sharp$.
- If $r_Z\ge s$, every member of $C_2$ is $Q_1$-tame of order $\ge s-e$. **Merge** $C_2$ into frame $Q_1$.
- If $r_Z<s$, then $\epsilon_{12}^2\le B_1B_2\,2^{e+s-r^{(1)}_{\min}}$. **Separate.** This is small when $r^{(1)}_{\min}\ge s+e+\log_2(16B_1B_2)$.

The two branches need a **radical gap**: merged pieces have order only $s-e$, while separation needs frame-1 blocks $\ge s+e+O(\log M)$. This is the (R1) window, reappearing in radical form.

**Theorem 3.6 (multi-global-frame capture). Proved.** Suppose the high pieces are split into:
- frames $C_0,\dots,C_p$, each tame for a global $Q_i$;
- bad singletons $\mathcal B$.

Let $B$ be the symmetric matrix on the nodes $\{0,\dots,p\}\cup\mathcal B$ with entries:
- $B_{ii'}$: Prop 3.4, whenever one of the two clusters lies in a flat;
- $B_{i,Z}=\theta^{(i)}_Z$: Lemma 2.1 in frame $Q_i$, since every piece is a stabilizer function in every global frame;
- $B_{ZZ'}$: the Gauss entries of Thm 3.1.

If $\lVert B\rVert\le\tfrac12$, then $\mathrm{cap}(\text{high part})\le2\big(\sum_i\mathrm{cost}_{Q_i}(C_i)+\sum_{Z\in\mathcal B}F_Z\big)$. Low and private pieces combine as in Theorem 3.3.
*Proof.* Lemma 1.1, with $\kappa_i=\mathrm{cost}_{Q_i}(C_i)$ (10 Thm 1.4) and $\kappa_Z=F_Z$. $\square$ The combination with low and private pieces is the proof of Thm 3.3 with $t$ replaced by $\sum_it_i$ and Lemma 3.2 applied per frame. It is routine, but I label that sentence **Sketch**.

## 4. Adversary tests

All statements in §§1–3 are inequalities proved for every family, so these are consistency checks. They also record where each family lands.

**4.1 Referee 15's sliding-window frustrated cycle. Closed twice (Proved).** Pieces $V_i=\mathrm{span}(e_{i+1},\dots,e_{i+m})$ for $0\le i\le j=\lfloor m/3\rfloor$, with $\omega_i=(-1)^{G+H_i}$ and $H_i=\sum_{s\le i}y_{j+2s-1}y_{j+2s}$.
- *Exact Gram.* For $i<i'$ with $d=i'-i$: $V_i\cap V_{i'}=\mathrm{span}(e_{i'+1},\dots,e_{i+m})$ has dimension $m-d$. The coordinates of $H_{i'}-H_i$ are $j+2s-1,j+2s$ for $i<s\le i'$, and they lie in $[i'+1,i+m]$ because $j+1\ge i'+1$ and $3j\le m$. So the relative phase is a product of $d$ disjoint factors $(-1)^{ab}$. Each has Gauss sum $+2$ over $\F_2^2$. Hence $\langle\tau_i,\tau_{i'}\rangle=2^{-m}\cdot2^{m-3d}\cdot2^d=4^{-d}$, which is positive.
- The Gram matrix is the Kac–Murdock–Szegő matrix $(4^{-\lvert i-i'\rvert})$, with spectrum in $[\tfrac{1-1/4}{1+1/4},\tfrac{1+1/4}{1-1/4}]=[\tfrac35,\tfrac53]$. So $\mathrm{cap}\le\tfrac53\sum_iF_i$. Cor 3.2's Schur bound gives $\gamma=2\sum_{d\ge1}4^{-d}=\tfrac23$, i.e. $\lambda_{\min}\ge\tfrac13$.
- *Global frame.* For $Q=(-1)^G$, piece $i$ has $Q$-form $H_i\vert_{V_i}$ of rank $2i\le2m/3$. So $\dim R_Q\ge m/3$: **every piece is $Q$-tame**, with cost $\sum_iD(m-2i)2^{-(m-2i)}$. The "frustration" is invisible in the global frame. It was an artefact of first-piece gluing.

**4.2 17's Example 4.3 (disjoint translates of 4.1).** The supports are pairwise disjoint, so the Gram matrix is block-diagonal with KMS blocks. **Closed (Proved):** $\mathrm{cap}\le\tfrac53\sum F_i$. Alternatively $Q=(-1)^{G(y)}$, a function of the first $m+j$ coordinates only, makes every copy tame. The $\omega(n)$ kills that 17 needed are replaced by a Gram computation.

**4.3 Kerdock / Kerdock-dual clusters** ($p$ pieces on one $\sigma$-flat, pairwise relative rank $\ge\sigma-O(1)$). As bad blocks, $\gamma\le(p-1)2^{-\sigma/2+O(1)}$. Thm 3.1 applies iff $p\lesssim2^{\sigma/2}$: exactly at the round-21 amplification boundary, as it must be, and the same as 10 Thm 5.3. In the residual regime ($\sigma\ge T$, $p\le M$) it always applies. A Kerdock cluster **embedded in a $Q$-glued web** is in Cor 3.3': the cluster pieces are $Q$-wild (at most one is $Q$-close) and mutually uncrowded. It is in no earlier proved class unless the cluster is glued separately.

**4.4 Nested chain** $A_1\subset\dots\subset A_t$, all dimensions, $\pm1$-linear phases. In $Q=1$ every piece is tame with $R_Q=\vec A_j$. The low members go to $H_{\rm lo}$, and $\theta$ is the window (R1), unchanged (15: $\theta^2=2^{1-g}$). As singletons, Cor 3.2 fails: $c_{jl}=0$ for $l>j$, so $\gamma_j\ge t-j$. Yet the true Gram $(2^{-\lvert d_i-d_j\rvert/2})$ is well-conditioned. The weighted Schur bound is lossy for nested pieces, and tame handling is the right one. No contradiction.

**4.5 32/31 family** (6-sets through $0$). As singletons, $\gamma\approx M2^{-6}$ because they all meet at the origin: Cor 3.2 fails for $M>32$. They are private ($\pi=31/32$) and handled by $L$ in Thm 3.3, sharply (15 §(3)). No contradiction. It shows that $L$ cannot be dropped from Thm 3.3.

**4.6 16/15 sieve pair on a 10-set.** Two pieces on one 9-flat with relative phase $i^{\lvert x\rvert}$ of rank $8$, so $\lvert\langle\tau_1,\tau_2\rangle\rvert=2^{-4}$. Thm 3.1 with two bad blocks gives $\mathrm{cap}\le(F_1+F_2)/(1-\tfrac1{16})=\tfrac{16}{15}\cdot2F$. **This is exactly the true value.** Theorem 3.1 is sharp here.

**4.7 Whole-cube sieve pair** ($\mathbf 1_P$ and $i^{\lvert x\rvert-k}\mathbf 1_P$, dimension $n-1$). Relative rank $\ge n-2$, so $\gamma\le2^{-(n-2)/2}$ and $\mathrm{cap}\le(1+o(1))(F_1+F_2)$. This is consistent with 17 §6: the pair is far from a $\delta$-approximant.

**4.8 Kraft-full embedded wild piece (new calibration). Proved.** Let $A=\F_2^m\times\{0\}$, and let $\omega$ be a phase on $A$ with $\beta_\omega$ of full rank. Take a web of $P\le M$ pieces $A_l=H_l\oplus\langle f_l\rangle$ with phase $1$. Here $H_l$ runs over *all* hyperplanes of $A$ through $0$ (up to $P$ of them) and the $f_l$ are new independent directions. Then:
- every $A_l$ meets $A$ in codimension $1$;
- the web is glued by $Q=1$;
- the Kraft sum of the web over $A$ is $P/2\gg1$.

Cor 2.2 with $R_s=R(\omega)=0$ gives $\epsilon(s,\text{web})^2\le\sum_l2^{-m}=P2^{-m}$. The pairwise inner products are $\lvert\langle s,\tau_l\rangle\rvert=2^{-m}\lvert\sum_{H_l}\omega\rvert\le2^{-m}2^{(m-1)/2+1/2}$, so Cor 2.2 is tight up to the union bound. Contrast Cor 2.5 (no Gauss gain): it gives $\approx P/2$, which is vacuous. Contrast 03 Cor 6.2 (Kraft): also vacuous.

**4.9 A crowded drifting family (Sketch).** Thicken 4.1: replace each $V_i$ by a cluster of $2^c$ near-duplicates carrying the same phase $\omega_i$, and let the per-step rank be $\rho$, over a long drift with $L\gg m/\rho$ steps.
- Every piece is crowded (rank-$0$ Kraft mass $\approx1$ inside its cluster).
- No single global frame makes all pieces tame, since the total drift has rank $\gg m$.
- *Segmenting.* Choose segments of $m/(2\rho)$ consecutive clusters, with frame $Q_a$ at each segment's midpoint.
  - Members have $Q_a$-rank $\le m/2$, so they are tame.
  - Consecutive segment frames differ by rank $\approx m/2$ on the shared directions. Segments two apart are nearly full rank.
  - The hull excess of a segment is $e\approx m/(2\rho)+c$.
- Prop 3.4 for segments two apart: $\epsilon^2\le M^22^{e+r_Z-m/2}$, which is small when $\rho\ge2$ and $r_Z\le m/4$.
- **Adjacent segments** have relative form of rank only $\approx m/2$ on a hull of dimension $\approx m+e$. So $r_Z\approx m/2$ and Prop 3.4 gives $2^{e}$: **fails**. Lemma 3.5 does not merge them either, since $s-e\approx m/2-e$ is still tame, but merging adjacent segments recreates the drift problem.
- An overlapping-segment scheme with frames at spacing $m/(4\rho)$ and pieces assigned to their nearest frame looks workable. I have not checked the $\lVert B\rVert$ bound. This family is the **model of the residual**: it is not a capture adversary (coverage kills it, as for 4.1), but it defeats the present multi-frame bookkeeping.

## 5. What remains, precisely

### 5.1 Sharpened anatomy

**Theorem 5.1 (anatomy modulo uncrowded wildness). Proved.** Suppose $\mathrm{cap}\ge1-\delta^2$, $M\le(1-\delta^2)/(CF)$ and $M\,D(T)\le(1-\delta^2)N/C$, with $T\ge2k\log_2T+2\log_2M+C_k$ and $C=C_k$ large. Fix **any** global stabilizer frame $Q$ and any family $\mathcal Z$ of flats. Classify the heavy pieces ($\pi_j<\tfrac12$) of dimension $>T':=T+2\log_2M+3$ by their $Q$-radical:
- $H_{\rm t}$: $\dim R_Q\ge r_\ast+2\log_2M+4$;
- $H_{\rm win}$: $r_\ast\le\dim R_Q<r_\ast+2\log_2M+4$ (the radical window);
- $W_Q$: $\dim R_Q<r_\ast$.

Let $K_Q\subseteq W_Q$ be the pieces with $\sum_{l\in W_Q,l\ne j}2^{-c_{jl}-\rho_{jl}/2}>\tfrac14$ (the **crowded wild** pieces). Then at least one of the following holds:
- (a) $K_Q\cup H_{\rm win}\cup\mathcal Z$ covers $\ge(1-\delta^2)N/C$ points of $\Lambda$;
- (b) the directional Kraft sum of $\{A_j:j\in K_Q\cup H_{\rm win}\text{ or heavy of dim}\le T'\}\cup\mathcal Z$ against the $Q$-radicals of $H_{\rm t}$ exceeds $\tfrac18$, or the same sum against the supports $A_j$, $j\in W_Q\setminus K_Q$, exceeds $\tfrac18$;
- (c) the tame cost exceeds $F/(8M)$. This is impossible by the choice of $r_\ast$: take $r_\ast\ge k\log_2n+3\log_2M+k\log_2r_\ast+C_k$ as in 10 Cor 3.4.

*Proof.* Otherwise apply Theorem 3.3 with $\eta=\tfrac12$, $H_{\rm lo}=$ (heavy of dimension $\le T'$) $\cup\,K_Q\cup H_{\rm win}$, $U=\bigcup_{H_{\rm lo}}A_j\cup\bigcup\mathcal Z$, $H_{\rm w}=W_Q\setminus K_Q$ and $H_{\rm t}$ as given.
- Deleting $K_Q$ only lowers the rows of the remaining wild pieces, so $\gamma\le\tfrac14$.
- $\beta^2\le\tfrac1{16}$, as in Cor 3.3'.
- $\theta,\theta_b\le1/\sqrt8$ by not-(b), so $\kappa^2\le\tfrac12$.
- By not-(a), $\lvert\Lambda\cap U\rvert<(1-\delta^2)N/C+M\,D(T')$. Also $M\,D(T')\le(1+O(\log M/T))^kM\,D(T)$, which is small after enlarging $C$.
- The third term squared is $O(F)$, as in Cor 3.3'.

So $\mathrm{cap}\le C'(1-\delta^2)/C<1-\delta^2$ for $C$ large, a contradiction. $\square$

**Comparison.** 10 Thm 5.1 (with 15's fix) said: for every unimodular $\Phi$, the *wild* pieces cover $\Omega(N)$ or the window fails. Theorem 5.1 says: for every **global** $Q$, the **crowded** wild pieces, together with the radical window, cover $\Omega(N)$, or the directional window fails. Uncrowded wild pieces are paid for in full:
- any number of them;
- any embedding in the web (transverse excess $0$ allowed);
- any quadratic holonomy;
- any small-overlap pattern.

Also (Proved, as in 17 Prop 4.1): $\lvert K_Q\cup H_{\rm win}\rvert\ge(1-\delta^2)N/(C\,D(d_{\max}))$.

### 5.2 The residual configuration

A counterexample with $M\le n^{2+\epsilon}$ must contain, **for every global frame $Q$**, one of:

- **(W) radical window.** $\Omega(N)$ layer points are covered by heavy pieces whose $Q$-radical lies in $[r_\ast,r_\ast+O(\log M))$, or a tame block is nearly nested in the direction of such a piece or of a low piece. This is (R1) in radical form. It is untouched here.
- **(K) crowded wild clusters.** $\Omega(N)$ layer points are covered by $Q$-wild pieces (radical $O(\log n)$, i.e. $Q$-rank $\ge m-O(\log n)$) each of which has Gauss-weighted compatible Kraft mass $>\tfrac14$ among the other $Q$-wild pieces. Such a piece has near-duplicates with relative rank $<2\log_2(4M)$ on overlaps of codimension $O(\log M)$ in it.

(K) is the only new-type obstruction left. By Lemma 3.5 and Prop 3.4, a crowded cluster $K$ that is **tight** is handled by a second frame $Q_K$ (the global extension of any member's phase, which makes the cluster tame of order $\ge m-O(\log M)$), in one of two ways:
- it **merges** into $Q$ (impossible here, since members are $Q$-wild); or
- it is **separated** from $Q$'s tame part, with $\epsilon^2\le M^22^{e+r_Z-r_{\min}}$.

Tight means hull excess $e=O(\log M)$: all members lie in a flat of dimension $\le\min\dim R_{Q_K}+O(\log M)$. Wild-against-$Q$ gives $r_Z$ small (Lemma 3.5 contrapositive: $r_Z<r_\ast+e$). So **tight crowded clusters are separable** once $r_{\min}(Q)\ge r_\ast+2e+O(\log M)$, which is again a radical-window condition. Between two tight clusters the same argument applies. Hence:

**Proposition 5.2 (reduction). Proved for the first two items** (by Thm 3.6, Prop 3.4, Lemma 3.5 and Thm 5.1). **The third item is a description** of what the bookkeeping does not cover, not a theorem. A counterexample must, for every global $Q$, contain one of:
- (W);
- **non-tight crowded wild clusters**: crowded $Q$-wild pieces whose compatible neighbourhoods cannot be covered by flats of dimension $\le$ (their own $Q_K$-radical) $+\,O(\log M)$;
- a failure of the $\lVert B\rVert\le\tfrac12$ bookkeeping among $\omega(1)$ tight clusters overlapping one another. A single overlap entry is controlled by Prop 3.4. What is not controlled is the row sum when a point lies in $\gg$ polylog many clusters with pairwise distinct frames.

The model of the second item is 4.9: long drifting chains of Kraft-full clusters whose Hessian drifts by near-full rank. There, adjacent segment frames are neither mergeable nor separable by Prop 3.4.

**Conjecture 5.3 (local cross-frame bound).** For global frames $Q_1,Q_2$ and families $C_i$ tame for $Q_i$ with blocks of dimension $\ge r$,
$$\epsilon_{12}^2\ \le\ \mathrm{poly}(B_1B_2)\,2^{-(r-r_{12})},\qquad r_{12}=\max_{l_1\in C_1,\,l_2\in C_2,\,A_{l_1}\cap A_{l_2}\ne\emptyset}\dim R\big(\bar Q_1Q_2\vert_{A_{l_1}\cap A_{l_2}}\big)+\text{(codimension of that overlap in }A_{l_i}).$$
That is, the hull in Prop 3.4 can be replaced by pairwise overlaps. Evidence:
- It holds for tight clusters (Prop 3.4).
- It holds for singletons (Lemma 2.1, with no support information at all).
- It is consistent with 4.1–4.8.

The obstacle is the uncertainty principle. Prop 5.2's Schur test works on the Fourier side and cannot see that $v_1$ and $v_2$ are localised on different parts of a large hull. A proof would need a joint space–frequency partition: cut $v_2$ along the pieces of $C_1$ it meets, while keeping near-orthogonality of the parts. That is the same difficulty as the CCP of round 21, but now only across two *individually tame* frames, which is a strictly smaller problem.

**Conjecture 5.4 (frame covering).** Every family of $M$ heavy pieces of dimension $\ge T=n^{\Omega(1)}$ admits global frames $Q_0,\dots,Q_p$ and a bad set $\mathcal B$ such that:
- each crowded piece is $Q_i$-tame of order $\ge r_\ast+O(\log M)$ for its frame;
- the matrix $B$ of Thm 3.6 (with Conj 5.3 entries) has norm $\le\tfrac12$;

all up to a radical window of width $O(\log M)$.

Conj 5.3 + Conj 5.4 + a resolution of (W) together give $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)F$. Via the transfer, that gives $\chi_\delta(D^n_k)=n^k/\mathrm{polylog}$ and $\chi(T^m)=\tilde\Omega(m^3)$.

### 5.3 What 17's suggestion becomes

17 proposed to "apply the multi-class Gershgorin after cutting the web along incompatible pairs, so that each wild piece is its own class". Findings:
1. **Cutting is unnecessary for uncrowded wild pieces.** Cor 3.2/3.3' treat them as singletons, with charge $F_j\le F$, and in fact $\ll F$ for high pieces.
2. **The cross-class norm for a singleton is the radical sum (Lemma 2.1), not a Kraft sum.** Kraft-full near-duplicate covers of the wild piece by the glued class cost nothing. Only tame blocks nested inside the wild piece's radical cost anything, and those are window objects.
3. **The Gauss factor is squared** ($2^{-\mathrm{rk}}$ per block in $\epsilon^2$). This is why polynomially many near-duplicates cannot accumulate.
4. **Cutting along incompatible pairs is needed only when the frame is not a stabilizer phase on $A_s$.** Using global frames avoids it altogether, and the potential becomes a function of the Hessians $\{\beta_{\omega_l}\}$ and the directions $\{\vec A_l\}$ only. This fits 17 Prop 2.5: kills leave relative Hessians invariant, and here only Hessians matter.
5. **The monotone potential under deletion** is $\max_j\gamma_j$ (rows only decrease under deletion) together with the radical sums $\theta_Z$ (also monotone). Theorem 5.1 is the resulting deletion argument: delete the crowded pieces into the coverage term.

## Hand-back

**Does it close the problem?** No. There is no bound for all families, so nothing transfers to $T$ yet.

**Main results.**
1. **Proved, Lemma 1.1 and Lemma 1.2 (the charge is free).** Classes combine at $\sum\kappa_i/(1-\lVert B\rVert)$. A single stabilizer vector on a $z$-flat is charged $F_Z\le\min(\rho_k,D(z)^22^{-z})/N$, which is $\ll F$ for $z\gtrsim2k\log z+\log M$. So "charge $O(F)$ per wild piece" is automatic. The whole question is the conditioning $\lVert B\rVert$. The Gram–Schmidt identity makes 10's "Next step" question exact.
2. **Proved, Lemma 2.1 and Cor 2.2/2.3 (radical lemma).** If the frame is a stabilizer phase on $A_s$ (automatic for global frames), then
$$\cos^2(s,\text{tame class})\le\sum_t2^{-\mathrm{codim}_{R_t}(R_t\cap R(s))}.$$
**Kraft-full near-duplicate covers are invisible.** Only tame blocks nested in the wild piece's (small) radical count, which is the window. This answers the brief's question affirmatively in any stabilizer frame. It also avoids referee 15's transverse-block gap in 10 Prop 6.3: transverse blocks contribute $2^{-r_t}$ here, not $1$.
3. **Proved, Theorem 3.1 (bad-block Gershgorin).** In one frame: tame blocks plus any number of stabilizer "bad blocks" on flats give $\mathrm{cap}\le(\mathrm{cost}+\sum F_Z)/(1-\beta-\gamma)$, where $\beta$ = radical sums and $\gamma$ = Gauss-weighted Kraft among bad blocks. **Sharp on 16/15** (gives exactly $\tfrac{16}{15}\cdot2F$).
4. **Proved, Cor 3.2 (Gauss–Kraft singleton theorem).** $\gamma_j=\sum_l2^{-c_{jl}-\rho_{jl}/2}\le\gamma<1$ for all $j$ gives $\mathrm{cap}\le\sum F_j/(1-\gamma)$, for any geometry, holonomy or frustration.
   - **Referee 15's frustrated cycle:** exact Gram $(4^{-\lvert i-i'\rvert})$ (KMS), spectrum $\subseteq[3/5,5/3]$. It is also $Q$-tame for $Q=(-1)^G$.
   - **17's Example 4.3:** block-diagonal, closed with no kills.
   - Frustration per se is harmless. Only **crowded** frustration matters.
5. **Proved, Theorem 3.3 / Cor 3.3' (global-frame hybrid).** Private + low + $Q$-tame + **any number** of $Q$-wild pieces that do not crowd each other, including wild pieces embedded in the web with transverse excess $0$, any quadratic holonomy and any small-overlap pattern: $\chi_\delta\ge c(1-\delta^2)N/(D(T)+\rho_k)$. This strictly contains the $Q$-glued parts of 10 Cor 3.4 and 17 Thm 3.2 (17 needed $\le\eta n/(k+1)$ wild pieces).
6. **Proved, Prop 3.4 + Lemma 3.5 + Thm 3.6 (multi-frame).** Two global frames are nearly orthogonal if one cluster is tight: $\epsilon^2\le B_1B_2\,2^{z+r_Z-r^{(1)}_{\min}-r^{(2)}_{\min}}$. Otherwise the cluster merges: $R_{Q_1}(\tau)\supseteq R_{Q_2}(\tau)\cap R_Z$. The two branches are separated by a radical window.
7. **Proved, Theorem 5.1 (sharpened anatomy).** For **every global frame $Q$**, a counterexample needs $\Omega(N)$ layer points covered by *crowded* $Q$-wild pieces or radical-window pieces, or a violated directional Kraft condition. Uncrowded wildness is fully paid.
8. **Conjectures 5.3 (local cross-frame bound: hull replaced by pairwise overlaps) and 5.4 (frame covering).** Together with (W), they would give $\mathrm{cap}\le C_kM\,\mathrm{polylog}\,F$.

**Test results.**
- Sliding cycle and its translates: closed (Proved).
- Kerdock: exactly at the $2^{\sigma/2}$ boundary, and always inside it in the residual regime. Embedded Kerdock clusters are newly closed.
- Nested chain: tame, with the window unchanged. Weighted Schur is lossy there, so singleton treatment is wrong for it.
- 32/31: needs $L$; Cor 3.2 alone fails, as it should.
- 16/15: sharp.
- Kraft-full embedded wild piece: closed; Cor 2.2 is tight there, while Kraft and frame-free bounds are vacuous.
- Thickened drifting clusters (4.9, Sketch): the model of what is left.

**Best exponent.** Unconditionally, nothing new. On the new class of Cor 3.3' / Thm 5.1, $a=1+o(1)$, i.e. $\chi_\delta=\Omega(n^k/T^k)$, superquadratic for $T\le n^{1-2/k-\epsilon}$. The class is strictly larger than 10 Cor 3.4 + 10 Thm 5.3 + 17 Thms 3.2/3.3: it allows $\omega(n)$ embedded, non-glueable, frustrated wild pieces.

**What remains (exact).** For every global frame $Q$, one of:
- **(W)** the radical window: heavy pieces with $Q$-radical in $[r_\ast,r_\ast+O(\log M))$ covering $\Omega(N)$, or nested directions;
- **(K)** crowded $Q$-wild clusters: $Q$-rank $\ge m-O(\log n)$, each with Gauss-weighted compatible Kraft mass $>\tfrac14$ among themselves. Moreover these clusters are either **non-tight** (hull excess $\omega(\log M)$ relative to their own frame's radicals; model 4.9, a long Kraft-full drifting chain whose Hessian drifts by near-full rank), or tight but piled up so that $\gg$ polylog frames meet at a point.

(R2) frustration and (R3) small-overlap disagreement are **no longer separate residuals**. In global frames they matter only through (K).

**Next step.**
1. Prove Conj 5.3: a cross-frame bound localised to pairwise overlaps. This needs a joint space/frequency cut of $v_2$ along the pieces of $C_1$. It is a two-frame CCP between *individually tame* spans, strictly smaller than round 21's CCP. Test it first on 4.9 with adjacent segments.
2. Alternatively, handle 4.9 directly by overlapping segment frames (sliding frames at spacing $m/(4\rho)$), and check $\lVert B\rVert$.
3. (W) needs a shell/ladder argument (04 Cor 5.2 style) in radical rather than dimension.

**Needs from other routes.**
- **Referee:** Lemma 2.1 (coset-intersection count on the Fourier side), Theorem 3.1 (Gram step), Theorem 3.3 (the $U$-mass step with $\theta_b$), Prop 3.4 (use of 10 Prop 5.2 with a covering flat instead of a partition), Lemma 3.5, Theorem 5.1.
- **02 / zoo:** a crowded, non-tight, $Q$-wild-for-every-$Q$ family that covers a constant fraction of $\Lambda_3$ with $M\le n^{2+\epsilon}$, even a non-capturing one, to calibrate Conj 5.3/5.4. Family 4.9 does not cover enough of the layer.

