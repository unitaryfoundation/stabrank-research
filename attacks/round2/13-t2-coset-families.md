# Route 2 follow-up: the $t=2$ coset-family question is answered negatively (pairing intersection)

Written 6 Sept 2026, answering the Remark after Proposition 3.2 of `02-affine-supports.md`. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Script: `scripts/search_t2_cosets.py`.

## (i) The question

$n = 2m$. $M = \{(u,u): u\in\mathbb F_2^m\}$ the pairing subspace; its cosets are $\{(u,u+w)\}$, $w\in\mathbb F_2^m$, and on the $w$-th coset
$$\phi_w(u) := e\big(P(u,u+w)\big) = \omega^{\lvert w\rvert}\,i^{\lvert u*\bar w\rvert},\qquad \bar w := w+\mathbf 1,$$
a single quadratic phase (Bravyi–Gosset). A *$t=2$ coset-family decomposition* is $e(P) = G_1+G_2$ with $G_i$ constant times a quadratic phase on each coset of $L_i := M\oplus\{(0,w): w\in W_i\}$, where $W_1\oplus W_2 = \mathbb F_2^m$; it has $2^{\dim W_2}+2^{\dim W_1}$ terms, and with $\dim W_1 = \dim W_2 = m/2$ it would give $\chi(\lvert T\rangle^{\otimes n})\le 2^{n/4+1}$, far below QPG's $2^{0.396n}$. Write $\psi_{w_2}$ for the phase of $G_1$ on the $L_1$-coset indexed by $w_2\in W_2$ (coordinates $(u,w_1)$, $w_1\in W_1$), and $\rho_{w_1}$ for the phase of $G_2$ on the $L_2$-coset indexed by $w_1$ (coordinates $(u,w_2)$).

## (ii) Result

**Theorem 1. Proved.** If $e(P) = G_1+G_2$ is a $t=2$ coset-family decomposition with $L_1\cap L_2 = M$ the pairing subspace, then $\dim W_1\le 1$ and $\dim W_2\le 1$. Hence no such decomposition exists for $n\ge 6$, and for every $n$ such decompositions have at least $2^{m-1}+2$ terms, no better than Bravyi–Gosset. The $2^{n/4+1}$ construction does not exist.

The obstruction is explicit: the degree-4 monomials $u_ju_k\,(w_1)_j(w_1)_k$ in the $\tfrac12$-digit of $\log\psi_{w_2}$, coming from the second binary digit of $\lvert u*\bar w\rvert$, cannot be cancelled by anything, and they vanish identically on $W_1$ only if all $2\times 2$ minors of every pair of vectors of $W_1$ vanish.

## (iii) Proof

