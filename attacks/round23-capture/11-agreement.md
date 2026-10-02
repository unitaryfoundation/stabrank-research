# Route 11: the multiplicity half of the residual ($\mu$-piece agreement)

**Status (2026-09-27): final; Hand-back at the end.** No exponent gain for all approximants. The multiplicity ("triply covered") half of route 03's residual folds into near-agreement at codimension $O(\log M)$, up to one new core (propagation, Question 7.3).

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**. Notation as in `03-cluster.md` §0: pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{B_j}$, $W_{jl}=B_j\cap B_l$, $u=N^{-1/2}\mathbf 1_{\Lambda}$, $\lvert\langle\tau_j,u\rangle\rvert^2\le F$.

**Local overlap.** For a nonempty $W_{jl}$ put
$$\gamma_{jl}=\lvert W_{jl}\rvert^{-1}\Big\lvert\sum_{x\in W_{jl}}\bar\omega_j(x)\omega_l(x)\Big\rvert\in\{0\}\cup\{2^{-r/2}:r=0,1,2,\dots\}.$$
Here $r=r_{jl}$ is the *relative rank*: the codimension in $W_{jl}$ of the radical of the relative phase. $\gamma_{jl}=1$ iff the pair agrees (Lemma 6.3's condition fails); non-agreeing pairs have $\gamma_{jl}\le2^{-1/2}$.

## 0. Answers in one paragraph

1. **The naive $\mu$-agreement lemma is false** (Refuted, §1.1). Three pairwise non-agreeing complex pieces, or four real ones, can cancel *exactly* on a common flat. For real phases, three is fine (Proved, §1.2).
2. **The correct statement is a dichotomy with no near-degeneracy** (Proved, §1.3). Any linearly independent family of $s$ stabilizer states, in any number of qubits, has $\lambda_{\min}\ge f(s)=2^{-s^{O(s^2)}}$. This removes the pure-$Z$ hypothesis from round 21 route 42 Lemma 25.1. On a common flat: $\mu$ restricted phases have local $\lambda_{\min}$ either $0$ (exact linear relation) or $\ge f(\mu)$.
3. **Exact relations are pairwise agreement at a smaller scale** (Proved, §2). If $\mu$ phases satisfy a linear relation on a $w$-flat, then on every coset of some subspace $H$ with $\dim H\ge(w+1)/\mu-1$, every piece in the relation agrees (constant relative phase) with another piece of the relation.
4. **Multiplicity is the wrong parameter; the right one is a $\gamma$-weighted Kraft sum** (Proved, §3). A Schur test gives $\mathrm{Gram}\succeq\mathrm{diag}(1-\kappa^\phi_j)$ with $\kappa^\phi_j=\sum_{l\ne j}2^{-\operatorname{codim}_{B_j}W_{jl}}\gamma_{jl}$. There is a heavy/light version that contains `03` Thm 2.2, Cor 6.2, Thm 6.4 and Cor 6.5 as special cases, and handles triple points of any multiplicity with no cell-flatness condition.
5. **Capture theorems** (Proved, §4):
   - support multiplicity $\le\mu$ with relative ranks $\ge r$ on all intersections gives $\mathrm{cap}\le MF/(1-(\mu-1)2^{-r/2})$;
   - bounded-size linearly independent blocks with small external $\kappa^\phi$ give $\mathrm{cap}\le2MF/f(s)$.
6. **Anatomy, sharpened** (Proved, §4.3). In a counterexample, every *intrinsically* heavy piece has a partner agreeing with it on flats of codimension $<2\log_2(4M)$ in its support. So the "triply covered" half of `03`'s residual folds into the phase-agreeing half up to logarithmic codimension. What is left is *propagated* heaviness: pieces whose supports lie under the intrinsically heavy ones.
7. **Layer multiplicity is irrelevant** (Proved, §5). Coverage plus rigidity allow multiplicity $\Theta(M)$ on all of $\Lambda_k$ at $M=n^2$, and a layer-multiplicity bound alone gives nothing beyond coverage. The Gram is decided off the layer.

## 1. Local $\mu$-agreement

### 1.1 Pairwise non-agreement does not prevent exact cancellation (Refuted)

**Example 1.1 (three complex pieces). Proved.** On any flat $W\cong\mathbb F_2^w$ ($w\ge1$), take $\phi_1=1$, $\phi_2=(-1)^{x_1}$, $\phi_3=i^{x_1}$. Every relative phase is non-constant: $(-1)^{x_1}$, $i^{x_1}$, and $(-i)^{x_1}$ up to sign. Yet
$$(1+i)\phi_1+(1-i)\phi_2-2\phi_3=0\quad\text{on }W .$$
Check: at $x_1=0$ this is $1+i+1-i-2=0$; at $x_1=1$ it is $1+i-1+i-2i=0$. So "no two pieces agree on the triple region" does **not** give any lower bound on $\sum_{x\in W}\lvert\sum_jc_j\tau_j(x)\rvert^2$. Any pieces whose restrictions to a common flat are these three phases (for example $B_1=B_2=B_3=W$) cancel exactly there.

**Example 1.2 (four real pieces). Proved.** On $\mathbb F_2^2$ (or any $W$, ignoring the other coordinates), take
$$q_1=0,\quad q_2=x_1,\quad q_3=1+x_1+x_1x_2,\quad q_4=x_1x_2 .$$
Then
$$(-1)^{q_1}+(-1)^{q_2}+(-1)^{q_3}-(-1)^{q_4}=0 .$$
Check the four points $(0,0),(1,0),(0,1),(1,1)$: $1+1-1-1$, $1-1+1-1$, $1+1-1-1$, $1-1-1+1$.

The six relative phases are $x_1$, $1+x_1+x_1x_2$, $x_1x_2$, $1+x_1x_2$, $x_1(1+x_2)$ and $1+x_1$. All are non-constant, with $\gamma\in\{0,\tfrac12\}$.

### 1.2 Three real pieces cannot cancel (Proved)

**Proposition 1.3. Proved.** Three real ($\pm1$-valued up to a constant) phases on a flat $W$ that are pairwise non-proportional are linearly independent.

*Proof.* Divide by $\phi_1$, so $\phi_1=1$, $\phi_2=s_2$, $\phi_3=s_3$ with $s_2,s_3$ taking values $\pm1$. Suppose $c_1+c_2s_2(x)+c_3s_3(x)=0$ for all $x$, and let $P=\{(s_2(x),s_3(x))\}\subseteq\{\pm1\}^2$.
- If $\lvert P\rvert\ge3$: any three of the four vectors $(1,\pm1,\pm1)$ are linearly independent. For example $\det\begin{pmatrix}1&1&1\\1&1&-1\\1&-1&1\end{pmatrix}=-4$, and the other triples follow by sign changes. So $c=0$.
- If $\lvert P\rvert\le2$: $s_2$ is non-constant, so $P=\{(+,a),(-,b)\}$. If $a=b$ then $s_3$ is constant, so $\phi_3\propto\phi_1$. If $a=-b$ then $s_3=as_2$, so $\phi_3\propto\phi_2$. Both are excluded. $\square$

So for real phases the first failure is at $\mu=4$ (Example 1.2), and for complex phases at $\mu=3$ (Example 1.1). Hence **Lemma 6.3 extends verbatim to $\mu=3$ exactly for real families**. With Lemma 1.4 below, the constant is dimension-free.

### 1.3 The dichotomy: exact dependence or a dimension-free floor

**Lemma 1.4 (bounded-size SCNC, general). Proved.** Let $\sigma_1,\dots,\sigma_s$ be linearly independent stabilizer states on any number $n$ of qubits. Then
$$\lambda_{\min}(G)\ \ge\ f(s):=\frac1{2e}\,2^{-s(s-1)T_P},\qquad P=\tbinom s2,\quad T_0=0,\quad T_{i+1}=2s(s-1)T_i+2\log_2(2es).$$
So $f(s)\ge2^{-(2s^2)^{s^2/2+O(1)}}$, which is independent of $n$ and of the dimensions. No pure-$Z$ hypothesis is needed. This generalises round 21 route 42 Lemma 25.1.

*Proof.*
- **Overlaps.** Write $S_j\le\mathbb F_2^{2n}$ for the unsigned stabilizer group of $\sigma_j$ (Lagrangian, dimension $n$). Then $\lvert\langle\sigma_j,\sigma_l\rangle\rvert$ is $0$ or $2^{-k_{jl}/2}$, where $k_{jl}=n-\dim(S_j\cap S_l)$ is an integer.
- **Empty window.** The $P+1$ windows $[T_i,T_{i+1})$, $0\le i\le P$, are disjoint, and there are $P$ pairs. So some window $i$ contains no $k_{jl}$ of a non-orthogonal pair. Fix it. Let the *strong graph* have edges $\{j,l\}$ with $\langle\sigma_j,\sigma_l\rangle\ne0$ and $k_{jl}<T_i$. Its components are $C_1,C_2,\dots$.
- **Strong components live on few qubits.** Fix a component $C$ and a spanning tree. Let $I=\bigcap_{j\in C}S_j$. Grow the tree one vertex at a time. If $I_t=\bigcap_{\text{first }t}S_j$ has codimension $\le(t-1)T_i$ in each of its members, then adding a neighbour $b$ of a member $a$ gives $I_{t+1}=I_t\cap(S_a\cap S_b)$. This has codimension $\le tT_i$ in $S_a$, and also in $S_b$, since $\dim S_a=\dim S_b$. So $\dim I\ge n-D$ with $D\le(\lvert C\rvert-1)T_i\le(s-1)T_i$.
  - $I$ is isotropic, so a Clifford $U$ maps it to $\langle Z_1,\dots,Z_{n-D}\rangle$. Each $US_jU^\dagger$ contains these $Z$'s, so $U\sigma_j=\lvert y_j\rangle\otimes\lvert\psi_j\rangle$ with $y_j\in\mathbb F_2^{n-D}$ and $\psi_j$ a stabilizer state on $D$ qubits.
  - Write $\psi_j=\alpha_j2^{-d_j/2}i^{Q_j}\mathbf 1_{A_j}$ with $d_j\le D$ and $\lvert\alpha_j\rvert=1$. Then $G_C=\Delta^\ast\,2^{-\mathbf d/2}K\,2^{-\mathbf d/2}\Delta$ with $\Delta$ diagonal unitary and $K$ Hermitian with entries in $\mathbb Z[i]$.
  - $G_C$ is positive definite by independence. So $\det K$ is a positive integer and $\det G_C\ge2^{-\sum d_j}\ge2^{-\lvert C\rvert D}$.
  - By route 42 Lemma 2.1 ($\lambda_{\min}\ge\det/e$ for unit-diagonal Gram matrices), $\lambda_{\min}(G_C)\ge\lambda_i:=2^{-s(s-1)T_i}/e$.
- **Weak coupling.** Entries between different components are $0$ or have $k\ge T_{i+1}$, so modulus $\le2^{-T_{i+1}/2}$. The off-block part has operator norm $\le s2^{-T_{i+1}/2}\le\lambda_i/2$ by the choice of $T_{i+1}$. Hence $\lambda_{\min}(G)\ge\lambda_i/2\ge f(s)$. $\square$

**Corollary 1.5 (local $\mu$-agreement dichotomy). Proved.** Let $\phi_1,\dots,\phi_\mu$ be stabilizer phases on a flat $W$ (for example the restrictions of $\mu$ pieces to $W\subseteq\bigcap_jB_j$). Let $G_W=[\lvert W\rvert^{-1}\sum_W\bar\phi_j\phi_l]$. Then either the $\phi_j$ are linearly dependent on $W$ ($\lambda_{\min}(G_W)=0$), or $\lambda_{\min}(G_W)\ge f(\mu)$, whatever $\dim W$ is. Equivalently, for all $c$:
$$\sum_{x\in W}\Big\lvert\sum_jc_j\tau_j(x)\Big\rvert^2\ \ge\ f(\mu)\,\lvert W\rvert\sum_j\lvert c_j\rvert^22^{-m_j}\qquad\text{unless the restrictions are dependent.}$$
*Proof.* The normalised restrictions are stabilizer states on $W$. Apply Lemma 1.4. The second form rescales by $2^{-m_j/2}$. $\square$

**So the extension of Lemma 6.3 fails exactly at exact linear relations.** There is no "almost-cancelling" configuration of boundedly many pieces on a common flat. For $\mu=2$, "dependent" means "agreeing", and $f$ can be replaced by $1-2^{-1/2}$.

**Remark (size of $f$).** For $\mu=2$ the sharp value is $1-2^{-1/2}$. Lemma 1.4's $f(s)$ is certainly far from sharp. Chains show that some exponential decay in $s$ is needed for *global* families: the dyadic chain has $\approx2^{-s}$ and the plane chain $O(2^{-0.53s})$. Whether $\min\lambda$ over independent sets of $\mu$ phases on a *common* flat decays exponentially in $\mu$ is not settled here (**Conjecture**: it does, via the Fourier dual of a plane chain with nondegenerate plane phases; see `03` Prop 7.1 for the dictionary).

## 2. Exact $\mu$-fold relations are pairwise agreement on cosets

**Setup.** Take a stabilizer phase $\phi=\alpha i^{\ell(x)}(-1)^{q(x)}$ on $W\cong\mathbb F_2^w$, with $\ell$ a $\mathbb Z_4$-sum of coordinates and $q$ quadratic.
- From $(x\oplus h)_i=x_i+h_i-2x_ih_i$ one gets $\phi(x+h)\bar\phi(x)\bar\phi(h)\phi(0)=(-1)^{\beta_\phi(x,h)}$, with $\beta_\phi(x,h)=\sum_ia_ix_ih_i+b_q(x,h)$. This is a symmetric bilinear form whose diagonal $h\mapsto\beta_\phi(h,h)=\sum_ia_ih_i$ is *linear*.
- If $H\le W$ is totally isotropic for $\beta_\phi$ (diagonal included), then $\chi_0(h)=\phi(h)\bar\phi(0)$ is a $\pm1$ character of $H$. On each coset,
  $$\phi(x+h)=\phi(x)\,\chi_x(h),\qquad\chi_x=\chi_0\cdot(-1)^{\beta_\phi(x,\cdot)}\big\vert_H,$$
  a character of $H$. In words, $\phi$ is a constant times a character on every coset of $H$.

**Lemma 2.1 (common isotropic subspace). Proved.** Any $\mu-1$ symmetric bilinear forms on $\mathbb F_2^w$ have a common totally isotropic subspace (diagonal included) of dimension $\ge(w-\mu+1)/\mu$.

*Proof.* Greedy. Let $H$ be common-isotropic of dimension $h$. A vector $v$ extends $H$ if $\beta_j(v,H)=0$ and $\beta_j(v,v)=0$ for every $j$. That is $(\mu-1)(h+1)$ linear conditions, since the diagonal is linear. The solution space contains $H$ and has dimension $\ge w-(\mu-1)(h+1)$, which exceeds $h$ while $h<(w-\mu+1)/\mu$. $\square$

**Theorem 2.2 (relations localise to pairwise agreement). Proved.** Let $\phi_1,\dots,\phi_\mu$ be stabilizer phases on $W$ with $\sum_jc_j\phi_j=0$ and all $c_j\ne0$. Then there is a subspace $H$ with $\dim H\ge(w-\mu+1)/\mu$ such that:
1. on every coset $x+H$, every $j$ has a partner $l\ne j$ with $\bar\phi_j\phi_l$ constant on $x+H$;
2. for each pair, the set $A_{jl}$ of $x$ at which $\bar\phi_j\phi_l$ is constant on $x+H$ is empty or an affine subspace of $W$ that is a union of $H$-cosets;
3. for each $j$, the sets $A_{jl}$ ($l\ne j$) cover $W$. So some partner has $\operatorname{codim}_WA_{jl}\le\lfloor\log_2(\mu-1)\rfloor$.

*Proof.* Multiply by $\bar\phi_1$, so $\psi_j=\bar\phi_1\phi_j$ and $\psi_1=1$. This preserves relations and pairwise ratios. Take $H$ common-isotropic for $\beta_{\psi_2},\dots,\beta_{\psi_\mu}$ (Lemma 2.1).
- (1) On $x+H$ the relation reads $\sum_jc_j\psi_j(x)\chi_{j,x}(h)=0$ for all $h\in H$. Distinct characters of $H$ are linearly independent, so the coefficients sum to zero within each character class. A class with a single member $j$ would force $c_j\psi_j(x)=0$, which is impossible. So $j$ shares its character with some $l$, i.e. $\psi_j\bar\psi_l=\phi_j\bar\phi_l\cdot(\text{const})$ is constant on $x+H$.
- (2) $\chi_{j,x}=\chi_{l,x}$ iff $(\beta_{\psi_j}+\beta_{\psi_l})(x,\cdot)\vert_H=\chi_{j,0}\chi_{l,0}$ as elements of $H^\ast$. This is an affine-linear condition on $x$. It is $H$-invariant because $\beta(h,\cdot)\vert_H=0$ for $h\in H$.
- (3) By (1) the $A_{jl}$ cover $W$, so $\sum_l\lvert A_{jl}\rvert\ge\lvert W\rvert$. $\square$

**Reading.**
- An exact $\mu$-fold cancellation on a $w$-flat is, at scale $\dim H\approx w/\mu$, a union of **pairwise agreement cancellations**. On each $H$-coset the pieces group into agreement classes, and each class cancels by itself.
- So a triple (or $\mu$-fold) region with an exact relation is locally an instance of the phase-consistent-web problem (route 10), just on smaller flats.
- Example 1.1 fits: $H=\{h_1=0\}$, and on both cosets all three phases are constant, so all three agree.
- Consequence for the residual: "triply covered and cancelling" implies "phase-agreeing on flats of dimension $\ge(w-\mu+1)/\mu$". The dimension loss is a factor $\mu$, not an additive $\log$. For bounded $\mu$ this preserves "polynomially high-dimensional" (`03` Thm 6.1(2)).

## 3. The Schur private-mass theorem: multiplicity enters only through $\gamma$

Cell-based extensions of Theorem 6.4 need each cell $\{x:\{j:x\in B_j\}=J\}$ to be a whole flat. `03`'s $Q$ throws away every pair-flat $W_{jl}$ that touches a third support, *including its double points*. A Schur test avoids cells altogether, because it uses only the pairwise quantities $\gamma_{jl}\lvert W_{jl}\rvert$, and those are computed on genuine flats.

**Lemma 3.0 (Schur test, diagonal form). Proved.** Let $A$ be Hermitian with $\lvert A_{jl}\rvert\le S_{jl}$ ($j\ne l$), $S$ symmetric and nonnegative, and let $w>0$. Then $A\succeq\mathrm{diag}\big(A_{jj}-\sum_{l\ne j}S_{jl}w_l/w_j\big)$.
*Proof.* $\big\lvert\sum_{j\ne l}\bar c_jA_{jl}c_l\big\rvert\le\sum_{j\ne l}S_{jl}\tfrac12\big(\tfrac{w_l}{w_j}\lvert c_j\rvert^2+\tfrac{w_j}{w_l}\lvert c_l\rvert^2\big)=\sum_j\lvert c_j\rvert^2\sum_{l\ne j}S_{jl}w_l/w_j$. $\square$

**Theorem 3.1 (phase-Kraft Gram bound). Proved.** For every family,
$$G\ \succeq\ \mathrm{diag}\big(1-\kappa^\phi_j\big),\qquad\kappa^\phi_j=\sum_{l\ne j}2^{-\operatorname{codim}_{B_j}W_{jl}}\,\gamma_{jl}=\sum_{l\ne j}2^{-m_j}\gamma_{jl}\lvert W_{jl}\rvert .$$
In particular $\kappa^\phi_j\le1-\eta$ for all $j$ gives $G\succeq\eta I$ and $\mathrm{cap}\le MF/\eta$.
*Proof.* $\lvert G_{jl}\rvert=2^{-(m_j+m_l)/2}\gamma_{jl}\lvert W_{jl}\rvert$ exactly. Apply Lemma 3.0 with $w_j=2^{m_j/2}$. $\square$

This strictly improves `03` Cor 6.2, whose Kraft sum $\kappa_j$ is $\kappa^\phi_j$ with every $\gamma$ replaced by $1$. It also recovers Cor 6.5 exactly: with no triple points the $W_{jl}\subseteq B_j$ are disjoint, so $\sum_l2^{-m_j}\lvert W_{jl}\rvert\le1$. With no agreeing pairs $\gamma\le2^{-1/2}$, so $\kappa^\phi_j\le2^{-1/2}$ and $G\succeq(1-2^{-1/2})I$.

**Theorem 3.2 (Schur private-mass theorem). Proved.** Let $\mathcal S=L\sqcup H$ be *any* partition, $R=\bigcup_{h\in H}B_h$, and $Y\supseteq R$ any point set. For $j\in L$ put
$$\theta_j=2^{-m_j}\lvert B_j\cap Y\rvert+\sum_{l\in L\setminus\{j\}}2^{-m_j}\beta_{jl},\qquad\beta_{jl}=\min\big(\lvert W_{jl}\setminus Y\rvert,\ \gamma_{jl}\lvert W_{jl}\rvert+\lvert W_{jl}\cap Y\rvert\big).$$
If $\theta_j\le1-\eta$ for all $j\in L$, then
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda\cap R\rvert/N}+\sqrt{\lvert L\rvert F/\eta}\Big)^2 .$$
*Proof.*
- Let $v=\sum c_j\tau_j$. Since $Y\supseteq R$, $\Pi_{Y^c}v=\sum_{j\in L}c_j\Pi_{Y^c}\tau_j$.
- The Gram matrix $G^{Y^c}$ of the $\Pi_{Y^c}\tau_j$ ($j\in L$) has diagonal $1-2^{-m_j}\lvert B_j\cap Y\rvert$. Its off-diagonal entries are $2^{-(m_j+m_l)/2}\sum_{W_{jl}\setminus Y}\bar\omega_j\omega_l$, of modulus $\le2^{-(m_j+m_l)/2}\beta_{jl}$: use the trivial bound, or write the sum as $\sum_{W_{jl}}-\sum_{W_{jl}\cap Y}$.
- Lemma 3.0 with $w_j=2^{m_j/2}$ gives $G^{Y^c}\succeq\mathrm{diag}(1-\theta_j)\succeq\eta I$, so $\lVert v\rVert^2\ge\lVert\Pi_{Y^c}v\rVert^2\ge\eta\sum_{L}\lvert c_j\rvert^2$.
- The rest is `03` Thm 2.2 verbatim: $\langle v,u\rangle=\langle\Pi_Rv,u\rangle+\sum_{L}c_j\langle\Pi_{R^c}\tau_j,u\rangle$, with each $\lvert\langle\Pi_{R^c}\tau_j,u\rangle\rvert\le\sqrt F$. $\square$

