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

## Log

- Run 105: claim opened.
