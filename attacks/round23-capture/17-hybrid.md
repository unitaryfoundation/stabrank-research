# Route 17: hybrid of the isotropic kill engine (08) with the twisted Fourier frame (10) and private mass (03)

**Status (2026-09-27): DONE; see Hand-back.** The hybrid does **not** close the reduced problem for any $k$. What it gives:
- two new class theorems at constant $\delta$ (Thm 3.2 and Thm 3.3), each strictly larger than 08 Thm 4.3 and 10 Cor 3.4;
- a complete account of which structures survive a kill step: dimension, coverage and global-stabilizer gluing survive (the last up to rank $+2$); arbitrary-$\Phi$ gluing, private mass and Kraft do not;
- two structural negatives. Frame-compatible kills exist only for pieces that are already tame (Prop 1.3). Kills *transport* phase holonomy instead of cutting it (Prop 2.5).
- a precise statement of the configuration that remains (§5).

Labels: **Proved** (full proof here, or a one-line reduction to a coordinator-verified lemma), **Sketch**, **Conjecture**, **Refuted**. Math in `$...$` only.

**Notation.** As in 08 §4 and 10 §0:
- $\Lambda=\Lambda_k$, $N=\binom nk$, $D(d)=\binom d{\le k}$, $\beta_k(d)=\binom d{\le2k}2^{-d}$.
- A term is $s=2^{-d/2}\omega\mathbf 1_A$ with $\dim A=d$.
- One engine step (08 Lemma 4.1) is the composite $\mathcal E=R_{p_{k+1}}\cdots R_{p_1}\Pi_g$. Here $g=cX^aZ^b\in G_{s_j}$, $\lvert a\rvert\ge2k+1$, $p_i\in\mathrm{supp}\,a$, and $R_p$ restricts to $x_p=0$ and deletes coordinate $p$. The approximant is rescaled by $2$ after each step.
- For a stabilizer-type phase $\psi$ on a flat $A$, $R(\psi)$ is its radical (10 Def 1.1 with $\Phi=1$) and $\mathrm{rk}(\psi)=\dim A-\dim R(\psi)$.
- For a unimodular $\Phi$, the **$\Phi$-rank** of a term is $\rho_\Phi(s)=\mathrm{rk}(\bar\Phi\omega\vert_A)$ whenever $\bar\Phi\omega$ is stabilizer-type on $A$. A term is **affinely $\Phi$-glued** if $\rho_\Phi(s)=0$, i.e. $\bar\Phi\omega=\lambda\chi$ on $A$ with $\chi$ a $\pm1$ character.
- A **global stabilizer phase** is $Q=i^{\ell(x)}(-1)^{q(x)}$ defined on all of $\F_2^n$. Its derivative $Q(x+a)\bar Q(x)$ is a constant times a character, for every $a$.

## 0. Verdict

