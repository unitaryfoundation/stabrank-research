# auto-S41673-lattice-induction

Agent E, run 105, claim S41673 (SA_T) on all spans of $\{0,+\}$ product words. Reserved ids S47180-S47219.

## 01 Claim

**Card.** [[S41673]] (Question SA_T): is $\mathrm{cap}_W(T^{\otimes n})=\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every stabilizer span $W$, with $F=\cos^2(\pi/8)$?

**Why this card.** SA_T gives CAP_16 ([[S42948]]) and then [[S41800]] through CAP_poly and TE ([[S42945]], [[S42943]]). The sector method proves SA_T on product spans only when each qubit carries one letter or one of five special pairs ([[S42043]], [[S42044]]). The pair $\{0,+\}$ is not one of them. The previous claim (PR 210, card S47140, not yet on `main`) found that $\{0,+\}$ spans are a projection problem on the Boolean lattice. It proved SA_T for tree families, with the tight constant $1+g(2)(R-1)$, and the numerics support SA_T for all $\{0,+\}$ families with large slack. This claim aims at all $\{0,+\}$ spans. That would be the first pair outside the sector method with SA_T proved, by a certificate that is not qubit-wise.

**Method.** Word $i$ is $0$ on $F_i\subseteq[n]$ and $+$ elsewhere. Write $c(\mathcal F)=\mathrm{cap}/F^n$. Split at a coordinate $q$: $\mathcal A$ is the sets without $q$, $\mathcal B$ the sets with $q$, $\mathcal B'=\{F\setminus q\}$ and $\mathcal U=\mathcal A\cup\mathcal B'$. Two superspace bounds hold, one for each basis of qubit $q$:
- $Z$: $W\subseteq|0\rangle\otimes W_{\mathcal U}\oplus|1\rangle\otimes W_{\mathcal A}$, so $c(\mathcal F)\le\theta\,(c(\mathcal U)+c(\mathcal A))$, with $\theta=2-\sqrt2$.
- $X$: $W\subseteq|{+}\rangle\otimes W_{\mathcal U}\oplus|{-}\rangle\otimes W_{\mathcal B'}$, so $c(\mathcal F)\le c(\mathcal U)+\kappa\,c(\mathcal B')$, with $\kappa=3-2\sqrt2$.

The Fourier bound $c(\mathcal F)\le\mathrm{Four}(\mathcal F)=\sum_{S\in\downarrow\mathcal F}\kappa^{|S|}$ holds always. Induct on $n$ with the hypothesis $c\le\min(|\cdot|,\mathrm{Four})$ on the subfamilies. SA_T on all $\{0,+\}$ spans then follows from a purely combinatorial condition.

**LOCAL.** Every family with $\mathrm{Four}(\mathcal F)>|\mathcal F|$ has a coordinate $q$ at which the $X$ bound or the $Z$ bound, with $\min(|\cdot|,\mathrm{Four}(\cdot))$ inserted for the subfamilies, is at most $|\mathcal F|$.

Plan: test LOCAL exhaustively at $n\le4$ and adversarially beyond, then prove it or a deeper variant (two-step lookahead, or the tree-family formula as a further leaf bound).

**Mechanism to the goals.** SA_T on a pair class outside the sector method's reach, by a lattice induction that lets the low-fidelity letter $0$ pay through the $Z$ step. Entangled spans, which the goal needs, are not touched; this is a step in the product-span programme of S41673.

## 02 The two steps, LOCAL tested, and its obstruction (run 105, notes)

