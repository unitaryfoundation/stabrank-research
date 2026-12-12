# S46463 (FF): the Friedrichs gap of a sum, and windows that are conditioned one at a time

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of stabilizer states.
- Date: 2026-12-09, agent E, run 153.
- Ids reserved: S47820-S47859. These lie above main, above PR 226 (S47740-S47779) and above PR 227 (S47780-S47819).
- Why: two floors are now known, and each pays a price.
  - The multi-scale floor ([[S47660]], and S47740 in PR 226) needs no conditioning, but consecutive windows of support dimensions must be about $\sqrt{k\log k}$ apart. That gap comes from the peak bound.
  - The conditioned floor (S47780, PR 227, not on main) needs no gaps, but it needs the whole list to be well conditioned.
- Method:
  1. A general lemma on the Friedrichs gap of a sum. If $A\subseteq W$, $V_1\subseteq W$, and every $b\in V_2$ has $\|P_Wb\|^2\le\theta\|b\|^2$, then $\mu(A,V_1+V_2)\ge\mu(A,V_1)(1-\theta)/16$.
  2. Apply it window by window, with $W$ the sum of coordinate subspaces on $K_r$ together with the supports of the lower windows. The bound for $V_2$ is the Gram and pointwise Cauchy–Schwarz bound, with $K_r$ enlarged to these supports.
- Target: FF for lists whose windows are conditioned one at a time, with gaps of only $\log_2(k/\lambda)+O(1)$ and up to $\delta n/5$ windows.
- Goal link (exploratory): FF gives mixed LOWCAP ([[S46465]]) through [[S46464]]. The lemma is a reusable tool for gaps of sums of stabilizer spans, which SPLIT ([[S43460]]) also needs.
- S47780 is not on main, so I restate its two-line coefficient bound in the proof and cite it only in prose.

## Log

- Run 153: claimed.
- Run 153: proved S47820 and S47821 (`README.md#02-proof-sum-gap`).
  - S47820: if $A,V_1\subseteq W$ and $V_2$ is $\theta$-far from $W$, then $\mu(A,V_1+V_2)\ge\mu(A,V_1)(1-\theta)/16$.
  - S47821: windows of minimal support dimension $m(u)$, each conditioned on its own with floor $\lambda_i$, are glued by S47820. $W$ is the coordinate subspace of $K_r$ enlarged by the lower supports, each in its own minimal basis. Gaps of $\log_2(k^2/\lambda_i)+5$ suffice, and the loss is $2^{-4.5}$ per window. A fresh referee is checking both.
- Referee (`referees.md#03-referee-s47820-s47821`):
  - S47820 is Wrong as stated, in a degenerate case only: $\theta<0$ with $V_2=0$. Deprecated, superseded by S47822 (with $0\le\theta<1$). S47822 is refereed on the same proof, with a line saying where $\theta\ge0$ is used.
  - S47821 is Correct with minor fixes: $A_\sigma$ defined, $f_0$ convention, $\epsilon_i$ for $i\ge2$, cosmetic. It now uses S47822, and is refereed.
  - Novelty: the referee found no other card with either result. The attempts file is written.

# 02-proof-sum-gap

### Proofs of S47822 (the gap of a sum; S47820 as first stated) and S47821 (windows conditioned one at a time) (run 153)

*Correction after the referee.* The lemma needs $0\le\theta<1$. S47820 stated only $\theta<1$, which fails when $V_2=0$ and $\theta<0$ (for example $A=W=V_1=V_2=0$ and $\theta=-100$). S47822 states the lemma with $0\le\theta<1$, and the proof below is the proof of S47822.

$\mu$ is as in [[S46461]]: for subspaces $A,B$ put $B'=B\ominus(A\cap B)$; then $\mu(A,B)=\min\{\|P_{A^\perp}b\|^2:b\in B',\|b\|=1\}$, with $\mu=1$ if $B'=0$.

#### S47822. The Friedrichs gap of a sum

**Lemma.** Let $A\subseteq W$ and $V_1\subseteq W$ be subspaces of a finite-dimensional Hilbert space, and let $V_2$ be a subspace with $\|P_Wb\|^2\le\theta\|b\|^2$ for all $b\in V_2$, where $0\le\theta<1$. Then $\mu(A,V_1+V_2)\ge\frac1{16}\mu(A,V_1)(1-\theta)$.