**Special cases (all Proved, by choosing $Y$).**

| choice | $\beta_{jl}$ | result |
|---|---|---|
| $Y=R\cup I$ ($I$ = all pairwise intersections) | $0$ | $\theta_j=1-\pi_j$: `03` Thm 2.2 |
| $Y=R\cup Q$ (`03` §6.3) | $\gamma\lvert W\rvert\le2^{-1/2}\lvert W\rvert$ on clean pairs, $0$ otherwise | $1-\theta_j\ge(1-2^{-1/2})\pi'_j$: `03` Thm 6.4 |
| $Y=R$, $\gamma\le1$ | $\le\lvert W_{jl}\rvert$ | `03` Cor 6.2 in heavy/light form |
| $Y=R$ | $\gamma_{jl}\lvert W_{jl}\rvert+\lvert W_{jl}\cap R\rvert$ | **new**: triple and higher points cost only $\gamma$ |

- For the second row: for a clean pair of light pieces, $W_{jl}$ misses $Q$ and $R$, and $B_j\setminus Y$ is the disjoint union of $P'_j$ and the clean $W_{jl}$.
- One can also mix: put into $Y$ the pairwise intersections where the trivial bound is better (hubs, point intersections), and keep the $\gamma$ bound elsewhere. The $\min$ in $\beta_{jl}$ does this pair by pair.