**Lemma 2 (linearly dependent full-support stabilizer triples). Proved.** Let $\phi,\psi,\rho$ be full-support stabilizer amplitudes on $\mathbb F_2^m$ (quadratic phases) with $\phi = c\psi+d\rho$, $c,d\ne 0$, and $\phi\not\propto\psi$. Then there are a linear form $\ell\in(\mathbb F_2^m)^*$ and distinct $a,a'\in\{1,2,3\}$ with
$$\psi\propto\phi\cdot e\big(\tfrac{a}{4}\iota(\ell)\big),\qquad \rho\propto\phi\cdot e\big(\tfrac{a'}{4}\iota(\ell)\big),$$
where $\iota$ is the $\{0,1\}$-lift. (So the three states are three of the four "$\ell$-rotations" $\phi\cdot i^{b\,\iota(\ell)}$, $b\in\mathbb Z_4$, which span a $2$-dimensional space.)

*Proof.* Multiply by $\overline{e(Q_\psi)}$: $e(Q_\phi-Q_\psi) = c+d\,e(Q_\rho-Q_\psi)$. The left side is unimodular, so $e(R)$, $R := Q_\rho-Q_\psi$, takes at most two values (a circle of radius $\lvert d\rvert$ about $c$ meets the unit circle in at most two points unless $c = 0$, which gives $\phi\propto\rho$). A two-valued nonclassical quadratic is $r_0+\delta\mathbf 1_S$ with $\delta\in\{\tfrac14,\tfrac12,\tfrac34\}$; for $\delta = \pm\tfrac14$ the function $\tfrac14\iota(\mathbf 1_S)$ has degree $\deg\mathbf 1_S+1\le 2$, so $\mathbf 1_S$ is affine and $R = r_0+\tfrac a4\iota(\ell)$; for $\delta = \tfrac12$, $R = r_0+\tfrac12 q$ with $q$ a classical quadratic. In the latter case $R' := Q_\phi-Q_\psi$ is two-valued with the same level sets $\{q = 0\},\{q = 1\}$, hence $R' = r_0'+\tfrac12 q$ (or $q$ is affine, which is the former case), so $\phi\propto\rho$: trivial. In the former case $R'$ has level sets $\{\ell = 0\},\{\ell = 1\}$, so $R' = r_0'+\tfrac{a'}{4}\iota(\ell)$ with $a'\ne 0$ (else $\phi\propto\psi$) and $a'\ne a$ (else $\phi\propto\rho$). $\square$

**Step 1 (each $M$-coset).** For each $w = w_1+w_2$: $\phi_w = c_{w_2}\psi_{w_2}\rvert_w+d_{w_1}\rho_{w_1}\rvert_w$. Restrictions of quadratic phases on the $L_i$-cosets to $M$-cosets are full-support quadratic phases on $\mathbb F_2^m$. By Lemma 2 (and trivially in the degenerate cases $c_{w_2} = 0$, $d_{w_1} = 0$, or a proportionality), for every $w$ there are $\alpha_w,\beta_w\in\mathbb Z_4$ and $\ell_w\in\mathbb F_2^m$ with
$$\psi_{w_2}\rvert_w\ \propto\ \phi_w\,e\big(\tfrac{\alpha_w}{4}\iota(\langle\ell_w,u\rangle)\big),\qquad \rho_{w_1}\rvert_w\ \propto\ \phi_w\,e\big(\tfrac{\beta_w}{4}\iota(\langle\ell_w,u\rangle)\big),$$
whenever the corresponding coefficient is nonzero ($\alpha_w = 0$ or $\beta_w = 0$ allowed for proportional restrictions).

**Step 2 (gluing along $W_1$).** Fix $w_2$ with $c_{w_2}\ne 0$. On $C_{w_2}\cong\mathbb F_2^m\times W_1$, $\psi_{w_2}(u,w_1) = e(\Psi(u,w_1))$ with
$$\Psi(u,w_1) = \kappa(w_1)+\frac{\lvert w\rvert}{8}+\frac14\lvert u*\bar w\rvert+\frac{\alpha_w}{4}\iota\big(\langle\ell_w,u\rangle\big),\qquad w = w_1+w_2,$$
for some function $\kappa$ of $w_1$ alone (the proportionality constants), and $\Psi$ must be a nonclassical polynomial of degree $\le 2$ in $(u,w_1)$. Terms depending on $w_1$ alone are irrelevant ($\kappa$ is free). Expand the $u$-dependent part in binary digits: by Lucas, $\frac14 N = \frac14\iota(N\bmod 2)+\frac12\binom N2$, so
$$\frac14\lvert u*\bar w\rvert = \frac14\iota\big(\langle u,\bar w\rangle\big)+\frac12 e_2(u*\bar w),\qquad e_2(z) := \sum_{j<k}z_jz_k \bmod 2 .$$
A function into $\tfrac14\mathbb Z/\mathbb Z$ is uniquely $\tfrac14\iota(g_1)+\tfrac12 g_0$ with Boolean $g_1,g_0$ (digits), and it has degree $\le 2$ iff $\deg g_1\le 1$ and $\deg g_0\le 2$. Adding $\tfrac14$-digits produces a carry: $\tfrac14\iota(a)+\tfrac14\iota(b) = \tfrac14\iota(a\oplus b)+\tfrac12ab$. With $\lambda_w := [\alpha_w\text{ odd}]\cdot\ell_w$ the digits of the $u$-part of $\Psi$ are
$$g_1 = \langle u,\ \bar w+\lambda_w\rangle,\qquad g_0 = e_2(u*\bar w)\ \oplus\ \langle u,\bar w\rangle\langle u,\lambda_w\rangle\ \oplus\ [\alpha_w\in\{2,3\}]\,\langle u,\ell_w\rangle .$$
*$\tfrac14$-digit.* $\deg g_1\le 1$ in $(u,w_1)$ forces the bilinear part of $\langle u,w_1+\lambda_{w_1+w_2}\rangle$ to vanish, i.e. $\lambda_{w_1+w_2} = w_1+\lambda'_{w_2}$ for all $w_1\in W_1$ (this already shows $\alpha_w$ is odd for all but at most one $w_1$ per coset).
*$\tfrac12$-digit.* Write $w_1 = \sum_iy_iv^{(i)}$ in a basis of $W_1$. The multilinear polynomial $g_0$ in $(u,y)$ contains, from $e_2(u*\bar w) = \sum_{j<k}u_ju_k(\bar w_{2,j}+(w_1)_j)(\bar w_{2,k}+(w_1)_k)$, the degree-4 monomials $u_ju_ky_iy_{i'}$ ($i<i'$) with coefficient $v^{(i)}_jv^{(i')}_k+v^{(i')}_jv^{(i)}_k$. The carry term $\langle u,\bar w\rangle\langle u,w_1+\lambda'\rangle$ contributes, after multilinear reduction, $\langle u,w_1\rangle^2 = \langle u,w_1\rangle$ plus terms with at most one $u$ times one $w_1$ times constants, i.e. nothing of the form $u_ju_ky_iy_{i'}$; the last term has a single $u$-factor. So $\deg g_0\le 2$ forces $v^{(i)}_jv^{(i')}_k = v^{(i')}_jv^{(i)}_k$ for all $j\ne k$, $i\ne i'$: every pair of vectors of $W_1$ has all $2\times 2$ minors zero, hence is linearly dependent over $\mathbb F_2$, hence $\dim W_1\le 1$.

**Step 3.** By the symmetric argument for $\rho_{w_1}$ on $D_{w_1}\cong\mathbb F_2^m\times W_2$ (some $d_{w_1}\ne 0$, since otherwise $e(P) = G_1$ would be a single quadratic phase on cosets of dimension $>n/2$, impossible by Theorem 2.1 unless $W_1 = 0$), $\dim W_2\le 1$. Therefore $m = \dim W_1+\dim W_2\le 2$. $\square$

## (iv) Numerical check

`scripts/search_t2_cosets.py` enumerates, for each $L_i$-coset, all quadratic phases whose restrictions to the $M$-cosets inside it are $\ell$-rotations of $\phi_w$ (overlap $2^{-1/2}$ or $1$, as Lemma 2 requires), and then solves the linear system over all candidate tuples. Results: $n = 4$ ($m = 2$, all six choices of complementary lines $W_1,W_2$): $16$ or $32$ candidates per coset, exhaustive linear solves over all $65536$ to $262144$ tuples, **no solution** (so even the $m = 2$ case allowed by Theorem 1 does not occur). $n = 6$ ($m = 3$, $\dim W_1 = 1$, $\dim W_2 = 2$, all orbit representatives): the $L_2$-cosets (which carry $\dim W_2 = 2$) admit **no candidate phase at all**, exactly as Step 2 predicts; for $W_1 = \langle 111\rangle$ neither do the $L_1$-cosets. Total: no $t = 2$ decomposition with pairing intersection for $n\in\{4,6\}$, consistent with Theorem 1.

## (v) What remains

- **General $M$.** The count $2^{n/4+1}$ only needs $\operatorname{fr}(a+M)\le 2$ on every coset with $\dim M\ge n/2-O(1)$, not $M$ pairing; Theorem 1 covers the pairing case only. The variant $M = P_{n-2}\oplus\langle e_j\rangle$ (pairing on $n-2$ coordinates, one free coordinate, $\operatorname{fr} = 2$) reduces to the same computation on the pairing part and is excluded for $n\ge 8$ by the same argument (**Sketch**). A classification of all $M$ with $\operatorname{fr}(a+M)\le 2$ would finish the $t=2$ question; the mechanism (uncancellable degree-4 monomials from the second digit of $\lvert u*\bar w\rvert$) is expected to persist.
- **Larger $t$.** Proposition 3.2 gives $t\,2^{(n/2-28.9t)/t}$; for $t = 3$ the count $3\cdot 2^{n/6}$ would beat QPG even more. Lemma 2 generalises (a dependent $(t+1)$-tuple of full-support phases on an $M$-coset), but the digit computation would involve $t$ rotation directions per coset and has not been done.
- **Consequence for Lemma T.** The negative answer removes the one concrete candidate for a decomposition in which cancellation, rather than support structure, does the work at scale $2^{n/4}$; consistent with QPG's $2^{0.396n}$ remaining the record.

## (vi) Verdict

**The $t=2$ coset-family decomposition with pairing intersection does not exist for $n\ge 6$ (Theorem 1).** The remark in `02-affine-supports.md` §3 is settled negatively in the case it was formulated for; the general-$M$ case is open but expected to fail for the same reason.