1. **Question (1): which structure survives a kill step?** (§1–§2)
   - Dimension and coverage survive (08).
   - **Gluing to a global stabilizer phase $Q$ survives up to rank $+2$ per step** (Lemma 2.1, Proved).
   - **Gluing to an arbitrary $\Phi$, private mass and Kraft sums do not survive** (Example 2.3, Proved).
   - The damage sits exactly on *translation collisions* $A_l\cap(A_{l'}+a)$. If $a$ avoids them, which is possible when the killed piece is much higher-dimensional than the glued web, then $\Phi$-gluing survives exactly (Lemma 2.4, Proved).
2. **Question (2): how many kills are needed?** (§4)
   - Any counterexample has at least $cN/D(d_w)$ wild pieces, where $d_w$ is their largest dimension (Prop 4.1, from 10 Thm 5.1).
   - The engine's budget is $\eta n/(k+1)$. So it helps only against wild pieces of dimension $\gtrsim n^{1-1/k}$.
   - Against the anatomy of 10 it cannot help:
     - (R2) frustration is *transported* by a kill, not cut (Prop 2.5);
     - (R3) can involve all $M$ pieces;
     - wild pieces comparable in dimension to the web force collisions.
3. **Question (3): class theorems.** Both are Proved, at every constant $\delta$ with $\delta^2(1-\eta)^{-k}<1$, and both give $M=\Omega(n^{2+k\epsilon})$ with $T=n^{1-2/k-\epsilon}$.
   - **Thm 3.2 (global-$Q$ hybrid):** low pieces, plus at most $W\le\eta n/(k+1)$ arbitrary pieces, plus pieces of $Q$-rank $\rho$ and dimension $\ge T+\rho+(k+4)W+2\log_2M+2$.
   - **Thm 3.3 (collision-free hybrid):** low pieces, plus an affinely $\Phi$-glued web (any unimodular $\Phi$, any geometry) of dimension in $[T+kW+2\log_2M+2,\,D_t]$, plus at most $W$ arbitrary pieces of dimension $\ge2D_t+(k+2)W+2\log_2M+3\log_2n$.
4. **No closure.** The remaining configuration (§5) is: more than $\eta n/(k+1)$ wild pieces for every frame, or wild pieces of dimension comparable to the web they disagree with. This is 10's (R2)/(R3) with a counting constraint added.

## 1. The engine in a twisted frame

**Lemma 1.1 (subgroup averaging). Proved.** Let $G'$ be any subgroup of the signed stabilizer group $G_{s}$, and let $B'\subseteq G'$. Then for every $v$ some $g\in G'\setminus B'$ has
$$\lVert\Pi_gv\rVert^2\ \le\ \frac{\lVert v\rVert^2-\lVert P_{G'}v\rVert^2}{2(1-\lvert B'\rvert/\lvert G'\rvert)}\ \le\ \frac{\lVert v\rVert^2}{2(1-\lvert B'\rvert/\lvert G'\rvert)},$$
where $P_{G'}=\lvert G'\rvert^{-1}\sum_{g\in G'}g$ is the projector onto the common $+1$ eigenspace of $G'$.

*Proof.* $G'$ is an abelian group of Hermitian Paulis not containing $-I$, so $P_{G'}$ is an orthogonal projector. Then $\sum_{g\in G'}\langle v,\tfrac12(I-g)v\rangle=\tfrac{\lvert G'\rvert}2(\lVert v\rVert^2-\lVert P_{G'}v\rVert^2)$. The terms with $g\in B'$ are $\ge0$, so the average over the rest is at most the stated bound. $\square$

This is 08 Lemma 2.1(iii) with $G'=G_s$. It frees the engine to average over *subgroups*, which is what a structure-compatible kill would need.

**Lemma 1.2 (conjugation into a frame). Proved.** Let $\Phi$ be unimodular and $g=cX^aZ^b$, and define the **defect**
$$\zeta_g(x)=c\,\chi_b(x)\,\Phi(x+a)\,\bar\Phi(x).$$
Then $\bar\Phi\,g\,\Phi=M_{\zeta_g}\tau_a$, where $(\tau_ah)(x)=h(x+a)$ and $M$ denotes multiplication. So in the $\Phi$-frame,
$$\bar\Phi\,\Pi_g f=\tfrac12\big(h-\zeta_g\cdot\tau_ah\big),\qquad h=\bar\Phi f .$$
- If $\zeta_g\equiv1$ on $\mathrm{supp}(\tau_ah)=\mathrm{supp}(h)+a$, then $\Pi_g$ acts on $h$ as the Fourier multiplier $\tfrac12(1-\chi_\xi(a))$, i.e. the projection onto $\{\xi:\xi\cdot a=1\}$. **Fourier supports can only shrink.**
- If $\Phi=Q$ is a global stabilizer phase, then $\zeta_g=\kappa\chi_\beta$ with $\lvert\kappa\rvert=1$ and some $\beta\in\F_2^n$, on all of $\F_2^n$.
- If $s_j$ is affinely $\Phi$-glued and $g\in G_{s_j}$, then $\zeta_g$ is a constant times a character on $A_j$. It is $\equiv1$ there when the gluing is strict.

*Proof.* $(gf)(x)=c\chi_b(x)f(x+a)$, so $\bar\Phi(x)(gf)(x)=\zeta_g(x)\,(\bar\Phi f)(x+a)$. If $\zeta_g=1$ on the relevant set, then $\tau_a$ acts on the character $\chi_\xi$ as the scalar $\chi_\xi(a)$.

For global $Q$: $Q(x+a)\bar Q(x)$ is a constant times a character. For the $\Z_4$-linear part this is the computation $\ell(x+a)-\ell(x)=\ell(a)-2\sum_i\ell_ia_ix_i$; for the $\F_2$-quadratic part the derivative is affine.

For the last claim: $gs_j=s_j$ gives $c\chi_b(x)\omega_j(x+a)=\omega_j(x)$ on $A_j$, and $\bar\Phi\omega_j=\lambda\chi$ there. So $\zeta_g=\chi(x)\bar\chi(x+a)$ on $A_j$, which is $\chi(a)$, a constant. That constant is $1$ under strict gluing ($\chi\equiv1$). $\square$

**Proposition 1.3 (compatible kills exist only for tame pieces). Proved.** Let $Q$ be a global stabilizer phase and $\hat Q=2^{-n/2}Q$ the full-support stabilizer state. Call $g\in G_{s_j}$ **$Q$-compatible** if $\zeta_g\equiv1$ on $\F_2^n$, i.e. $g\in G_{s_j}\cap G_{\hat Q}$. The X-parts of the $Q$-compatible elements form
$$R^+_Q(s_j)=\{h\in R(\bar Q\omega_j):\ c_h=1\},$$
a subspace of dimension $\ge\dim A_j-\rho_Q(s_j)-1$, and the compatible group is isomorphic to it. So a cheap compatible kill (Lemma 1.1 with $G'$ = the compatible group and $B'$ = the X-parts of weight $\le2k$) exists iff $s_j$ has $Q$-radical $\gtrsim(2k+2)\log_2n$. That is, only when $s_j$ is already $Q$-tame, with Fourier cost $D(r)2^{-r}$ by 10 Thm 1.4.

*Proof.* $G_{\hat Q}$ contains exactly one element for each X-part $a\in\F_2^n$, since $\hat Q$ has full support: fibres of size $2^{n-n}$ (08 Lemma 2.1(ii)).
- ($\Rightarrow$) Suppose $g\in G_{s_j}\cap G_{\hat Q}$. Then $a\in\vec A_j$, and dividing $c\chi_b(x)\omega_j(x+a)=\omega_j(x)$ by $c\chi_b(x)Q(x+a)=Q(x)$ on $A_j$ gives $(\bar Q\omega_j)(x+a)=(\bar Q\omega_j)(x)$. So $a\in R^+_Q$.
- ($\Leftarrow$) Given $a\in R^+_Q$, let $g$ be the element of $G_{\hat Q}$ with X-part $a$. Then $(gs_j)(x)=c\chi_b(x)Q(x+a)\cdot(\bar Q\omega_j)(x+a)=Q(x)(\bar Q\omega_j)(x)=\omega_j(x)$, so $g\in G_{s_j}$.
- $h\mapsto c_h$ is a character of the radical, so $R^+_Q$ has index $\le2$ in it.
- The compatible group maps injectively onto its X-parts, because its Z-only elements lie in $G_{\hat Q}$, which has only the identity there. $\square$

**Corrections from referee 15 on route 10.** This file uses only 10's Thm 1.4 (coordinator-verified), Lemma 3.2 (refereed Correct) and the argument of Thm 3.5 (refereed Correct). Where route 10's anatomy is cited:
- Thm 5.1 is used with wildness defined modulo $U^\ast$ (the low heavy pieces plus $\mathcal Z$).
- Lemma 5.5 is used only in its directional form, with length bound $L\ge(w'-r_\ast-2q)/(2\lambda)$.

Nothing here uses Thm 2.4's $\gamma_E$ or 10's Prop 6.3.

**Reading.** In a global frame the engine cannot kill a $Q$-wild piece "for free". Every admissible $g$ has a nontrivial defect $\zeta_g=\kappa\chi_\beta$, and that defect is what damages the other pieces (§2). The only gain from compatibility is in the thin band of radicals between $(2k+2)\log_2n$ and 10's $r_\ast$, where killing costs $1+o(1)$ instead of $D(r)2^{-r}$.

**Lemma 1.4 (restricted-direction kills). Proved.** Let $Z\subseteq\vec A_j$ be any subspace of dimension $z$, and put $G'_Z=\{g\in G_{s_j}:a_g\in Z\}$. This is a subgroup, since the X-part map is a homomorphism. For every error $v$ some $g\in G'_Z$ has
$$\lvert a_g\rvert\ge2k+1\quad\text{and}\quad\lVert\Pi_gv\rVert^2\le\frac{\lVert v\rVert^2}{2(1-\beta_k(z))},\qquad\beta_k(z)=\binom z{\le2k}2^{-z}.$$
*Proof.* Lemma 1.1 with $G'=G'_Z$ and $B'=\{g:\lvert a_g\rvert\le2k\}$.
- Each X-part has a fibre of the same size $2^{n-d_j}$ in $G'_Z$, so $\lvert B'\rvert/\lvert G'_Z\rvert=\lvert\{a\in Z:\lvert a\rvert\le2k\}\rvert\,2^{-z}$.
- $\lvert\{a\in Z:\lvert a\rvert\le2k\}\rvert\le\binom z{\le2k}$ by the pivot projection of 04 Lemma 2.1: pivot coordinates inject $Z$ into $\F_2^z$ without increasing weight. $\square$

**This is the key new freedom.** 08 averages over the whole group $G_{s_j}$ and can exclude only a small-density set of X-parts. Lemma 1.4 lets the X-part be confined to *any* subspace $Z$ of dimension $z\ge(2k+3)\log_2n$, at cost $1+O(n^{-3})$ per kill. The error still halves on average: 08 Remark 2.4 applies verbatim to any subgroup. §2 and Thm 3.3 use this to steer $a$ away from the glued web.

## 2. What survives one engine step

Fix one step with $g=cX^aZ^b$ and first restriction $p=p_1$, where $a_p=1$. For a term $t=2^{-d/2}\omega\mathbf 1_A$ the image before rescaling is $R_p\Pi_gt$, i.e. for $y\in H_0=\{y_p=0\}$:
$$(R_p\Pi_gt)(y)=\tfrac12\big(t(y)-c\chi_b(y)\,t(y+a)\big).$$
- **Case A** ($a\in\vec A$): the image is supported in $A\cap H_0$.
- **Case B** ($a\notin\vec A$): the image lives on the flat $A'=(A+\langle a\rangle)\cap H_0$ of dimension $d$. It has two cells, $C_0=A\cap H_0$ (value $t(y)/2$) and $C_1=(A\cap H_1)+a$ (value $-c\chi_b(y)t(y+a)/2$). One cell may be empty.

For two terms $l,l'$, a point $y\in H_0$ is a **cross-collision** if $y\in A_l$, $y+a\in A_{l'}$, $y\notin A_{l'}$ and $y+a\notin A_l$. There the images of $l$ and $l'$ meet although the preimages were different points. In other words, $y\in A_l\cap(A_{l'}+a)$, so cross-collisions can occur only if $a\in A_l+A_{l'}$.

**Lemma 2.1 (rank drift in a global frame). Proved.** Let $Q$ be a global stabilizer phase and $t$ a term with $Q$-rank $\rho$ and dimension $d$. After one full step (projection plus $k+1$ restrictions), the image is $0$ or a stabilizer state of dimension $d'\in[d-k-2,\,d]$ and $Q'$-rank $\rho'\le\rho+2$, where $Q'$ is $Q$ restricted to the surviving coordinates. After $W$ steps: $d'\ge d-(k+2)W$ and $\rho'\le\rho+2W$, *whatever the $g$'s are*.

*Proof.* Write $\psi=\bar Q\omega$ on $A$. By Lemma 1.2, $\zeta_g=\kappa\chi_\beta$ globally, and the $Q$-frame image is $G(y)=\tfrac12(\psi(y)-\zeta_g(y)\psi(y+a))$.
- *Case B.* $G=\psi/2$ on $A$ and $G=-\zeta_g\psi(\cdot+a)/2$ on $A+a$. For $h\in R(\psi)\cap\ker\chi_\beta$, both cells give the same multiplier: $G(y+h)/G(y)=c_h$ on $A$, and $=\chi_\beta(h)c_h=c_h$ on $A+a$. So $R(G)\supseteq R(\psi)\cap\ker\chi_\beta$, which has codimension $\le1+\rho+1$ in $\vec A+\langle a\rangle$. Intersecting with the hyperplane $H_0$ does not raise the codimension of the radical: $\dim(R\cap\vec X)\ge\dim R+\dim\vec X-\dim\vec A''$. So $\rho'\le\rho+2$, and $\dim A'=d$.
- *Case A.* $G=\tfrac12\psi\,(1-\kappa'\chi_\gamma)$ on $A$, where $\zeta_gD_a\psi=\kappa'\chi_\gamma$ is a constant times a character. By 08 (P1) the image is a stabilizer state or $0$. So either $\kappa'=\pm1$, and the image is $\psi$ on a hyperplane half of $A$ (rank does not increase); or $\kappa'=\pm i$, and $(1-\kappa'\chi_\gamma)/2$ is a constant times $i^{f}$ with $f$ an affine $\F_2$-function, whose radical contains $\ker\gamma$. Either way $\rho'\le\rho+1$, and the dimension drops by $\le2$ after $R_p$ (as $x_p$ is nonconstant on $A$).
- *Further restrictions* lower the dimension by $\le1$ each and never raise the rank.
- Rank is subadditive and the defects compose, so the $W$-step bounds follow by induction. $\square$

**Lemma 2.2 (collision cells; Hessian inheritance). Proved.** Let $\beta_\omega$ be the symmetric second-difference form of a stabilizer phase $\omega$ on $\vec A$ (referee 15, (L1)).
1. At a cross-collision $y$ of $l$ and $l'$, the images have relative phase
$$\Psi(y)=-c\chi_b(y)\,\omega_{l'}(y+a)\,\bar\omega_l(y).$$
On the collision flat $A_l\cap(A_{l'}+a)$, whose direction is $\vec A_l\cap\vec A_{l'}$, its form is $\beta_\Psi=(\beta_{\omega_l}+\beta_{\omega_{l'}})\vert_{\vec A_l\cap\vec A_{l'}}$. It does not depend on $g$ at all.
2. **Transport.** If moreover $y\in A_j$ (so also $y+a\in A_j$), then $\Psi(y)=-\psi_{lj}(y)\,\psi_{jl'}(y+a)$, with $\psi_{uv}=\bar\omega_u\omega_v$.
3. Consequently, cross-collisions between two pieces that already *overlap and agree affinely* create affinely agreeing cells: their forms agree on $\vec A_l\cap\vec A_{l'}$. Only collisions between pieces with **incompatible forms** on $\vec A_l\cap\vec A_{l'}$ create disagreement. This includes pieces with disjoint supports, which were never constrained.

*Proof.*
1. The formula is immediate from the image formula. Characters and constants have zero second differences, and $\beta$ is translation invariant because second differences of a stabilizer phase are constant.
2. Since $g\in G_{s_j}$, we have $c\chi_b(y)\omega_j(y+a)=\omega_j(y)$ on $A_j$. Substitute $c\chi_b(y)=\omega_j(y)\bar\omega_j(y+a)$. $\square$

**Example 2.3 (arbitrary-$\Phi$ gluing, private mass and Kraft are not preserved). Proved.** Take:
- a flat $A_0$ with $x_1\equiv0$ on it, and the parallel flat $A_0+e$, where $e\notin\vec A_0$ and $e_1=1$;
- $\tau_0$ on $A_0$ with phase $\omega_0$, and $\tau_1$ on $A_0+e$ with phase $\omega_1$, where $\beta_{\omega_0}-\beta_{\omega_1}$ has rank $\rho$ on $\vec A_0$;
- a wild term $s_j$ with $\vec A_j\subseteq\vec A_0\oplus\langle e\rangle$ and $\vec A_j\not\subseteq\vec A_0$.

Before the step:
- $\tau_0,\tau_1$ have disjoint supports, so both are fully private ($\pi=1$);
- their Kraft sum is $0$;
- they are glued by the unimodular $\Phi=\omega_0\mathbf 1_{A_0}+\omega_1\mathbf 1_{A_0+e}$.

Every $a\in\vec A_j\setminus\vec A_0$, which is half of $\vec A_j$, has $a\in e+\vec A_0$. The step with such an $a$ and $p=1$ maps $\tau_1$ onto $A_0\cap H_0$, where $\tau_0$ also lives. After the step:
- the two images share their support, so $\pi=0$;
- their relative phase has rank $\ge\rho-2k$ after the remaining $k$ restrictions, by Lemma 2.2 and restriction;
- no unimodular $\Phi'$ glues both unless $\rho\le2k+O(1)$.

So $\Phi$-gluing, privacy and Kraft-lightness are all destroyed. Note that the full-group kill of 08 picks such an $a$ with probability $\tfrac12$ and cannot exclude that set, since its density is $\tfrac12$. The restricted kill of Lemma 1.4 with $Z\subseteq\vec A_0\cap\vec A_j$ avoids it. $\square$

**Lemma 2.4 (collision-free steps preserve everything at the fold). Proved.** Let $\mathcal G$ be a family with union $U=\bigcup_{l\in\mathcal G}A_l$, affinely glued by a unimodular $\Phi$. Suppose $a\notin U+U=\bigcup_{l,l'\in\mathcal G}(A_l+A_{l'})$; the case $l=l'$ gives $a\notin\vec A_l$. Then:
1. The fold $\phi(x)=x+x_pa$ is injective on $U$. It maps each $A_l$ bijectively onto the image flat $A'_l$, and it maps $A_l\cap A_{l'}$ onto $A'_l\cap A'_{l'}$. So the support pattern (all intersections, and private fractions) is carried over exactly.
2. Define $\Phi_1(y)=\Phi(y)$ for $y\in U\cap H_0$, $\Phi_1(y)=c\chi_b(y)\Phi(y+a)$ for $y\in(U\cap H_1)+a$, and $\Phi_1=1$ elsewhere. This is well defined. Every image $R_p\Pi_g\tau_l$ is affinely $\Phi_1$-glued, with full twisted radical $\vec A'_l$.
3. The next $k$ coordinate restrictions keep affine gluing, with $\Phi_1$ restricted, and lower each dimension by $\le1$. They need **not** preserve private fractions or Kraft sums.

*Proof.*
1. $\phi(x)=\phi(x')$ with $x\ne x'$ forces $x'=x+a$, i.e. $a\in U+U$. Also $\phi(A_l)=A'_l$, because $a\notin\vec A_l$ puts us in Case B with $\lvert A'_l\rvert=\lvert A_l\rvert$.
2. $\Phi_1$ is well defined because $(U\cap H_0)\cap((U\cap H_1)+a)\subseteq U\cap(U+a)=\emptyset$. Write $\bar\Phi\omega_l=\lambda_l\chi_l$ with $\chi_l$ extended to a global character. On $C_0$ the $\Phi_1$-twist of the image is $\lambda_l\chi_l(y)$. On $C_1$ it is $-\lambda_l\chi_l(y+a)=-\lambda_l\chi_l(a)\chi_l(y)$. The two cells are the cosets of $\vec A_l\cap\{h_p=0\}$ in $A'_l$, so their indicator difference is a $\pm1$ character of $A'_l$, and the twist is a constant times a character.
3. For the negative part of item 3, take a piece whose private half is $\{x_q=1\}\cap A_l$; restricting to $x_q=0$ removes it. $\square$

**Proposition 2.5 (kills shortcut paths instead of cutting them). Proved (identity and rank bound); Sketch (consequence for frustration).** Let $l,j,l'$ be pieces and kill $j$ with any $g\in G_{s_j}$ whose X-part satisfies $a\notin\vec A_l\cup\vec A_{l'}$ and $a\in A_l+A_{l'}$. Put $K=\vec A_l\cap\vec A_{l'}\cap\{h_p=0\}$.
1. If the cell $E=A_l\cap(A_{l'}+a)\cap H_0$ is nonempty, it is a flat with direction $K$. The images of $l$ and $l'$ are both nonzero on $E$, and their relative phase has form $(\beta_{\omega_l}+\beta_{\omega_{l'}})\vert_K$.
2. If the edges $l$–$j$ and $j$–$l'$ have relative ranks $\rho_1,\rho_2$ on $\vec W_{lj}$ and $\vec W_{jl'}$, then the new edge has rank
$$\le\rho_1+\rho_2+2q,\qquad q=\mathrm{codim}_K(K\cap\vec A_j).$$
3. If $\vec A_j\subseteq\vec A_l+\vec A_{l'}$ and $A_l\cap A_{l'}\ne\emptyset$, then *every* $a\in\vec A_j\setminus(\vec A_l\cup\vec A_{l'})$ has $a\in A_l+A_{l'}$. So no choice of $g$, and no restricted subgroup (Lemma 1.4), avoids creating the edge.

*Proof.*
1. $a\notin\vec A_l$ and $a\notin\vec A_{l'}$ make the images single-valued on $E$: the image of $l$ comes from $y$ and the image of $l'$ from $y+a$. Lemma 2.2(1) gives the form.
2. On $K\cap\vec A_j$ we have $\beta_l+\beta_{l'}=(\beta_l+\beta_j)+(\beta_j+\beta_{l'})$, each summand of rank $\le\rho_1$ resp. $\le\rho_2$, because $K\cap\vec A_j$ lies in $\vec W_{lj}$ and in $\vec W_{jl'}$ (the forms are intrinsic, referee 15 (L1)). Compressing from $K$ to the codimension-$q$ subspace $K\cap\vec A_j$ drops rank by $\le2q$.
3. $A_l+A_{l'}=\vec A_l+\vec A_{l'}$ when the two flats meet. $\square$

**Consequence (Sketch).** In a near-duplicate web the hypothesis of item 3 is the generic situation: each $\vec A_j$ lies in the span of two neighbours. So killing an interior vertex of a forced-inside path $l$–$j$–$l'$ replaces it by a direct edge of rank $\le\rho_1+\rho_2+2q$, which is still forced-inside when that is $<2\lambda$.

The same holds at an endpoint of the forced-across edge. Killing $l_L$ in the cycle $l_0\dots l_L$ creates a shortcut $l_{L-1}$–$l_0$ of rank $\ge\mathrm{rk}(\psi_{l_Ll_0})-\rho-2q$, which is still forced-across. So a frustrated cycle stays frustrated and only gets shorter by one. By the directional Lemma 5.5 (referee 15), it can be removed only after about $2\lambda/\rho$ consecutive kills along it, when the shortcut rank crosses $2\lambda$. That is, $O(\log M)$ kills per frustrated cycle, *if* those kills create no new frustrated shortcuts elsewhere; I cannot control that.

**Test on referee 15's sliding-window cycle** ($V_i=\mathrm{span}(e_{i+1},\dots,e_{i+m})$, $\omega_i=(-1)^{G+H_i}$).
- $V_1\subseteq V_0+V_2$, so item 3 applies to every kill of piece $1$.
- For $a\in V_1$ with $a_2=a_{m+1}=1$ (so $a\notin V_0\cup V_2$), the new edge $0$–$2$ lives on a coset of $\mathrm{span}(e_3,\dots,e_m)\cap\{h_p=0\}$. Its form is $H_2$ restricted, of rank $4=\rho_1+\rho_2$.
- The cycle $0,2,3,\dots,j$ is still frustrated: the chord has rank $2j$.
- (Kills with $a\in V_0\cap V_1$ act as Case A on piece $0$ and create the same shortcut from the $l'$ side.)

This confirms item 2 with equality. Together with Lemma 2.2(1): **at the level of the forms $\beta_{\omega_l}$, the engine only deletes vertices and restricts forms; it never changes the relative forms of the surviving pairs.** Quadratic holonomy is therefore invariant under kills, up to the deleted vertices.

## 3. The hybrid class theorems

**Lemma 3.1 (final capture step). Proved.** Let $\Phi$ be unimodular on $\F_2^{n'}$, $\Lambda'=\Lambda_k(n')$, $N'=\binom{n'}k$, $M\ge1$ and $g_0=\lceil2\log_2M\rceil+2$. Consider a family of at most $M$ terms, each either
- *lo*: of dimension $\le T$; or
- *hi*: with $\bar\Phi\omega_t$ stabilizer-type on $A_t$ and twisted radical $R_t$ of dimension $r_t\ge T+g_0$.

If $\mathrm{dist}(\mathbf 1_{\Lambda'},\mathrm{span})^2\le\epsilon^2N'$, then
$$\sqrt{1-\epsilon^2}\ \le\ \sqrt{\frac{M\,D(T)}{N'}}+\sqrt{\tfrac43\,D(T+g_0)\,2^{-T}} .$$
*Proof.*
- $\mathrm{cap}\ge1-\epsilon^2$ for the normalised target $u'=N'^{-1/2}\mathbf 1_{\Lambda'}$.
- Take $v=v_{\rm lo}+v_{\rm hi}$ in the span, and let $U$ be the union of the lo supports. Exactly, $\langle v,u'\rangle=\langle v,\Pi_Uu'\rangle+\langle v_{\rm hi},\Pi_{U^c}u'\rangle$.
- First term: $\le\lVert v\rVert\sqrt{\lvert\Lambda'\cap U\rvert/N'}\le\lVert v\rVert\sqrt{MD(T)/N'}$, by 04 Lemma 2.1.
- Each $\bar\Phi$-twisted hi term has Fourier support in one coset of $R_t^\perp$ (10 Lemma 1.2). So 10 Lemma 3.2 (refereed Correct) gives $\lVert\mathbf 1_Uv_{\rm hi}\rVert\le\theta\lVert v_{\rm hi}\rVert$ with $\theta^2\le M^22^{T-(T+g_0)}\le\tfrac14$.
- Then $\lVert v\rVert\ge\lVert\mathbf 1_{U^c}v\rVert=\lVert\mathbf 1_{U^c}v_{\rm hi}\rVert\ge\sqrt{1-\theta^2}\lVert v_{\rm hi}\rVert$, as in 10 Thm 3.5.
- 10 Thm 1.4 on the sub-target $N'^{-1/2}\mathbf 1_{\Lambda'\setminus U}$ gives the second term $\le\lVert v_{\rm hi}\rVert\sqrt{\mathrm{cost}}$, where $\mathrm{cost}\le M\,D(T+g_0)2^{-T-g_0}\le D(T+g_0)2^{-T}/(4M)$ by monotonicity of $D(r)2^{-r}$.
- Combine and divide by $\lVert v\rVert$. $\square$

For $T\ge(2k+3)\log_2n'$ and $M\le2^{n'/4}$, the last term is $\le(2n')^{k/2}n'^{-(k+1.5)}=o(1)$. So $M\ge(1-\epsilon^2-o(1))\,N'/D(T)$.

**Common setting for Thms 3.2 and 3.3.**
- $k\ge2$ fixed, $\eta\in(0,\tfrac12)$, and $\delta<1$ with $\delta_1^2:=\delta^2(1-\eta)^{-k}<1$.
- $n\ge n_0(k,\eta,\delta)$, and $u=\sum_{l\le M}c_ls_l$ with $\lVert D^n_k-u\rVert\le\delta$ and $M\le2^{n/4}$.
- $(2k+3)\log_2n\le T\le n$, $W\in\mathbb N$ with $(k+1)W\le\eta n$, $g_0=\lceil2\log_2M\rceil+2$ and $z=\lceil(2k+3)\log_2n\rceil$.

Both conclusions read
$$M\ \ge\ \big(1-\delta_1^2-o(1)\big)\,\binom{n-(k+1)W}{k}\Big/\binom T{\le k}. \tag{$\ast$}$$
With $T=n^{1-2/k-\epsilon}$ this is $\Omega_{k,\eta,\delta}(n^{2+k\epsilon})$: $n^{2+3\epsilon}$ at $k=3$, $n^{2+5\epsilon}$ at $k=5$.

**Theorem 3.2 (global-frame hybrid). Proved.** Let $Q$ be a global stabilizer phase. Suppose every term of dimension $>T$ either
- lies in a set $\mathcal K$ with $\lvert\mathcal K\rvert\le W$ (arbitrary: any phase, any dimension, any overlaps); or
- satisfies $d_l-\rho_Q(s_l)\ge T+g_0+(k+4)W$.

Then $(\ast)$ holds.

*Proof.* Work with $\psi=\mathbf 1_\Lambda$ and the error $v=\psi-\sqrt N u$, so $\lVert v\rVert^2\le\delta^2N$.
- *Kill loop.* While some term of $\mathcal K$ has a current image of dimension $>T$, apply 08 Lemma 4.1 to it. Its choice of $g$ is the full-group average of 08 Lemma 2.1(iii), which is Lemma 1.1 here.
  - Each step multiplies the relative error by $\le(1-\beta_k(T))^{-1}$ times the target-shrink factor, and $\beta_k(T)\le T^{2k}n^{-(2k+3)}\le n^{-3}$.
  - There are $W'\le W$ steps, leaving $n'=n-(k+1)W'\ge(1-\eta)n$ qubits.
  - $N/N'\le(1-\eta)^{-k}(1+O(k^2/n))$.
  - So the final relative error satisfies $\epsilon'^2\le\delta_1^2(1+o(1))$, and the target is exactly $\mathbf 1_{\Lambda'}$ (08 Lemma 4.1).
- *Classifying the survivors.* Every surviving image is $0$ or a stabilizer state.
  - Images of low terms and of $\mathcal K$ terms have dimension $\le T$: dimension never grows (08 Lemma 2.3), and the loop ended.
  - For the other high terms, Lemma 2.1 gives $d'\ge d-(k+2)W$ and $\rho_{Q'}\le\rho+2W$. So the $Q'$-radical has dimension $d'-\rho'\ge T+g_0$, where $Q'$ is $Q$ restricted to the surviving coordinates, still a global stabilizer phase.
- *Finish.* Lemma 3.1 with $\Phi=Q'$ gives $M\ge(1-\epsilon'^2-o(1))N'/D(T)$. $\square$

**Theorem 3.3 (transverse-kill hybrid, arbitrary gluing phase). Proved.** Let $\Phi$ be *any* unimodular function. Split the terms as $\mathcal G\sqcup\mathcal K\sqcup\mathcal L_0$:
- $\mathcal G$: affinely $\Phi$-glued ($\bar\Phi\omega_l=\lambda_l\chi_l$ on $A_l$), each of dimension $\ge T+g_0+kW$;
- $\mathcal K$: at most $W$ arbitrary terms, each with **transverse excess**
$$\mathrm{ex}_j:=d_j-\max_{l,l'\in\mathcal G}\dim\big(\vec A_j\cap(\vec A_l+\vec A_{l'})\big)\ \ge\ z+g_0+(k+3)W$$
(the maximum includes $l=l'$; it is $0$ if $\mathcal G=\emptyset$);
- $\mathcal L_0$: all remaining terms, of dimension $\le T$.

Then $(\ast)$ holds.

*Proof.* Same loop as Thm 3.2, but every kill uses Lemma 1.4 with a steering subspace $Z$. Embed all current subspaces into $\F_2^n$ by zero-padding the deleted coordinates, which preserves sums and intersections.

*Invariants after $i$ steps with X-parts $a_1,\dots,a_i$ (padded):*
- (I1) $\vec A^{(i)}_l\subseteq\vec A_l+\mathrm{span}(a_1,\dots,a_i)$ for $l\in\mathcal G$.
- (I2) $\vec A^{(i)}_j\supseteq\vec A_j\cap K_i$ with $\mathrm{codim}\,K_i\le(k+2)i$, for each surviving $j\in\mathcal K$.
- (I3) Every $\mathcal G$-image is affinely glued to a unimodular $\Phi_i$, with dimension $\ge d_l-ki$.

*Why they hold.*
- (I1): Case B adds $a$ and restrictions only intersect; Case A never occurs for $\mathcal G$ (see below).
- (I2): the Case A/B analysis of Lemma 2.1 loses $\le2$ directions at the projection and first restriction, and $\le1$ per further restriction.
- (I3): Lemma 2.4 at each step, once collision-freeness is shown.

*Choice of $Z$ at step $i+1$.* Let $j\in\mathcal K$ survive, with $X=\vec A^{(i)}_j$ of dimension $x$. For $l,l'\in\mathcal G$ let $Y=\vec A^{(i)}_l+\vec A^{(i)}_{l'}$. The excess $e(X,Y):=\dim X-\dim(X\cap Y)=\dim(X+Y)-\dim Y$ is monotone in $X$ and drops by $\le\dim S$ when $S$ is added to $Y$. By (I1)-(I2),
$$e(X,Y)\ \ge\ e(\vec A_j\cap K_i,\ \vec A_l+\vec A_{l'})-i\ \ge\ \mathrm{ex}_j-(k+2)i-i\ \ge\ z+g_0 .$$
Now let $Z$ be a uniformly random $z$-dimensional subspace of $X$. The flat $A^{(i)}_l+A^{(i)}_{l'}$ meets $X$ in $\emptyset$ or a coset $C$ of $X\cap Y$, of size $2^{x-e}$. Each nonzero vector lies in $Z$ with probability $\le2^{z-x}$. So
$$\Pr[Z\cap(C\setminus\{0\})\ne\emptyset]\ \le\ 2^{x-e}\,2^{z-x}\ \le\ 2^{-g_0}\ \le\ \tfrac1{4M^2}.$$
A union bound over at most $M^2$ pairs (including $l=l'$) gives a $Z$ with $Z\setminus\{0\}$ disjoint from $U^{(i)}+U^{(i)}$, where $U^{(i)}$ is the union of the current $\mathcal G$ supports.

*The kill.* Lemma 1.4 gives $g\in G_{s_j}$ with $a\in Z$, $\lvert a\rvert\ge2k+1$, and error factor $\le(1-\beta_k(z))^{-1}\le(1-n^{-3})^{-1}$. Since $a\notin U^{(i)}+U^{(i)}$:
- Lemma 2.4 applies: gluing is preserved at the fold, and dimensions are unchanged there (Case B, since $a\notin\vec A_l$);
- the $k$ further restrictions keep affine gluing and lower each dimension by $\le1$;
- the target computation of 08 Lemma 4.1 needs only $\lvert a\rvert\ge2k+1$;
- the term $s_j$ is killed ($\Pi_gs_j=0$).

So after at most $W$ steps no $\mathcal K$ term survives.

*Finish.* The error bookkeeping is as in Thm 3.2. The survivors are:
- $\mathcal L_0$ images, of dimension $\le T$;
- $\mathcal G$ images, affinely glued to $\Phi_{\rm fin}$ with full twisted radical of dimension $\ge d_l-kW\ge T+g_0$.

Lemma 3.1 with $\Phi=\Phi_{\rm fin}$ finishes. $\square$

**Remarks.**
1. *Containments.* Thm 3.2 with no tame terms is exactly 08 Thm 4.3. Thm 3.2 with $W=0$ is 10 Cor 3.4 for $Q$-glued webs, without private pieces. Thm 3.3 with $W=0$ is 10 Cor 3.4 for every affinely glued web, again without private pieces.
2. *Strictly new members.*
   - Thm 3.2: at most $\eta n/(k+1)$ arbitrary wild terms of dimension up to $n$, plus a $Q$-glued web of *any* size of dimension $\ge T+g_0+(k+4)W$, plus low terms. 08 fails because there are $\omega(n)$ high terms. 10 fails because the wild terms of dimension $\ge n^{1-1/k}$ carry $\gg N$ layer points and also break $\theta$.
   - Thm 3.3: the same with an arbitrary gluing phase, provided the wild terms have $z+g_0+(k+3)W=O(\log n)+(k+3)W$ directions outside every pairwise sum of web directions.
3. *Private pieces are not included*, because restrictions destroy private fractions (Lemma 2.4(3)). Private pieces of dimension $\le T$ are low anyway. Larger ones must be charged to $\mathcal K$ or be glued.
4. *Where the $W$-dependent margins come from.*
   - Thm 3.2: rank drift ($2W$) plus dimension loss ($(k+2)W$).
     - The $+2$ per step is attained. Take $Q=1$ and $\tau$ uniform on a subcube $A$ with $x_p$ free on $A$, and let $g$ be in Case B with Z-part $b$, where $y\mapsto b\cdot y$ is nonconstant on $A\cap H_0$ and independent of the cell indicator $t(y)$. Then the image phase is $(-1)^{t(y)\,b\cdot y}$ times affine factors, and the quadratic form $t\cdot(b\cdot y)$ has rank $2$.
     - The dimension loss is attained by restrictions on coordinates that are free on the piece.
   - For $W\le T$ the margins are $O(T)$, so the classes are natural. For $W=\Theta(n)$ they force linear-dimensional tame pieces.
   - A drift-free variant of Thm 3.2 (Sketch): steer $a$ into the kernel of the map $a\mapsto\beta_{\bar Q\omega_j}(a,\cdot)\vert_{\vec A_j\cap Y_{\rm web}}$, where $Y_{\rm web}=\sum_{l\in\mathcal G}\vec A_l$. This requires $\vec A_j$ to have $\gtrsim(2k+3)\log_2n$ directions outside the *total* web span, which is stronger than Thm 3.3's pairwise condition.

## 4. How many kills are needed, and can the adversary force $\omega(n)$?

**Proposition 4.1 (kill budget versus wild count). Proved** (from 10 Thm 5.1 with referee 15's fix (A1), plus rigidity). Let $\mathrm{cap}\ge1-\delta^2$, $M\le(1-\delta^2)/(72F)$, and $T$ as in 10 Thm 5.1. Fix any $\Phi$ and $\mathcal Z$ for which alternatives (b) and (c) of that theorem fail. Then the wild pieces (modulo $U^\ast$) cover $\ge(1-\delta^2)N/72$ layer points. So, with $d_w$ the largest wild dimension,
$$\#\{\text{wild}\}\ \ge\ \frac{(1-\delta^2)\,N}{72\,D(d_w)} .$$
Consequently, if all wild pieces are to be removed by the engine ($\#\le\eta n/(k+1)$), then $D(d_w)\ge(1-\delta^2)(k+1)N/(72\eta n)$, i.e.
$$d_w\ \ge\ c_{k,\delta,\eta}\,n^{1-1/k}\qquad(n^{2/3}\text{ at }k=3,\ n^{4/5}\text{ at }k=5).$$
*Proof.* Each wild piece covers $\le D(d_w)$ layer points (04 Lemma 2.1). Solve for $d_w$ using $D(d)\le2d^k/k!$ and $N\ge(n/k)^k$. $\square$

**So the engine is relevant exactly in the "few, very fat wild pieces" regime.** Below dimension $n^{1-1/k}$ a counterexample automatically has more wild pieces than any inductive kill budget, whatever $\eta$ is (`thm:etastar` caps the budget at linear).

**Corollary 4.2 (mid-dimensional wild pieces by coverage). Proved.** Lemma 3.1 extends verbatim to a third class, *mid*: at most $M_{\rm mid}$ terms of dimension $\le d_1$. Replace $MD(T)$ by $MD(T)+M_{\rm mid}D(d_1)$, and require hi radicals $\ge d_1+g_0$. (Proof: $\lvert\Lambda'\cap U\rvert\le MD(T)+M_{\rm mid}D(d_1)$, and $\theta^2\le M^22^{d_1-(d_1+g_0)}$.)

So in Thms 3.2/3.3 the wild terms may be split three ways:
- killed ($\le W$);
- covered (mid, provided $M_{\rm mid}D(d_1)\le cN$);
- low.

The price is that the tame margin rises from $T$ to $d_1$.

**Example 4.3 (the anatomy can demand arbitrarily many kills). Proved.** Take referee 15's sliding-window frustrated cycle $\mathcal C$:
- $j+1$ pieces on $V_i\subseteq E=\mathrm{span}(e_1,\dots,e_{m+j})$, with $m\ge T$ and $j=\lfloor m/3\rfloor$;
- translate it by $S$ vectors $t_s\in\mathrm{span}(e_{m+j+1},\dots,e_n)$, pairwise distinct.

The copies $\mathcal C+t_s$ have pairwise disjoint supports. Each is frustrated: the chord has rank $2j$ and the path edges have rank $2$. Each interior piece is heavy, with private fraction $\le\tfrac14$. By Prop 2.5(3), every kill of a path vertex creates a forced-inside shortcut. So each copy needs $\ge1$ kill (Proved), and by the Consequence of Prop 2.5 about $2\lambda/2=\lambda$ kills (Sketch), before it can be split into near-orthogonal classes. With $M=n^{2+\epsilon}$ and $m=T\approx n^{1/3}$ at $k=3$, there are $S=M/(j+1)\approx3n^{5/3+\epsilon}$ copies, so $\ge S=\omega(n)$ kills are needed. $\square$

This is not a capture counterexample: the family covers $\le MD(m)\ll N$ layer points, so coverage prices it. But it shows that **no structural statement of the form "at most $O(n)$ pieces are wild" follows from the anatomy**. Ruling out $\omega(n)$ wild pieces needs capture counting, not the engine.

**On the three anatomy items of route 10.**
- *Non-glued heavy pieces.* Kerdock-type near-orthogonal classes are wild for every single $\Phi$ but are paid by 10 Thm 5.3 (refereed Correct). They need no kills. The relevant wildness is "outside every multi-class decomposition".
- *(R2) frustrated cycles.* Kills shortcut rather than cut (Prop 2.5). The count of independent frustrated cycles is not bounded by $O(n)$ (Example 4.3). The engine does not reach (R2).
- *(R3) many small disagreeing overlaps.* Every piece of the web may carry such overlaps, so the wild count can be $M$. Moreover, R3 pieces are embedded in the web (their large overlaps agree), so Thm 3.3's transversality fails and collisions are forced (Prop 2.5(3)). The engine does not reach (R3).

## 5. What remains, precisely

Combining 03 (refereed), 08 (under referee), 10 (refereed, with 15's fixes) and this route: a $\delta$-approximant of $D^n_k$ ($k\in\{3,5\}$) with $M\le n^{2+\epsilon}$ terms must satisfy all of the following, with $T=c_kn^{1-2/k-\epsilon/k}$.
1. (10 Thm 5.1 + (A1)) For every unimodular $\Phi$ and exceptional family $\mathcal Z$, either the directional Kraft window (b) fails, or $\mathcal Z$ carries $\Omega(N)$ layer points, or the $\Phi$-wild heavy pieces of dimension $>T$ cover $\Omega(N)$ layer points.
2. (Prop 4.1) Hence there are $\ge cN/D(d_w)$ wild pieces; this is $>\eta n/(k+1)$ unless $d_w\gtrsim n^{1-1/k}$.
3. (Thm 3.3) If the non-wild high pieces are affinely $\Phi$-glued, then more than $W$ of the wild pieces (for every $W\le\eta n/(k+1)$, with the margins of Thm 3.3) have transverse excess $<z+g_0+(k+3)W$. That is, they are **embedded**: up to $O(\log n)+O(W)$ directions, they lie in the sum of two web direction spaces.
4. (Thm 3.2) For every global stabilizer phase $Q$, more than $W$ pieces of dimension $>T$ are $Q$-wild or $Q$-marginal (margin $(k+4)W+g_0$).
5. (Prop 2.5) The embedded wild pieces cannot be removed by the engine without transporting their phase disagreement to the surviving neighbours.

**Reduced problem after route 17.** Price $\omega(n)$ heavy, high-dimensional ($\ge n^{1-2/k-\epsilon}$) wild pieces that are **embedded** in a glued web, i.e. near-duplicates of web pieces, with their disagreement being quadratic holonomy (R2) or many small overlaps (R3).

This is 10's residual, with two facts added:
- the few-fat-wild-pieces case is closed (Thms 3.2/3.3 plus Prop 4.1);
- the engine provably cannot help on what is left (Prop 2.5, Example 4.3).

The window (R1) is untouched: every theorem here keeps a gap of $g_0$ plus the $W$-margins above $T$.

**What would close it.** 10's proposed "wild block charged $O(F)$" bound (next step of 10) is exactly what is missing. Prop 2.5 shows that the kill engine *is not* such a charge. It deletes a vertex at cost $1+o(1)$, but it reinserts that vertex's relative phase between its neighbours at no cost. What would suffice is a one-shot charge of $O(n^{k-2-\epsilon'}F)$ per embedded wild piece; $O(F)$ is more than enough. For $k=3$ that means $\mathrm{cap}\lesssim M\,n^{1-\epsilon'}F$ on the embedded part. Then capture $\ge c$ forces $M\ge c\,n^{2+\epsilon'}/C$.

## 6. Adversary checks

Thms 3.2 and 3.3 are inequalities proved for every family in their classes, so these are consistency checks and a record of membership.

| adversary | Thm 3.2 | Thm 3.3 | consistent? |
|---|---|---|---|
| path basis, Fibonacci plane chain, rigid 3-dim subspaces | all low | all low | yes: coverage prices them |
| nested chain, $\pm1$ phases, all dims $0..t$ | $Q=1$ glued; but more than $W$ pieces fall in the window $(T,T+g_0+(k+4)W)$ | same (window) | outside both, as for 10 (R1); 04 shells cover it |
| nested chain skipping a window of width $g_0+(k+4)W$ above $T$ | in ($W=0$ suffices) | in | yes |
| Kerdock / Kerdock-dual cluster, $p$ pieces on a $\sigma$-flat, $\sigma>T$ | in, with $\mathcal K$ = $p-1$ pieces, if $p-1\le W$ and $\sigma\ge T+g_0+(k+4)W$ | **out**: transverse excess $0$ (common support) | yes; 03 Lemma 4.3 prices it linearly anyway |
| 32/31 (6-sets through $0$), 16/15 sieve pair (dim 9), $\delta_0$ gadget | low | low | yes |
| whole-cube sieve pair $\mathbf 1_P$, $i^{\lvert x\rvert-k}\mathbf 1_P$ (08 §6.1, $M=2$, dim $n-1$) | in: $Q=1$, $\mathcal K$ = the $i^{\lvert x\rvert}$ piece, $W=1$ | in if $\vec A_{\mathcal K}$ has excess over $\vec P$: **no** (same direction) | Thm 3.2 says $M\ge cN/D(T)$, so the pair is not a $\delta$-approximant. True: its junk at weights $k\pm4,\dots$ has norm $\gg\sqrt N$. |
| Example 2.3 (parallel cosets with different Hessians plus wild $s_j$) | out (no global $Q$ glues both) | out (excess $\le1$) | yes; Example 2.3 shows gluing genuinely breaks there |
| sliding-window frustrated cycle (referee 15) and its translates (Ex. 4.3) | out (frustrated) | out | yes; Prop 2.5 verified on it with equality |
| web on coordinates $[1,n/2]$ plus $\le W$ wild flats whose directions lie mostly in $(n/2,n]$ | in if the web is $Q$-glued | **in** for any gluing phase | new members; no earlier class contains them when the wild dims exceed $n^{1-1/k}$ |

No proved statement is contradicted.

## Hand-back

**Main results.**
1. **Proved: Lemma 1.4 (restricted-direction kills).** The engine may confine the X-part of its Pauli to *any* subspace $Z\subseteq\vec A_j$ of dimension $\ge(2k+3)\log_2n$, at cost $1+O(n^{-3})$ per kill. Robustness holds for any subgroup (Lemma 1.1). This makes kills steerable.
2. **Proved: Prop 1.3.** In a global stabilizer frame $Q$, the defect-free ("compatible") kills of $s_j$ have X-parts exactly $R^+_Q(s_j)$, the $Q$-radical. So a compatible kill exists only for pieces that are already $Q$-tame, which 10 Thm 1.4 pays for anyway.
3. **Proved: preservation table (question 1).**
   - Dimension and coverage are preserved (08).
   - Gluing to a global stabilizer phase is preserved with $Q$-rank drift $\le2$ per step (Lemma 2.1; the $+2$ is attained).
   - Arbitrary-$\Phi$ gluing, private fractions and Kraft sums are **not** preserved (Example 2.3: a fold turns two private, $\Phi$-glued parallel pieces into a common-support pair of full relative rank).
   - All damage sits on cross-collisions $A_l\cap(A_{l'}+a)$. There the relative form is $\beta_{\omega_l}+\beta_{\omega_{l'}}$, independent of $g$ (Lemma 2.2).
   - A collision-free step preserves support pattern, privacy and gluing at the fold (Lemma 2.4). Restrictions then preserve gluing but not privacy or Kraft.
4. **Proved: Thm 3.2 (global-frame hybrid).** At every constant $\delta$ with $\delta^2(1-\eta)^{-k}<1$: low terms ($\le T$), plus $\le W\le\eta n/(k+1)$ arbitrary terms, plus terms with $d-\rho_Q\ge T+2\log_2M+(k+4)W+O(1)$ for one global stabilizer phase $Q$, force $M\ge(1-\delta^2(1-\eta)^{-k}-o(1))\binom{n-(k+1)W}k/\binom T{\le k}$. That is $n^{2+k\epsilon}$ at $T=n^{1-2/k-\epsilon}$. This contains 08 Thm 4.3 and the $Q$-glued part of 10 Cor 3.4.
5. **Proved: Thm 3.3 (transverse-kill hybrid).** The same conclusion for *any* unimodular gluing phase $\Phi$: an affinely glued web of dimension $\ge T+g_0+kW$, plus low terms, plus $\le W$ arbitrary terms each having $\ge(2k+3)\log_2n+2\log_2M+(k+3)W+O(1)$ directions outside every pairwise sum $\vec A_l+\vec A_{l'}$ of web directions. This contains 10 Cor 3.4 without private pieces.
6. **Proved: Prop 2.5 (transport).** When $\vec A_j\subseteq\vec A_l+\vec A_{l'}$, which is generic in near-duplicate webs, every kill of $j$ creates a direct $l$–$l'$ edge with relative form $(\beta_l+\beta_j)+(\beta_j+\beta_{l'})$ of rank $\le\rho_1+\rho_2+2q$. Verified with equality on referee 15's sliding-window cycle. **Sketch:** frustrated cycles are shortened, not cut; removing one costs about $\lambda/\rho$ kills, with no control over new frustration elsewhere.
7. **Proved: Prop 4.1 and Example 4.3 (question 2).**
   - A counterexample has $\ge cN/D(d_w)$ wild pieces. So the engine's linear budget can remove all of them only if the wild dimension is $\gtrsim n^{1-1/k}$ ($n^{2/3}$ at $k=3$, $n^{4/5}$ at $k=5$).
   - Frustration (R2) can require $\omega(n)$ kills: disjoint translates of the sliding-window cycle.
   - (R3) can make all $M$ pieces wild. There is no $O(n)$ bound on wildness from structure alone.

**Does the hybrid close the problem?** **No, for any $k$.** It closes the "few ($\le\eta n/(k+1)$), fat (dimension $\gtrsim n^{1-1/k}$) wild pieces" case, under the margin (Thm 3.2) or transversality (Thm 3.3) hypothesis.

**Best exponent.** Unconditionally, nothing new (linear, 08). On the new classes, $\beta=2+k\epsilon$ at $k=3,5$, at constant $\delta$.

**What remains (precise; §5).**
- Heavy wild pieces of dimension in $[n^{1-2/k-\epsilon},\,n^{1-1/k}]$. Automatically there are $\gg n$ of them.
- Or heavy wild pieces **embedded** in a glued web: transverse excess $O(\log n)+O(W)$, i.e. near-duplicates of web pieces, whose disagreement is quadratic holonomy (R2) or many small overlaps (R3).
- Plus the window (R1).
- The engine cannot touch these: kills transport phase disagreement to neighbours (Prop 2.5).

**Next step.**
- The missing tool is a *one-shot* charge per embedded wild piece of $O(n^{k-2-\epsilon'}F)$; $O(F)$ is more than enough. That is 10's "wild block at $O(F)$".
- Prop 2.5 suggests the form it should take: a charge on the forms $\beta_{\omega}$. Kills leave the relative forms of the surviving pairs invariant, so any successful potential should be a function of the intersection pattern and of $\{\beta_{\omega_l}\}$ that is monotone under vertex deletion.
- Concretely, try to bound the capture of a web by $\sum_l(\text{fidelity})\times(1+\#\{\text{pairs }l,l'\text{ with incompatible forms}\})$ via the multi-class Gershgorin (10 Thm 5.3), cutting along incompatible pairs instead of along pieces.

**Needs from other routes.**
- **Referee 16 on 08:** Lemma 2.1(iii), 2.2 and Lemma 4.1 are used as black boxes. Lemma 1.1/1.4 here re-prove the averaging for subgroups, so only the target computation and Lemma 2.3 are needed from 08.
- **Referee for this file:**
  - Lemma 2.1, especially the Case A $\pm i$ subcase and the claim that restriction never raises the rank of the radical codimension;
  - Lemma 2.4(2);
  - the random-$Z$ step and invariants (I1)–(I2) in Thm 3.3.
- **02 (zoo):** an explicit sub-$n^{2+\epsilon}$ family with many embedded wild pieces covering a constant fraction of $\Lambda_3$, even non-capturing, to calibrate the proposed form-based potential.