**Theorem 3.3 (block form). Proved.** Partition $L$ into blocks $C$, and let $\lambda_C=\lambda_{\min}$ of the Gram matrix of the (unrestricted) pieces in $C$. Put $\kappa^{\rm ext}_j=\sum_{l\in L\setminus C(j)}2^{-m_j}\gamma_{jl}\lvert W_{jl}\rvert$ and $q_L(x)=\#\{l\in L:x\in B_l\}$. If for all $j\in L$
$$\lambda_{C(j)}-\kappa^{\rm ext}_j-2^{-m_j}\sum_{x\in B_j\cap R}q_L(x)\ \ge\ \eta,$$
then the capture bound of Theorem 3.2 holds.
*Proof.*
- $\lVert\Pi_{R^c}v\rVert^2=c^\ast G_Lc-c^\ast G^R_Lc$, where $G^R$ is the Gram matrix of the $\Pi_R\tau_j$.
- First term: block-diagonal part $\ge\sum_C\lambda_C\lVert c_C\rVert^2$. The off-block part is bounded by Lemma 3.0 with weights $2^{m_j/2}$, giving $\ge-\sum_j\lvert c_j\rvert^2\kappa^{\rm ext}_j$.
- Second term: $\lvert G^R_{jl}\rvert\le2^{-(m_j+m_l)/2}\lvert W_{jl}\cap R\rvert$ (diagonal included). The same Schur weights give $c^\ast G^R_Lc\le\sum_j\lvert c_j\rvert^22^{-m_j}\sum_{l\in L}\lvert W_{jl}\cap R\rvert=\sum_j\lvert c_j\rvert^22^{-m_j}\sum_{x\in B_j\cap R}q_L(x)$.
- Finish as in Theorem 3.2. $\square$