**The steps are exact superspace bounds.** Word $F$ at qubit $q$ is $|0\rangle$ if $q\in F$ and $|{+}\rangle$ otherwise.
- $Z$ step. $|{+}\rangle\otimes\psi=\frac1{\sqrt2}(|0\rangle+|1\rangle)\otimes\psi$, so $W\subseteq|0\rangle\otimes W_{\mathcal U}\oplus|1\rangle\otimes W_{\mathcal A}$. Capture by a superspace is larger, and capture by an orthogonal sum adds. With $|\langle0|T\rangle|^2=|\langle1|T\rangle|^2=\frac12$ and $\frac1{2F}=\theta$, this gives $c(\mathcal F)\le\theta(c(\mathcal U)+c(\mathcal A))$.
- $X$ step. $|0\rangle\otimes\psi=\frac1{\sqrt2}(|{+}\rangle+|{-}\rangle)\otimes\psi$, so $W\subseteq|{+}\rangle\otimes W_{\mathcal U}\oplus|{-}\rangle\otimes W_{\mathcal B'}$. With $|\langle{+}|T\rangle|^2=F$ and $|\langle{-}|T\rangle|^2=1-F$, this gives $c(\mathcal F)\le c(\mathcal U)+\kappa\,c(\mathcal B')$.
- $\mathrm{Four}(\mathcal F)=\mathrm{Four}(\mathcal U)+\kappa\,\mathrm{Four}(\mathcal B')$ exactly, by splitting $\downarrow\mathcal F$ on $q$. So the Fourier bound is the all-$X$ recursion.

**Size form of the $Z$ step.** With sizes as leaves, $\theta(|\mathcal U|+|\mathcal A|)=\theta(2R-b-m)\le R$ iff $b+m\ge(1-\frac{\sqrt2}2)R\approx0.293R$, where $b$ counts the sets containing $q$ and $m=|\mathcal A\cap\mathcal B'|$. So a coordinate lying in about $30\%$ of the sets closes the induction at once.

**LOCAL tested** (`local_test.py`, scratchpad):
- exhaustive: all $65535$ families at $n=4$;
- random, biased to large sets (each coordinate in a set with probability $p\in[0.3,0.95]$): $n=5,6,8,10,12$ with $R\le12,12,10,8,6$, and $2193$ to $4058$ families with $\mathrm{Four}>R$ at each $n$.

No failure. A deeper version (the recursion with leaves $\min(|\cdot|,\mathrm{Four})$ at every node) was never needed.

**LOCAL is false at $n\ge20$.** Take $R\ge4$ pairwise disjoint sets of size $f\ge5$. Then $\mathrm{Four}(\mathcal F)=1+R((1+\kappa)^f-1)>R$, since $(1+\kappa)^5\approx2.21$. At any $q\in F_1$:
- $\min(|\mathcal U|,\mathrm{Four})=R$, $\min(|\mathcal A|,\mathrm{Four})=R-1$, and $\min(|\mathcal B'|,\mathrm{Four})=1$;
- the $X$ step gives $R+\kappa>R$;
- the $Z$ step gives $\theta(2R-1)>R$ iff $R>\theta/\kappa=1+\sqrt2$.

Recursing does not help: after $F_1$ is peeled to $\emptyset$, the family $\{\emptyset,F_2,\dots,F_R\}$ still has Fourier bound above its size. Yet the true value is tiny. $M_{ij}=2^{|F_i\cap F_j|}$ is $2^f$ on the diagonal and $1$ off it, so $c(\mathcal F)=(2\theta)^f\,R/(2^f-1+R)\approx R\theta^f$. Heavy disjoint words are nearly orthogonal, and neither leaf sees it.

**Fix: a Gram leaf.** For unit words $\psi_i$ with Gram matrix $G_{ij}=2^{-|F_i\triangle F_j|/2}$, $\mathrm{cap}\le\|t\|^2/\lambda_{\min}(G)$. By Gershgorin this gives
$$c(\mathcal F)\le\mathrm{Gram}(\mathcal F):=\frac{\sum_i\theta^{f_i}}{1-\max_i\sum_{j\ne i}2^{-|F_i\triangle F_j|/2}}\quad\text{when the denominator is positive.}$$
Next: LOCAL2, with leaves $\min(|\cdot|,\mathrm{Four},\mathrm{Gram})$. Test it on mixtures of the hard cases: disjoint heavy sets plus a down-set, plus chains, and an adversary at $n\le24$ using exact capture.

Run 106 found that Gershgorin is too weak (stars $\{F\}\cup\{F\setminus q:q\in F\}$ break it) and replaced it by the true smallest eigenvalue, which section 03 bounds for every family.

## 03 Smallest Gram eigenvalue of two-letter words, a known result reproved (run 106)

**Not new (found in run 107).** The theorem below is the two-letter case of [[S44460]] (refereed 2026-12-03). That card has the same exponent $\log_2(1/(1-r))$ for overlap $r\ge\frac12$, attained on subcubes, and it proves the scalar condition $(s^{-C}-1)((1-s)^{-C}-1)\ge(r/(1-r))^2$ by a convexity argument. The case $r\le\frac12$, with floor $1/k$, is [[S44660]]. The capture corollary also follows from S44460: its extent bound $\xi(v)\le k^{1+C}\|v\|^2$ and $|\langle v,T^{\otimes n}\rangle|^2\le\xi(v)F^n$ give the same $F^nk^{2.77}$. The card S47180 drafted from this section was therefore withdrawn before merge. The proof below is an independent one, via the splitting identity of Step 1 and Lemma 2. A fresh referee checked it as "Correct with minor remarks", and the remarks are applied. The referee file was removed with the card. What stays open is the same as before: SA_T on $\{0,+\}$ spans asks for exponent $1$, and $\|t\|^2/\lambda_{\min}$ cannot give it.

**Numerics first** (`cond_test.py`, scratchpad). With $s=2^{-1/2}$ and $\gamma(\mathcal F)=\log(1/\lambda_{\min}(G))/\log R$: exhaustive over all families at $n\le4$, and hill-climbing at $n=6,8,10,12$ with $R\le40$. The maximum of $\gamma$ is $\log_2(2+\sqrt2)\approx1.7716$, attained exactly on full subcubes ($R=2,4,8,16$). Every other family has $\gamma\le1.68$.

**Theorem.** Let $a,b$ be unit vectors with $|\langle a,b\rangle|=\sigma\in[\frac12,1)$, $p=1-\sigma$ and $g=\log_2(1/p)\ge1$. For $F\subseteq[n]$ let $\varphi_F=\bigotimes_{j\le n}(b\text{ if }j\in F\text{ else }a)$. For distinct $F_1,\dots,F_R$ and all $c\in\mathbb C^R$,
$$\Big\|\sum_ic_i\varphi_{F_i}\Big\|^2\ \ge\ R^{-g}\sum_i|c_i|^2 .$$
Equality is attained when $\{F_i\}=2^K$, $|K|=k$, $R=2^k$. For $a=|{+}\rangle$, $b=|0\rangle$: $\sigma=2^{-1/2}$ and $g=g_0=\log_2(2+\sqrt2)$.

**Step 0 (phase).** Replacing $b$ by $e^{i\phi}b$ multiplies $\varphi_F$ by $e^{i\phi|F|}$, which conjugates the Gram matrix by a diagonal unitary. So assume $\langle a,b\rangle=\sigma\ge0$.

**Step 1 (splitting identity).** For vectors $\alpha,\beta$ in one space, $\|a\otimes\alpha+b\otimes\beta\|^2=\|\alpha\|^2+\|\beta\|^2+2\sigma\,\mathrm{Re}\langle\alpha,\beta\rangle=p(\|\alpha\|^2+\|\beta\|^2)+\sigma\|\alpha+\beta\|^2$, since $p+\sigma=1$. Let $Q_n(c)=\|\sum_Fc(F)\varphi_F\|^2$ for finitely supported $c$ on $2^{[n]}$. Split at qubit $n$, written as the first tensor factor in the identity above (the order of factors does not change norms): $c_0(S)=c(S)$ and $c_1(S)=c(S\cup\{n\})$ for $S\subseteq[n-1]$. Then
$$Q_n(c)=p\,Q_{n-1}(c_0)+p\,Q_{n-1}(c_1)+\sigma\,Q_{n-1}(c_0+c_1).$$

**Step 2 (induction).** Let $h(x)=x^{-g}$. Claim: if $c$ is supported in a family of $R\ge1$ sets, then $Q_n(c)\ge h(R)\|c\|^2$. For $n=0$ we have $R\le1$ and $Q_0(c)=|c|^2$. For $n\ge1$, let $A=\{S:S\in\mathcal F\}$ and $B=\{S:S\cup\{n\}\in\mathcal F\}$, families in $2^{[n-1]}$, with $u=|A|$, $v=|B|$, $R=u+v$ and $w=|A\cup B|\in[\max(u,v),R]$.
- If $v=0$ then $c_1=0$ and $Q_n(c)=Q_{n-1}(c_0)$; likewise if $u=0$. The claim follows from the hypothesis, since then $u=R$.
- Otherwise, $c_0$ is supported in $A$, $c_1$ in $B$ and $c_0+c_1$ in $A\cup B$, so the hypothesis gives $Q_n(c)\ge p\,h(u)\|c_0\|^2+p\,h(v)\|c_1\|^2+\sigma h(w)\|c_0+c_1\|^2$. Expand pointwise over $S\subseteq[n-1]$. With $x=c_0(S)$ and $y=c_1(S)$, each $S$ contributes $p\,h(u)|x|^2+p\,h(v)|y|^2+\sigma h(w)|x+y|^2$, where $x=0$ off $A$ and $y=0$ off $B$. It suffices that this is at least $h(R)(|x|^2+|y|^2)$, that is, that the real symmetric matrix
$$M=\begin{pmatrix}p\,h(u)+\sigma h(w)-h(R)&\sigma h(w)\\ \sigma h(w)&p\,h(v)+\sigma h(w)-h(R)\end{pmatrix}$$
is positive semidefinite. A real PSD matrix is PSD on $\mathbb C^2$, and the points with $y=0$ or $x=0$ use only a diagonal entry. Lemma 1 proves $M\succeq0$.

**Lemma 1.** For $u,v>0$, $R=u+v$ and $w\in(0,R]$, $M\succeq0$.

*Proof.* A real symmetric $2\times2$ matrix is positive semidefinite iff both diagonal entries and the determinant are nonnegative. Since $p=2^{-g}$, $p\,h(u)=h(2u)$. Put $A'=h(2u)-h(R)$, $B'=h(2v)-h(R)$ and $T=\sigma h(w)$, so $M=\begin{pmatrix}A'+T&T\\T&B'+T\end{pmatrix}$. By convexity of $h$, $A'+B'=h(2u)+h(2v)-2h(\frac{2u+2v}2)\ge0$. Then $\det M=A'B'+T(A'+B')$ and both diagonal entries are nondecreasing in $T$. Since $w\le R$, $T\ge T_0=\sigma h(R)$, so it suffices to take $T=T_0$. By homogeneity ($h(\lambda x)=\lambda^{-g}h(x)$), scale to $R=1$, $u=t$, $v=1-t$ with $t\in(0,1)$. Then $A'+T_0=p\,t^{-g}-1+\sigma=p(t^{-g}-1)\ge0$, likewise $B'+T_0=p((1-t)^{-g}-1)\ge0$, and
$$\det M=p^2(t^{-g}-1)((1-t)^{-g}-1)-\sigma^2\ \ge\ p^2(2^g-1)^2-\sigma^2=(1-p)^2-\sigma^2=0$$
by Lemma 2, using $p\,2^g=1$. $\square$

**Lemma 2.** For $g\ge1$ and $t\in(0,1)$, $(t^{-g}-1)((1-t)^{-g}-1)\ge(2^g-1)^2$.

*Proof.* Let $m(t)=t-t^{g+1}$, positive on $(0,1)$. Then $\frac{d}{dt}\ln(t^{-g}-1)=-g/m(t)$. With $\Phi(t)=\ln(t^{-g}-1)+\ln((1-t)^{-g}-1)$, which is symmetric about $\frac12$, we get $\Phi'(t)=g\,(1/m(1-t)-1/m(t))$. So $\Phi'\le0$ on $(0,\frac12]$ iff $D(t)=m(1-t)-m(t)\ge0$ there. Now $D(t)=1-2t-(1-t)^{g+1}+t^{g+1}$, with $D(0)=D(\frac12)=0$ and $D''(t)=g(g+1)\big(t^{g-1}-(1-t)^{g-1}\big)\le0$ on $[0,\frac12]$ because $g\ge1$. A concave function vanishing at both ends of an interval is nonnegative on it. So $\Phi$ decreases on $(0,\frac12]$, and by symmetry its minimum is $\Phi(\frac12)=2\ln(2^g-1)$. $\square$

**Equality.** For $\{F_i\}=2^K$, $G$ is $\big(\begin{smallmatrix}1&\sigma\\\sigma&1\end{smallmatrix}\big)^{\otimes K}$ after Step 0, so $\lambda_{\min}=(1-\sigma)^k=p^k=R^{-g}$. The same holds for translated subcubes $\{L\cup S:S\subseteq K\}$ with $L\cap K=\emptyset$, since the factors outside $K$ are common to all words. Where the proof uses $\sigma\ge\frac12$: only as $g\ge1$, for the sign of $D''$ in Lemma 2. For $g<1$ Lemma 2 is false (the product tends to $0$ as $t\to0$). Whether item 1 fails for $\sigma<\frac12$ is not settled.

**Corollary (capture).** For $W$ spanned by the $\{0,+\}$ words $\psi_{F_i}$ of S47140, $|\langle\psi_F,T^{\otimes n}\rangle|^2=F^n\theta^{|F|}$ (since $|\langle0|T\rangle|^2=\frac12=F\theta$ and $|\langle{+}|T\rangle|^2=F$). By item 1, $G$ is invertible, since the $F_i$ are distinct. With $t_i=\langle\psi_{F_i},T^{\otimes n}\rangle$, $\mathrm{cap}_W=t^*G^{-1}t\le\|t\|^2/\lambda_{\min}(G)$, so
$$\mathrm{cap}_W(T^{\otimes n})\le F^n\,R^{g_0}\sum_i\theta^{|F_i|}\le F^n R^{1+g_0},\qquad1+g_0=\log_2(4+2\sqrt2)\approx2.77 .$$

**What this gives and does not give.** It is a polynomial capture bound, CAP with exponent $2.77$, on every $\{0,+\}$ span, with no hypothesis on the family. It is not SA_T, which asks for exponent $1$. Through [[S41671]] it shows that approximating $T^{\otimes n}$ to fidelity $1-\delta^2$ inside a $\{0,+\}$ span needs $R\ge((1-\delta^2)F^{-n})^{1/2.77}$ words. The conditioning bound uses no property of $T$; the loss is in $\|t\|^2/\lambda_{\min}$, which ignores how $t$ sits relative to the bad eigenvectors. On a subcube the true capture is $F^nR^{\log_2\xi}$ with $\log_2\xi\approx0.23$, while the corollary gives $F^nR^{1.77}(1+\theta)^k$.

## Log

- Run 105: claim opened (PR 211). Proved the two peeling steps as superspace bounds. LOCAL holds on all families at $n=4$ and on 16k random heavy families with $\mathrm{Four}>R$ at $n\le12$, but it is false for $R\ge4$ disjoint sets of size $\ge5$, where near-orthogonality is invisible to both leaves. Next: add a Gershgorin Gram leaf (LOCAL2) and test it (section 02). Held for run 106.
- Run 106: Gershgorin fails on disjoint stars. Tested the true smallest Gram eigenvalue instead: the exponent $\log(1/\lambda_{\min})/\log R$ peaks at $\log_2(2+\sqrt2)$ on subcubes. Proved it for all two-letter word families with overlap $\sigma\ge\frac12$ by a one-qubit splitting identity and a scalar lemma (section 03). Corollary: CAP with exponent $2.77$ on all $\{0,+\}$ spans. A fresh referee returned "Correct with minor remarks", and the remarks are applied.
- Run 107: the theorem of section 03 is the two-letter case of S44460, and the corollary follows from S44460's extent bound. I missed this because I did not search the `conditioning` tag before carding. Card S47180 is withdrawn and ids S47180-S47219 are released. Closed as attempts: no new card, two methods stalled, one reproof.
