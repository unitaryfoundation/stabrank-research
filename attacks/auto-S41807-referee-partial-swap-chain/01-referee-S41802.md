# Referee report: S41802

## Card and statement summary

S41802 (lemma, "A sparse price sum for partial swaps lower-bounds every character projector"). Four sites on the unit circle: inputs $A_{in}=(u,v)$, $B_{in}=(-u,v)$, outputs $A_{out}=(-u,-v)$, $B_{out}=(u,-v)$, with $v=\sqrt{1-u^2}$, $W=2(u+v)$, $\lambda=2(1-v)/(u+v)$. For $H$ acting by partial swaps $S_h$ and a character $\sigma$, $\Pi_\sigma=|H|^{-1}\sum_h\sigma(h)S_h$. Claim: if $E=\sum_{h\ne0}2^{-\lambda|h|}<1$ then $\Pi_\sigma\ne0$ and $P(\Pi_\sigma)\ge4k+W\log_2(1-E)$, with $|h|$ the expanded (elementary-swap) weight when coordinates control groups.

## What I read

- `ledger/cards/S41802-partial-swap-character-projector-price.md` (Statement, Description).
- `ledger/cards/S41801-compatible-planar-raw-tensor-prices.md` (the only card in `uses`; literature card, OAI26 Theorem 1.1, taken as given).
- The definition of a spectral point in `ledger/objects/object-S41561.md` (S41801 rests on S41561): monotone under restriction, $\phi(0)=0$, $\phi(1)=1$, additive on $\oplus$, multiplicative on $\otimes$, both taken party by party.
- `attacks/round65-exponent/exponent-proof.md`, preamble (lines 1-12) and section "S41802" (lines 13-43).

## Step-by-step check

1. **Sites and $W$.** The four points $(\pm u,\pm v)$ are the vertices of a rectangle with sides $2u,2v$; the semiperimeter of its hull is $2u+2v=W$. Use $S$ = these four sites; by S41801, $P(T)=W\log_2F_S(T)$ for nonzero $T$ on these sites, with $F_S$ a spectral point. Verified.

2. **Operators as four-leg tensors.** The identification $X\mapsto\sum X_{ij}|i\rangle|j\rangle$ (outputs, inputs) is linear, so the operator identity $I=|H|\Pi_\sigma-\sum_{h\ne0}\sigma(h)S_h$ (the $h=0$ term of $\sum_h\sigma(h)S_h$ is $I$, as $\sigma(0)=1$) holds as an identity of tensors on the same four sites with local dimension $2^k$. All $S_h$ and $\sigma(h)$ are real, so no conjugation issue arises. Verified. $h\mapsto S_h$ is a representation ($S_hS_{h'}=S_{h+h'}$ since the elementary swaps commute and square to $I$), so $\Pi_\sigma$ is indeed the isotypic projector; this is not needed for the inequality.

3. **Price of $I$.** For one qubit pair, $I$ is the tensor product of the wire $A_{in}$-$A_{out}$ and the wire $B_{in}$-$B_{out}$, each an EPR tensor $|00\rangle+|11\rangle$ between antipodes, length $2$. By S41801 a binary wire has price equal to its length, and $F_S$ is multiplicative on the party-wise tensor product, so prices add: $P(I)=2k\cdot2=4k$. Verified.

4. **Price of $S_h$.** A swapped pair $j$ is the wires $A_{in,j}$-$B_{out,j}$ from $(u,v)$ to $(u,-v)$ and $B_{in,j}$-$A_{out,j}$ from $(-u,v)$ to $(-u,-v)$, each of length $2v$. Hence $P(S_h)=4k-4(1-v)|h|$ with $|h|$ the number of elementary swaps, also in the grouped case (each group of $b_i$ disjoint pairs contributes $b_i$ swapped pairs). Then $F_S(S_h)/F_S(I)=2^{(P(S_h)-P(I))/W}=2^{-4(1-v)|h|/(2(u+v))}=2^{-\lambda|h|}$. Verified, constant included.

5. **Subadditivity and scalars.** $A+B$ is the image of $A\oplus B$ under the party-wise map $x\oplus y\mapsto x+y$, so monotonicity plus additivity give $F_S(A+B)\le F_S(A)+F_S(B)$; iterate over the finitely many summands. For $c\ne0$, $cT$ and $T$ are restrictions of each other, so $F_S(cT)=F_S(T)$. Hence
$F_S(I)\le F_S(|H|\Pi_\sigma)+\sum_{h\ne0}F_S(\sigma(h)S_h)=F_S(\Pi_\sigma)+E\,F_S(I)$, where the first term is $F_S(\Pi_\sigma)$ also when $\Pi_\sigma=0$ (both sides $0$, as $\phi(0)=0$). Verified.

6. **Nonvanishing.** $F_S(I)=2^{4k/W}>0$ and $E<1$ give $F_S(\Pi_\sigma)\ge(1-E)F_S(I)>0$; since $F_S(0)=0$, $\Pi_\sigma\ne0$. Verified.

7. **Price bound.** $\Pi_\sigma\ne0$, so $P(\Pi_\sigma)$ is defined and $P(\Pi_\sigma)=W\log_2F_S(\Pi_\sigma)\ge W\log_2F_S(I)+W\log_2(1-E)=4k+W\log_2(1-E)$. This is exactly the Statement, for every character $\sigma$ (no choice of $\sigma$ is used). Verified.

8. **Hypotheses of S41801.** All tensors are nonzero complex tensors on a finite planar site set of positive diameter; only the wire-price clause, the formula $P=W(S)\log_2F_S$ and the spectral-point axioms of S41561 are used. Within hypotheses.

## Issues

- (minor) The proof note states (2) with "equation (1) implies" and leaves the subadditivity chain of step 5 implicit; the chain is in the card's Description and the note's S41801 paragraph, and it is correct.
- (minor) The Statement writes $H\le\mathbb F_2^k$ and then allows a coordinate to control several swaps; in the grouped case $H\le\mathbb F_2^L$ with $\sum_ib_i=k$. The last sentence of the Statement makes the meaning clear, and the proof covers both readings.
- (minor) The Bell-basis paragraph and the choice "$K\le2^{2k-r}$" in the proof section serve later cards (S41804 onward) and are not used for S41802. The nonemptiness remark there is consistent with step 6.

## Verdict

Every essential step checked; constants $W$ and $\lambda$ and the bound are exact.

Verdict: Correct