By Lemma 1.4, any linearly independent block of size $s$ has $\lambda_C\ge f(s)$, **whatever its dimensions and phases**: chains, Kerdock fragments and rigid triples included. So Theorem 3.3 turns every "bounded-size, independent, weakly coupled" configuration into linear capture.

## 4. Capture theorems for multiplicity, and the sharpened anatomy

### 4.1 Bounded multiplicity: how $C(\mu)$ grows

**Lemma 4.0 (overlap and agreement cosets). Proved.** Let $\psi$ be a stabilizer phase on a flat $W$ with $\lvert\mathbb E_W\psi\rvert=2^{-r/2}\ne0$. Then $\psi$ is constant on every coset of a subspace $K$ of codimension $r$ in $W$. So two pieces with $\gamma_{jl}=2^{-r/2}>0$ agree on each of the $2^r$ cosets of $K$ that partition $W_{jl}$.
*Proof.* $\lvert\mathbb E\psi\rvert^2=\mathbb E_h\mathbb E_x\psi(x+h)\bar\psi(x)$, and $x\mapsto\psi(x+h)\bar\psi(x)=\psi(h)\bar\psi(0)(-1)^{\beta(x,h)}$ is a constant times a character. So the inner average vanishes unless $h\in K=\mathrm{rad}\,\beta$ (diagonal included), where it equals $c(h)=\psi(h)\bar\psi(0)$, a character of $K$. Then $\lvert\mathbb E\psi\rvert^2=2^{-w}\sum_{h\in K}c(h)$, which is nonzero iff $c\equiv1$ on $K$. In that case $\psi(x+h)=\psi(x)$ for $h\in K$, and the value is $\lvert K\rvert2^{-w}$, so $\operatorname{codim}K=r$. $\square$