*Proof.* Put $s=\sqrt{\mu(A,V_1)}\le1$ and $V=V_1+V_2$.
- *Decomposition.* $V_2\cap W=0$, because $\theta<1$. So every $a\in V$ has a unique decomposition $a=a_1+a_2$ with $a_i\in V_i$.
- *Setup.* Fix $a\in V\ominus(A\cap V)$ with $\|a\|=1$, and put $t=\|a_2\|$.
- *Bound 1.* $W^\perp\subseteq A^\perp$ and $P_{W^\perp}a_1=0$. Hence
$$\|P_{A^\perp}a\|\ge\|P_{W^\perp}a\|=\|P_{W^\perp}a_2\|\ge\sqrt{1-\theta}\,t .$$
- *Bound 2.* Write $a_1=p+q$ with $p\in A\cap V_1$ and $q\in V_1\ominus(A\cap V_1)$.
  - $P_{A^\perp}p=0$, so $\|P_{A^\perp}a_1\|=\|P_{A^\perp}q\|\ge s\|q\|$.
  - $p\in A\cap V$ and $a\perp A\cap V$, so $0=\langle p,a\rangle=\|p\|^2+\langle p,q\rangle+\langle p,a_2\rangle=\|p\|^2+\langle p,a_2\rangle$. Hence $\|p\|\le t$.
  - So $1=\|a\|\le\|p\|+\|q\|+t\le\|q\|+2t$, and
$$\|P_{A^\perp}a\|\ge\|P_{A^\perp}a_1\|-\|a_2\|\ge s(1-2t)-t .$$
- *Cases.* If $t\ge s/4$, Bound 1 gives $\|P_{A^\perp}a\|\ge\frac s4\sqrt{1-\theta}$. If $t<s/4$, Bound 2 gives $\|P_{A^\perp}a\|\ge s-\frac{s^2}2-\frac s4\ge\frac s4\ge\frac s4\sqrt{1-\theta}$. The last step uses $\theta\ge0$.
- *Conclusion.* In both cases $\|P_{A^\perp}a\|^2\ge\frac{s^2}{16}(1-\theta)$. $\square$

*Remark.* The lemma needs no basis and no determinant, so it is not the product-of-distances bound [[S46466]](1). It turns any "far from $W$" estimate for $V_2$ into a floor for the sum, whatever the conditioning of $V_1$.

#### Two tools for S47821

Notation: $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ are as in [[S46460]] ($0\le r<n/6$). For $\sigma\in\{X,Y,Z\}$ and $R\subseteq\mathbb F_2^n$, $C_\sigma(R)=\mathrm{span}\{|x\rangle_\sigma:x\in R\}$, so that $H^\sigma_r=C_\sigma(K_r)$. For a stabilizer state $u$, $A_\sigma(u)$ and $\ell_\sigma(u)$ are as in [[S47620]].

**(T1) Three bases with arbitrary sets.** Let $W=\sum_\sigma C_\sigma(R_\sigma)$ and $\epsilon=\max_{\sigma\ne\tau}\sqrt{|R_\sigma||R_\tau|}\,2^{-n/2}<\frac12$. Then $\|P_Wa\|^2\le\frac1{1-2\epsilon}\sum_\sigma\|P_{C_\sigma(R_\sigma)}a\|^2$.

