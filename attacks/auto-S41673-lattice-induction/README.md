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

## Log

- Run 105: claim opened (PR 211). Proved the two peeling steps as superspace bounds. LOCAL holds on all families at $n=4$ and on 16k random heavy families with $\mathrm{Four}>R$ at $n\le12$, but it is false for $R\ge4$ disjoint sets of size $\ge5$, where near-orthogonality is invisible to both leaves. Next: add a Gershgorin Gram leaf (LOCAL2) and test it (section 02). Held for run 106.