**Corollary 4.1 (multiplicity with a rank floor). Proved.** Suppose every piece has average support multiplicity $\le\mu$ on its own support (in particular, if every point of $\mathbb F_2^n$ lies in $\le\mu$ supports). Suppose also that every nonempty $W_{jl}$ has $\gamma_{jl}\le2^{-r/2}$, i.e. relative rank $\ge r$ or $\gamma=0$. Then $\kappa^\phi_j\le(\mu-1)2^{-r/2}$, so
$$G\succeq\big(1-(\mu-1)2^{-r/2}\big)I,\qquad\mathrm{cap}\le C(\mu,r)\,MF,\qquad C(\mu,r)=\frac1{1-(\mu-1)2^{-r/2}}.$$
*Proof.* $\sum_{l\ne j}\lvert W_{jl}\rvert=\sum_{x\in B_j}(\text{mult}(x)-1)\le(\mu-1)2^{m_j}$. Then Theorem 3.1. $\square$

How $C$ grows:
- **Rank floor $r\ge2\log_2(2(\mu-1))$:** $C\le2$ for *every* $\mu$. The admissible multiplicity grows exponentially in the rank floor, $\mu<1+2^{r/2}$.
- **Mere non-agreement, complex ($r\ge1$):** $C(2,1)=1/(1-2^{-1/2})\approx3.41$, which is `03` Cor 6.5. There is **no** local constant at $\mu=3$ (Example 1.1). A global counterexample to "multiplicity $3$ plus non-agreement implies linear capture" is **not** known (§7).
- **Mere non-agreement, real.** A non-constant real relative phase $(-1)^q$ with $\gamma\ne0$ has $r=\mathrm{rank}\,b_q$, which is even and $\ge2$. So real non-agreeing pairs have $\gamma\le\tfrac12$.
  - $\mu=2$: $G\succeq\tfrac12I$, improving $3.41$ to $2$.
  - $\mu=3$: the bound is $\kappa^\phi\le1$, borderline and useless. Prop 1.3 says the local obstruction is absent, but Theorem 3.1 cannot see it. A cell version would need whole-flat cells (§3 opening).