*Proof.*
- The three Pauli product bases are mutually unbiased. So $P_{C_\sigma(R)}P_{C_\tau(R')}$ has entries of modulus $2^{-n/2}$ on $R\times R'$, and its norm is at most its Frobenius norm $\sqrt{|R||R'|}\,2^{-n/2}\le\epsilon$.
- Write $P_Wa=\sum_\sigma w_\sigma$ with $w_\sigma\in C_\sigma(R_\sigma)$. Then $\|P_Wa\|^2\ge\sum\|w_\sigma\|^2-\epsilon\sum_{\sigma\ne\tau}\|w_\sigma\|\|w_\tau\|\ge(1-2\epsilon)\sum\|w_\sigma\|^2$.
- Also $\|P_Wa\|^2=\sum_\sigma\langle P_{C_\sigma(R_\sigma)}a,w_\sigma\rangle\le(\sum\|P_{C_\sigma(R_\sigma)}a\|^2)^{1/2}(\sum\|w_\sigma\|^2)^{1/2}$.
- Combining the two gives the claim. $\square$

This is Step 2 of the proof of [[S47581]] with general sets in place of $K_r$.

**(T2) Coefficient bound (NORM-BASED).** Let $u_1,\dots,u_N$ be unit stabilizer states whose Gram matrix has least eigenvalue $\lambda>0$, and let $R\subseteq\mathbb F_2^n$. Then every $b\in\mathrm{span}\{u_i\}$ satisfies
$$\|P_{C_\sigma(R)}b\|^2\le\frac{\|b\|^2}\lambda\sum_i|R\cap A_\sigma(u_i)|\,2^{-\ell_\sigma(u_i)} .$$

*Proof.*
- Write $b=\sum\beta_iu_i$; then $\|\beta\|^2\le\|b\|^2/\lambda$.
- The amplitudes satisfy $|\langle x|_\sigma u_i\rangle|=2^{-\ell_\sigma(u_i)/2}\mathbf 1[x\in A_\sigma(u_i)]$. Cauchy–Schwarz at each $x\in R$ gives $|\langle x|_\sigma b\rangle|^2\le\|\beta\|^2\sum_{i:x\in A_\sigma(u_i)}2^{-\ell_\sigma(u_i)}$.
- Sum over $x\in R$. $\square$

This is the argument of S47780 (pull request 227, not yet on main), with $R$ in place of $K_r$.

#### S47821. Windows conditioned one at a time

**Setting.**
- For a stabilizer state $u$, let $m(u)=\min_\sigma\ell_\sigma(u)$ and let $\sigma(u)$ be a basis attaining the minimum.
- A list of $k$ stabilizer states is split into groups $G_1,\dots,G_p$ with $m(u)\in[M_i,L_i]$ for $u\in G_i$, where $2r\le M_1\le L_1<M_2\le\dots\le L_p$.
- Group $G_i$ has $N_i$ states, and its Gram matrix has least eigenvalue $\lambda_i>0$. The whole list need not be independent.
- Put $V_{\le i}=\mathrm{span}(G_1\cup\dots\cup G_i)$ and $f_r(\ell)=\ell(1-h(r/\ell))$, with the convention $f_0(\ell)=\ell$. Here $A_\sigma(u)$ is the support flat of $u$ in the $\sigma$-eigenbasis, of dimension $\ell_\sigma(u)$, as defined in the Statement of [[S47660]].
- The conditions $\epsilon_i<\frac12$ below are for $i\ge2$.
- For $i\ge2$, put $\epsilon_i=(|K_r|+k2^{L_{i-1}})2^{-n/2}$ and
$$\theta_i=\frac{3N_i\big(2\cdot2^{-f_r(M_i)}+k\,2^{L_{i-1}-M_i}\big)}{\lambda_i(1-2\epsilon_i)} .$$
- Put $\theta_1=6N_12^{-f_r(M_1)}/(\lambda_1(1-2\epsilon_0))$.

**Theorem.** If $\epsilon_0<\frac12$, and $\epsilon_i<\frac12$ and $\theta_i<1$ for every $i$, then
$$\mu(U_r,V_{\le p})\ge16^{-(p-1)}\prod_{i=1}^p(1-\theta_i).$$

*Proof.*
- *Support fractions.* By the Lemma in the proof of [[S47620]], $|K_r\cap A|\le2V(\ell,r)\le2\cdot2^{\ell h(r/\ell)}$ for a flat $A$ of dimension $\ell\ge2r$.
- *Monotonicity.* $f_r$ is nondecreasing on $[2r,\infty)$: with $p=r/\ell$, $f_r'(\ell)=1+\log_2(1-p)\ge0$. So a state $u\in G_i$, which has every $\ell_\sigma(u)\ge M_i$, has $|K_r\cap A_\sigma(u)|2^{-\ell_\sigma(u)}\le2\cdot2^{-f_r(M_i)}$.
- *Base.* Take $R_\sigma=K_r$ in (T1) and (T2). Every $b\in V_{\le1}$ has $\|P_{U_r}b\|^2\le\theta_1\|b\|^2$. So $U_r\cap V_{\le1}=0$ and $\mu(U_r,V_{\le1})\ge1-\theta_1$.
- *Step $i\ge2$: the enlarged sets.* Let $R^{(i)}_\sigma=K_r\cup\bigcup\{A_\sigma(u):u\in G_{<i},\sigma(u)=\sigma\}$ and $W_i=\sum_\sigma C_\sigma(R^{(i)}_\sigma)$.
  - $U_r\subseteq W_i$.
  - Each $u\in G_{<i}$ lies in $C_{\sigma(u)}(A_{\sigma(u)}(u))$, so $V_{<i}\subseteq W_i$.
  - $|R^{(i)}_\sigma|\le|K_r|+k2^{L_{i-1}}$, so the $\epsilon$ of (T1) is at most $\epsilon_i$.
- *Step $i\ge2$: the far bound.* For $u\in G_i$, every $\ell_\sigma(u)\ge M_i$. Each lower state $u'$ counted in $R^{(i)}_\sigma$ has $|A_\sigma(u')|=2^{m(u')}\le2^{L_{i-1}}$. So
$$|R^{(i)}_\sigma\cap A_\sigma(u)|\,2^{-\ell_\sigma(u)}\le2\cdot2^{-f_r(M_i)}+k\,2^{L_{i-1}-M_i}.$$
  By (T1) and (T2), every $b\in\mathrm{span}\,G_i$ has $\|P_{W_i}b\|^2\le\theta_i\|b\|^2$.
- *Step $i\ge2$: induction.* S47822 (with $0\le\theta_i<1$) with $A=U_r$, $W=W_i$, $V_1=V_{<i}$ and $V_2=\mathrm{span}\,G_i$ gives $\mu(U_r,V_{\le i})\ge\frac1{16}\mu(U_r,V_{<i})(1-\theta_i)$. Induct on $i$. $\square$

**Corollary (an FF scale).** Fix $r=\lfloor n/30\rfloor$, and let $k=2^{o(n)}$ and $\lambda_i\ge2^{-o(n)}$. Suppose that:
- $M_1\ge n/10$;
- $M_i\ge L_{i-1}+\log_2(k^2/\lambda_i)+5$ for $i\ge2$;
- $L_{p-1}\le n/2-\log_2k-3$.

Then $\mu(U_r,V_{\le p})\ge2^{-4.5p}$ for $n\ge n_0$, where $n_0$ depends only on the $o(n)$ terms. So FF's floor $2^{-\delta n}$ holds whenever $p\le\delta n/4.5$.

*Proof.*
- $|K_r|\le2^{h(1/30)n+1}$ with $h(1/30)=0.2108\ldots$, and $k2^{L_{p-1}}\le2^{n/2-3}$. So $\epsilon_0,\epsilon_i\le2^{1-0.289n}+\frac18\le\frac14$ for large $n$.
- $f_r(M_i)\ge f_r(n/10)\ge0.1n(1-h(\frac13))=0.00817n$, since $f_r(\ell)$ decreases in $r$ and $r\le n/30$.
- $3N_ik2^{L_{i-1}-M_i}/\lambda_i\le3k^2\cdot2^{-5}k^{-2}=\frac3{32}$, and $6N_i2^{-f_r(M_i)}/\lambda_i\le2^{-0.00817n+o(n)}$.
- So every $\theta_i\le2(\frac3{32}+o(1))\le\frac14$, and the bound is at least $16^{-(p-1)}(\frac34)^p\ge2^{-4.5p}$. $\square$

**Comparison.**
- The peak-bound multi-scale floors ([[S47660]], and S47740 in PR 226) need no conditioning, but they need gaps of about $\Lambda_P(k)+\log_2k$, which is of order $\sqrt{k\log k}$.
- The conditioned floor S47780 needs no gaps, but it needs the whole list to be well conditioned.
- Here each window is conditioned on its own, and the gaps are $\log_2(k^2/\lambda_i)+5$, logarithmic when $\lambda_i\ge k^{-O(1)}$. Ill-conditioning across windows costs nothing.

**Not covered.**
- Windows that are themselves ill-conditioned.
- Two states of one window whose minimal bases differ are fine. But a window must lie in a band $[M_i,L_i]$ whose gap to the next window is logarithmic, so dense profiles of mutually ill-conditioned states are still open.
- Dimensions below $2r$.
