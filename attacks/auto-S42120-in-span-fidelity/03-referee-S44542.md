# Referee report on S44542

Fresh-context referee, 2026-12-03. Checked: the `## Statement` of S44542 against the Statements of [[S43822]] (IN-SPAN), [[S44540]] (IN-FID) and [[S0001]], and the proof in `01-in-span-fidelity.md`, section "Theorem 4" (definitions from "Setting").

## Statement checked

If IN-SPAN holds with constants $(A,C)$, then every unit vector $u$ in a span $W$ of $k$ unit stabilizer states has $|\langle s|u\rangle|^2\ge A^{-1}k^{-C-1}$ for some unit stabilizer state $s\in W$, i.e. IN-FID holds with constants $(A,C+1)$.

## Step-by-step check

1. **Quantifiers of IN-SPAN versus IN-FID.** IN-FID quantifies over lists $\phi_1,\dots,\phi_k$ of unit stabilizer states, which may be linearly dependent and may repeat a state (or a ray). IN-SPAN quantifies over subspaces $V$ "spanned by $k$ stabilizer states". The span $W$ of the IN-FID list is such a $V$ with the same $k$: the list itself spans it. If one insists that the $k$ states in IN-SPAN be distinct, $W$ is spanned by $k''\le k$ distinct states and IN-SPAN gives $\lambda\ge A^{-1}k''^{-C}\ge A^{-1}k^{-C}$, using $C\ge0$. Either reading gives the bound with the list's $k$. Dependence of the list is harmless: IN-SPAN supplies a basis of $W$, of size $d=\dim W\le k$, not a sub-list. OK.
2. **The basis.** $b_1,\dots,b_d$ are unit stabilizer states lying in $W$, a basis of $W$, with Gram matrix $G_{ij}=\langle b_i|b_j\rangle$ and $\lambda=\lambda_{\min}(G)\ge A^{-1}k^{-C}>0$. So $G$ is Hermitian positive definite. OK.
3. **Normalisation.** For unit $u\in W$ write $u=\sum_jc_jb_j$ (unique). Then $\|u\|^2=\sum_{i,j}\bar c_ic_j\langle b_i|b_j\rangle=c^*Gc=1$. OK.
4. **Overlaps.** $g_i=\langle b_i|u\rangle=\sum_jG_{ij}c_j=(Gc)_i$, so $\|g\|^2=c^*G^*Gc=c^*G^2c$ since $G=G^*$. OK.
5. **Matrix inequality.** $G-\lambda I\succeq0$ by definition of $\lambda$. $G^{1/2}$ is Hermitian and commutes with $G$, so $G^2-\lambda G=G^{1/2}(G-\lambda I)G^{1/2}$, a congruence of a PSD matrix, hence PSD. Then $c^*G^2c\ge\lambda\,c^*Gc=\lambda$. (Equivalently, in the eigenbasis of $G$ with eigenvalues $\mu_j\ge\lambda$, $\sum\mu_j^2|\hat c_j|^2\ge\lambda\sum\mu_j|\hat c_j|^2$.) OK.
6. **Pigeonhole.** $\max_i|g_i|^2\ge\|g\|^2/d\ge\lambda/d$. With $d\le k$ and $\lambda\ge A^{-1}k^{-C}$: $\max_i|g_i|^2\ge A^{-1}k^{-C}/k=A^{-1}k^{-C-1}$. OK.
7. **Witness.** The maximising $b_i$ is a unit stabilizer state lying in $W$, as IN-FID requires. OK.
8. **Constants.** IN-FID requires $A\ge1$ and $C+1\ge0$; both hold since $A\ge1$, $C\ge0$. The degree loss of exactly one comes only from $d\le k$ in step 6. OK.
9. **Edge cases.** $k=1$: $W$ is a line, $u$ is a phase times $\phi_1$, fidelity $1$; the argument gives $\lambda=1$, $d=1$, also fine. Since IN-SPAN and IN-FID both quantify over every $n\ge1$, the uniformity in $n$ carries over. OK.

The Description's remark (with [[S44541]](2) this gives $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$, the degree of [[S43823]]) is consistent: S44541(2) applied with constants $(A,C+1)$. It is not part of the Statement.

## Required fixes

None.

## Optional fixes

- One clause in the Statement or the proof noting that the IN-FID list may be dependent or contain repeated states, and that IN-SPAN is applied to its span with the same $k$ (step 1), would pre-empt the obvious quantifier question.
- The proof could note that $\lambda/d$ is the sharper bound actually proved, $A^{-1}k^{-C}/\dim W$.

Verdict: Correct