- **Bounded independent blocks** (Theorem 3.3 with $R=\emptyset$): blocks of size $\le s$ with $\kappa^{\rm ext}_j\le f(s)/2$ give $\mathrm{cap}\le2MF/f(s)$, with $f(s)=2^{-s^{O(s^2)}}$ from Lemma 1.4.

### 4.2 Unbounded multiplicity must be low-rank

**Corollary 4.2. Proved.** If a piece $j$ has $\kappa^\phi_j>\tfrac14$, then some partner $l$ satisfies
$$\operatorname{codim}_{B_j}W_{jl}+\tfrac12r_{jl}<\log_2(4M),$$
and $j,l$ agree (constant relative phase) on each of $2^{r_{jl}}$ disjoint flats partitioning $W_{jl}$, each of codimension $<2\log_2(4M)$ in $B_j$.
*Proof.* There are $\le M-1$ terms $2^{-c_{jl}-r_{jl}/2}$ summing to more than $\tfrac14$, so one exceeds $1/(4M)$. Then Lemma 4.0. $\square$

So multiplicity $q$ around $j$ makes $j$ heavy only if the pieces through its support have relative ranks $\lesssim2\log_2q$. High multiplicity with high rank ($>2\log_2(8q)$) is harmless *whatever its size*. The Kerdock cluster sits exactly at the boundary: $p\approx2^{\sigma/2}$ pieces with ranks $\sigma$, so $\kappa^\phi\approx p2^{-\sigma/2}\approx1$. On the layer it is paid by mass (`03` Lemma 4.3).

### 4.3 Anatomy of a counterexample, sharpened

**Theorem 4.3 (anatomy). Proved.** Let $\mathrm{cap}(\mathcal S)\ge1-\delta^2$ with $M\le(1-\delta^2)/(16F)$. Define:
- the **intrinsic heavy set** $H_0=\{j:\kappa^\phi_j>\tfrac14\}$;
- the **closure** $H_{t+1}=H_t\cup\{j:2^{-m_j}\sum_{x\in B_j\cap R_t}\mathrm{mult}(x)>\tfrac14\}$, where $R_t=\bigcup_{H_t}B_h$ and $\mathrm{mult}(x)$ is the number of supports containing $x$. The limit is $H^\ast$, with $R^\ast=\bigcup_{H^\ast}B_h$.

Then:
1. $\lvert\Lambda\cap R^\ast\rvert\ge\tfrac38(1-\delta^2)N$;
2. every $j\in H_0$ has a partner that agrees with it on flats of codimension $<2\log_2(4M)$ in $B_j$, and these flats fill a flat $W_{jl}$ of codimension $<\log_2(4M)$ (Cor 4.2);
3. every $j\in H^\ast\setminus H_0$ has more than a quarter of its support, counted with multiplicity, inside supports of earlier heavy pieces;
4. heavy pieces of dimension $\ge D_\ast$ cover $\ge\tfrac18(1-\delta^2)N$ layer points, where $D_\ast$ is the least $D$ with $M\binom D{\le k}\ge\tfrac14(1-\delta^2)N$. At $M=n^{2+\epsilon}$ this gives $D_\ast\ge cn^{1/3-\epsilon/3}$ ($k=3$) or $cn^{3/5-\epsilon/5}$ ($k=5$).

*Proof.*
- For $j\notin H^\ast$, take $Y=R^\ast$ and use the second option in $\beta_{jl}$. Then $\theta_j\le\kappa^\phi_j+2^{-m_j}\sum_{x\in B_j\cap R^\ast}q_L(x)\le\tfrac14+\tfrac14$, using $q_L\le\mathrm{mult}$ and that $j$ was never added.
- Theorem 3.2 with $\eta=\tfrac12$ gives $1-\delta^2\le2\lvert\Lambda\cap R^\ast\rvert/N+4MF\le2\lvert\Lambda\cap R^\ast\rvert/N+\tfrac14(1-\delta^2)$. This is (1).
- (2) is Cor 4.2 and (3) is the definition.
- (4): heavy pieces of dimension $<D_\ast$ cover $<\tfrac14(1-\delta^2)N$ layer points by route 04's rigidity $\lvert A\cap\Lambda_k\rvert\le\binom{\dim A}{\le k}$. Subtract from (1). $\square$

**What changed relative to `03` Thm 6.1 / §6.3.**
- `03`'s residual has two kinds of heavy pieces: those covered by triple regions and those covered by agreeing partners. Theorem 4.3 has **no separate triple-cover category**.
- Intrinsic heaviness is always *near-agreement*: agreement on flats of codimension $O(\log M)$, which is tiny next to the dimensions $n^{\Omega(1)}$ forced by (4).
- The only other mechanism is **propagation** (3). A piece may have high-rank, non-agreeing overlaps with everybody and still be heavy, because it lies under the supports of an intrinsically heavy web whose *span* can cancel it on $R$.
- So the multiplicity half of the residual becomes: **(a)** near-agreeing webs, which are route 10's object at codimension $O(\log M)$; and **(b)** how rich the span of such a web is on its union of supports (can it approximate a non-agreeing stabilizer piece on a constant fraction of that piece's support?).
- Example 1.1 is not a problem for Theorem 4.3: its three pieces have $\gamma=2^{-1/2}$ and a common support, so $\kappa^\phi=2\cdot2^{-1/2}>\tfrac14$. They are intrinsically heavy, and by Lemma 4.0 they agree on half-flats, as (2) says.

## 5. Layer multiplicity versus support multiplicity

The brief suggests using layer coverage: high multiplicity on $\Lambda_k$ multiplies the total coverage $\sum_l\lvert B_l\cap\Lambda\rvert$ that is needed. This lever is weak, for two reasons.

**Proposition 5.1 (coverage permits multiplicity $\Theta(M)$). Proved.**
- Take $M$ coordinate subcubes $B_S=\{x:x_S=0\}$ with $\lvert S\rvert=s\le n/(4k)$. Every $x\in\Lambda_k$ lies in the $B_S$ with $S\cap\mathrm{supp}\,x=\emptyset$. For $S$ uniform among $s$-sets this happens with probability $\binom{n-k}s/\binom ns\ge1-sk/(n-s)\ge\tfrac12$. So some choice of $M$ sets gives average layer multiplicity $\ge M/2$.
- In general, layer multiplicity $\ge q$ on a fraction $c$ of $\Lambda_k$ requires $\sum_l\binom{m_l}{\le k}\ge cqN$. That forces only $\max m_l\gtrsim n(cq/M)^{1/k}$, which is $\le n$ for all $q\le M$.

So coverage plus rigidity cannot exclude unbounded (even $\Theta(M)$) layer multiplicity. It only pushes dimensions up. At $q=M=n^2$ the forced dimension is $\Theta(n)$, which is allowed.

**Proposition 5.2 (layer multiplicity is invisible to the Gram). Proved.**
- For a piece of dimension $m$, the fraction of its support on the layer is $\le\binom m{\le k}2^{-m}$. That is $o(1)$ once $m\ge(k+1)\log_2m$, and $\le2^{-m/2}$ for $m\ge m_0(k)$.
- Every quantity that controls the Gram in §§1–4 ($\pi_j$, $\kappa_j$, $\kappa^\phi_j$, $\theta_j$, $\lambda_C$) is a mass on the supports. Deleting all layer points from all supports changes each normalised mass by $\le2^{-m/2}$ for pieces of dimension $\ge m_0(k)$.
- Hence, for the pieces that matter (dimension $\ge n^{\Omega(1)}$ by Thm 4.3(4)), a hypothesis on layer multiplicity says nothing about conditioning or cancellation.
- On the other side, the one bound that uses the layer alone, $\mathrm{cap}\le\lvert\Lambda\cap\bigcup_lB_l\rvert/N$, is pure coverage. It does not improve under a layer-multiplicity bound: its proof, $\lvert\langle v,u\rangle\rvert^2\le N^{-1}\lvert\mathrm{supp}\rvert\sum_\Lambda\lvert v\rvert^2$, never sees multiplicity.

**Conclusion.** The right multiplicity is support multiplicity weighted by $\gamma$, which is what $\kappa^\phi$ measures, and it lives off the layer, in the junk. A counterexample *can* have unbounded layer multiplicity. What it cannot have is high support multiplicity at high relative rank (Cor 4.1, 4.2).

## 6. Adversary checks

| adversary | what §§1–4 say | consistent? |
|---|---|---|
| Example 1.1 / 1.2 (exact local relations) | intrinsically heavy; agree on cosets (Thm 2.2, Lemma 4.0) | yes (they motivated the dichotomy) |
| nested chain $A_1\subset\dots\subset A_t$, linear phases, $\lambda\approx2^{-t}$ | $\gamma=1$ on intersections, so heavy; `03` Cor 2.4 pays them by coverage | yes; Lemma 1.4 gives $f(t)\le2^{-t}$, no conflict |
| Fibonacci plane chain, $\lambda=O(2^{-0.53m})$ | dimensions $\le2$, paid by coverage; $f(m)$ is below $2^{-0.53m}$ | yes |
| Kerdock cluster, $p$ pieces on a $\sigma$-flat | $\kappa^\phi=(p-1)2^{-\sigma/2}$: light iff $p\lesssim2^{\sigma/2}/2$ (= `03` Lemma 4.3 Gershgorin branch); else heavy and paid by mass | yes |
| Kerdock–Fourier dual ($\mathbf 1_H=2^k\delta_0-\sum(-1)^{q^\ast_a}$) | an exact relation among unboundedly many pieces; Lemma 1.4 does not apply (unbounded $s$) | yes |
| rigid 3-dim subspace ($\Lambda^+(3)=(3-\sqrt3)/4$) | any independent triple has $\lambda\ge f(3)$; says nothing about $\mu^+$ | no conflict |
| 32/31 family (disjoint 6-sets through $0$) | row $Y=R\cup I$ of Thm 3.2 = `03` Cor 2.3, sharp | yes |
| path basis (multiplicity 2, agreeing) | $\gamma=1$: heavy by Cor 4.2 | yes |
| drifting chain of dense clusters (route 42 Prop 20.1) | each cluster big: $\kappa^\phi\approx1$, so heavy, paid by mass as in `03` Thm 4.4 | yes |

## 7. Open points and conjectures

- **Conjecture 7.1 (bounded multiplicity does not bound conditioning).** There are complex families with support multiplicity $\le4$, no agreeing pair, and $\lambda_{\min}$ exponentially small in their size. The candidate is a chain $\tau_i,\sigma_i$ on $E_i\cup E_{i+1}$ with a $2\times2$ transfer matrix per cell.
  - I tried one assignment: restrictions $(1,\pm1)$ and $(1,\pm i)$ on $w=1$ cells. It gives the transfer matrix $\begin{pmatrix}i&i-1\\-(1+i)&-i\end{pmatrix}$, with eigenvalues $\pm1$, so no growth.
  - Other assignments are untested (it is a small search).
  - Even if true, this would not by itself be a capture counterexample on the layer, since ill-conditioning is not capture (`03` §5).
- **Question 7.2 (global $C(3)$).** Does "support multiplicity $\le3$, no agreeing pair" imply $\mathrm{cap}\le C\,MF$? Theorem 3.1 gives nothing ($\kappa^\phi\le2\cdot2^{-1/2}$). For real phases it gives the borderline $\kappa^\phi\le1$, and Prop 1.3 suggests the answer is yes there.
  - The missing tool is a cell lemma for *fragmented* flats: a lower bound for $\sum_{x\in W\setminus Z}\lvert\sum_jc_j\tau_j\rvert^2$ where $Z$ is a union of subflats.
  - The perturbation bound $\ge(f(\mu)\lvert W\rvert-\mu\lvert Z\rvert)\sum_j\lvert c_j\rvert^22^{-m_j}$ (Proved by Cauchy–Schwarz on $Z$) handles only $\lvert Z\rvert\le f(\mu)\lvert W\rvert/(2\mu)$.
- **Question 7.3 (propagation, the new core).** Let $\mathcal W$ be a near-agreeing web: every piece has a partner agreeing on flats of codimension $O(\log M)$. Can $\mathrm{span}\,\mathcal W$, restricted to $\bigcup\mathcal W$, approximate a non-agreeing stabilizer piece on a constant fraction of that piece's support?
  - If not, propagation is harmless and Theorem 4.3 reduces the *whole* residual to near-agreeing webs.
  - For phase-consistent webs, the span restricted to the union lies in $\Phi\cdot\mathrm{span}\{\mathbf 1_{B}\}$. Approximating a piece with non-constant relative phase $\omega\bar\Phi$ by indicator combinations is then an inclusion–exclusion question with a phase: route 10's object with one extra "test phase".

## Hand-back

**Main results.**
1. **Refuted:** the naive $\mu$-piece agreement lemma. Pairwise non-agreement allows exact cancellation on a common flat with 3 complex pieces (Example 1.1) or 4 real pieces (Example 1.2). **Proved:** 3 real pieces cannot cancel (Prop 1.3).
2. **Proved, Lemma 1.4 (bounded-size SCNC without pure-$Z$).** Every linearly independent family of $s$ stabilizer states on any number of qubits has $\lambda_{\min}\ge f(s)=2^{-s^{O(s^2)}}$. The proof is route 42's window argument, with strong components reduced by a Clifford to $\le(s-1)T$ qubits, where the integrality of $\det$ applies. **Corollary 1.5:** on a common flat, $\mu$ restricted phases are either exactly dependent or have $\lambda_{\min}\ge f(\mu)$, whatever the dimension. That is the exact answer to "when does the $\mu$-agreement lemma fail".
3. **Proved, Thm 2.2.** An exact $\mu$-fold relation on a $w$-flat is, on every coset of some $H$ with $\dim H\ge(w-\mu+1)/\mu$, a union of pairwise-agreement cancellations.
4. **Proved, Thms 3.1–3.3 (Schur private-mass theorem).**
   - $G\succeq\mathrm{diag}(1-\kappa^\phi_j)$ with $\kappa^\phi_j=\sum_l2^{-\operatorname{codim}W_{jl}}\gamma_{jl}$.
   - A heavy/light version with a free set $Y$ contains `03` Thm 2.2, Cor 6.2, Thm 6.4 and Cor 6.5 as special choices of $Y$.
   - A block version turns bounded independent blocks (any phases, any dimensions) into linear capture via Lemma 1.4.
5. **Proved, Cor 4.1 ($C(\mu)$).** Support multiplicity $\le\mu$ with relative ranks $\ge r$ gives $\mathrm{cap}\le MF/(1-(\mu-1)2^{-r/2})$. So $C\le2$ whenever $r\ge2\log_2(2(\mu-1))$: multiplicity is harmless if it grows at most like $2^{r/2}$.
   - Real non-agreeing multiplicity-2 families improve from $3.41$ to $2$.
   - With bare non-agreement at $\mu\ge3$ there is no local constant, and the global question is open (Q 7.2).
6. **Proved, Thm 4.3 (anatomy, sharpened).** A counterexample at $M\le c(1-\delta^2)/F$ has a heavy set covering $\ge\tfrac38$ of the layer, with pieces of dimension $\ge cnM^{-1/k}$. It is generated by:
   - (a) *intrinsically heavy* pieces, each with a partner agreeing on flats of codimension $<2\log_2(4M)$ that fill a common flat of codimension $<\log_2(4M)$;
   - (b) *propagated* pieces lying (with multiplicity) at least a quarter under earlier heavy supports.
   
   **There is no separate "triply covered" case any more.**
7. **Proved, Props 5.1–5.2.** Layer multiplicity is not a usable parameter:
   - coverage plus rigidity allow layer multiplicity $\Theta(M)$ on the whole layer;
   - the Gram is decided off the layer, where high-dimensional pieces keep all but $2^{-m/2}$ of their mass.

**Best exponent.** Unconditional: nothing new ($a$ unchanged). On classes: $a=1$ for families that are Kraft-light in the $\gamma$-weighted sense (Thm 3.1/3.2), which now include unbounded-multiplicity, high-rank webs and bounded independent blocks. The polylog class results of `03` and `04` are unchanged.

**Next step.**
- Question 7.3 (propagation): can the span of a near-agreeing web approximate a non-agreeing stabilizer piece on a constant fraction of its support? A "no" reduces the entire round-23 residual to near-agreeing webs at codimension $O(\log M)$.
- Then route 10's phase-consistent-web problem, with the extension from exact agreement to agreement on $O(\log M)$-codimensional sub-flats (Lemma 4.0 gives the coset structure).

**Needs from other routes.**
- **10:** does the phase-consistent-web bound tolerate agreement only on each coset of a subspace $K$ of codimension $r=O(\log M)$ inside each pairwise intersection (a "twisted by $2^r$ cosets" web)? And a version with one extra test piece (Q 7.3).
- **01 / 02:** per-piece $\kappa^\phi_j$ (the $\gamma$-weighted Kraft sum) for the best capturing sets. Any measured $\mathrm{cap}/(MF)$ above about $4$ must come with $\kappa^\phi_j>\tfrac14$ on pieces covering the layer. A cheap search for Conjecture 7.1 (bounded-multiplicity non-agreeing chains with growing transfer matrices) would settle whether bounded multiplicity can be ill-conditioned.
- **Referee:** Lemma 1.4 (the Clifford reduction of a strong component and the window recursion) and Theorem 3.2 (the $\beta_{jl}$ bound and the special-case table).
