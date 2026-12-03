# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45661

## Referee report on S45661

Referee: fresh agent, 2026-12-03. Card `ledger/cards/S45661-a-Barnes-Wall-vector-of-norm-3-2-and-extent-18-5-forces-BWX-exponent-at-least-3.159.md`; proof in `README.md`, sections 01-floor and 02-theorem. No code was run.

### Summary of what was checked

Taken as given (Statement sections only): S45101 (the recursion $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2\}$, first bit first), S2301 ($\xi=\Lambda_S^2$, the squared least $\ell_1$ norm of a stabilizer decomposition), S42214 ($\xi(v_*)=\frac{12}5\|v_*\|^2$), S45100 (BWX). External: arXiv:1808.00128, Prop. 1, as quoted.

Each item below was redone by hand and agrees with the proof.

1. **Module property.** $i(a,a+\varphi c)/\sqrt2=(ia,ia+\varphi(ic))/\sqrt2$ with $ia,ic\in L_{n-1}$ by induction. Additive closure, which the proof uses without saying so, holds in the same way: $(a,a+\varphi c)+(a',a'+\varphi c')=(a+a',(a+a')+\varphi(c+c'))$. It is also part of "lattice" in S45101(1). So $L_n$ is a $\mathbb Z[i]$-module.
2. **Tensor lemma and ordering.** Index $b\otimes b'$ by $(x,y)$, $x$ the bits of $b$. Its first bit is the first bit of $x$. So the two halves of $b\otimes b'$ are $a\otimes b'/\sqrt2$ and $(a+\varphi c)\otimes b'/\sqrt2=(a\otimes b'+\varphi\,c\otimes b')/\sqrt2$. The induction on $n$ then closes. The base $n=0$ is the module property. The lemma also holds if "first bit" meant the last tensor factor (induct on $m$ instead). In any case, $b_*$ is symmetric under qubit permutations, so no convention issue can arise for the card.
3. **Lemma 2.**
   - $\sqrt2|0\rangle$: $a=2$, $a+\varphi c=2-(1+i)(1-i)=0$. Correct.
   - $|{+i}\rangle$: $a=1$, $a+\varphi c=1+(1+i)i=i$. Correct.
   - $|00\rangle$: halves $|0\rangle$ and $0$. So $a=\sqrt2|0\rangle\in L_1$ (item 1), and $c=-a/\varphi=-(1-i)|0\rangle/\sqrt2$.
   - That $c$ lies in $L_1$: $a'=-(1-i)$, $c'=-i$, and $a'+\varphi c'=-(1-i)-i(1+i)=-1+i+1-i=0$. Correct.
   - $\varphi|00\rangle$: by the module property, since $\varphi\in\mathbb Z[i]$.
4. **Split of $b_*$.** The entries of $|{+i}\rangle^{\otimes3}$ are $2^{-3/2}i^{|y|}$, and $\sqrt2\,\omega=\varphi$.
   - First half times $\sqrt2$: $u=i|{+i}\rangle^{\otimes2}-\varphi|00\rangle$.
   - Second half times $\sqrt2$: $w=i\cdot i|{+i}\rangle^{\otimes2}=-|{+i}\rangle^{\otimes2}$.
   - $u\in L_2$: $|{+i}\rangle^{\otimes2}\in L_2$ by Lemmas 1 and 2, then use the module property and $\varphi|00\rangle\in L_2$.
   - $w-u=-(1+i)|{+i}\rangle^{\otimes2}+\varphi|00\rangle$, so $(w-u)/\varphi=|00\rangle-|{+i}\rangle^{\otimes2}\in L_2$.
   - Hence $b_*=(u,u+\varphi c)/\sqrt2$ with $c=(w-u)/\varphi$, and $b_*\in L_3$. Correct.
   - Integrality check: $\sqrt8\,b_*$ has entries $-2-i$ at $y=000$ and $i^{|y|+1}$ elsewhere, all in $\mathbb Z[i]$. This is consistent with $2^{n/2}L_n\subseteq\mathbb Z[i]^{2^n}$, which follows from the recursion.
5. **Identity and norm.**
   - $\overline{v_*}=|000\rangle+\omega^{-3}|{+}{+}{+}\rangle$, since $|{+}\rangle$ is real.
   - $S|{+}\rangle=|{+i}\rangle$ and $S^{\otimes3}|000\rangle=|000\rangle$.
   - So $-\omega S^{\otimes3}\overline{v_*}=-\omega|000\rangle-\omega^{-2}|{+i}\rangle^{\otimes3}$, and $-\omega^{-2}=i$. This gives $b_*$. Correct.
   - Norm via $v_*$: $\|v_*\|^2=2+2\,\mathrm{Re}(e^{3\pi i/4})\,2^{-3/2}=2-\tfrac12$.
   - Norm directly: $\langle i|{+i}\rangle^{\otimes3},\omega|000\rangle\rangle=-i\omega\,2^{-3/2}=e^{-i\pi/4}2^{-3/2}$. So $\|b_*\|^2=2-2\cdot2^{-3/2}/\sqrt2=\tfrac32$. Both give $3/2$.
   - Consistent with S42214: $F(v_*)=\frac58=\frac5{12}\cdot\frac32$.
6. **Invariances of $\xi=\Lambda_S^2$.**
   - Clifford: $S^{\otimes3}$ maps the set of stabilizer states onto itself, so it maps decompositions to decompositions with the same $\ell_1$ norm, and so does its inverse.
   - Conjugation: $\overline{\sum c_j\phi_j}=\sum\bar c_j\overline{\phi_j}$ with $|\bar c_j|=|c_j|$. If $P\phi=\phi$ then $\overline P\,\overline\phi=\overline\phi$, and $\overline P=\pm P$ ($\overline Y=-Y$). So $\overline\phi$ is stabilized by a sign-twisted copy of the stabilizer group, which is still abelian and omits $-I$. The map is an involution, hence a bijection on stabilizer states.
   - Scaling: $\Lambda_S$ is a norm, so $\xi(\lambda v)=|\lambda|^2\xi(v)$.
   - Hence $\xi(b_*)=\xi(v_*)=\frac{12}5\cdot\frac32=\frac{18}5$. Correct.
7. **Multiplicativity, within hypotheses.**
   - Prop. 1 of arXiv:1808.00128, as quoted, concerns normalised states on at most three qubits each, with the same extent (squared least $\ell_1$ norm).
   - The factors here are copies of $b_*/\|b_*\|$, exactly three qubits each, placed in consecutive blocks, the ordering of Lemma 1.
   - Both sides are homogeneous of degree 2, and norms multiply. So $\xi(b_*^{\otimes m})=(18/5)^m$ follows, as the proof says ("scaling by $\|b_*\|^m$").
   - The use is within the hypotheses.
8. **Limit and number.**
   - BWX at $b=b_*^{\otimes m}\in L_{3m}$ gives $(18/5)^m\le A(3/2)^{mC}$, so $\log\frac{18}5\le\frac{\log A}m+C\log\frac32$.
   - Let $m\to\infty$. Since $\log\frac32>0$, $C\ge\log\frac{18}5/\log\frac32$.
   - $\ln3.6=\ln36-\ln10=3.583519-2.302585=1.280934$ and $\ln1.5=0.405465$, giving $3.15917$. The stated $3.1591\ldots$ is correct.
   - The old floor: $1+\log_2(12/5)=2.263$. Correct.
   - $2^{2.159}\approx4.466$ in Remark 3. Correct.

### Required fixes

None.

### Optional fixes

1. **Lemma 1.** Add one clause for additive closure. The $\mathbb Z[i]$-module claim needs it, and the proof of Lemma 3(1) uses it when it forms $u$ and $c$.
2. **Lemma 2, last line.** Say also that $a$ equals the first half times $\sqrt2$. The check as written mentions only the second half.
3. **Card Description: "best floor from $n\le3$".** This is broader than the evidence.
   - The computation covers single vectors of $L_3$ with $\|b\|^2\le2$. Remark 4's mean argument covers tensor products whose factors are themselves lattice vectors.
   - It does not cover vectors of $L_{3m}$ that are tensor products of non-lattice factors, such as a product divided by $\varphi$.
   - The ratio of such a product is $1+\log\prod_j e_j/\log\|b\|^2$, with $e_j$ the normalised extents. Shrinking the total norm while staying in the lattice would raise it.
   - The obvious candidate fails. $b_*^{\otimes2}/\varphi\notin L_6$, because $8\,b_*^{\otimes2}/\varphi$ has entries $\pm i^k/(1+i)\notin\mathbb Z[i]$, while $8L_6\subseteq\mathbb Z[i]^{64}$.
   - Suggested wording: "best among single vectors with $n\le3$, $\|b\|^2\le2$, and among tensor products of lattice vectors on at most three qubits each".
4. **Remark 4, "exactly the unit multiples of stabilizer states".** This rests on the computed shell counts together with S45101(1) and (3). Each stabilizer ray contributes exactly four lattice vectors, because two unit multiples $\alpha s,\beta s\in L_n$ with $\beta/\alpha\notin\{\pm1,\pm i\}$ give, after multiplying one by a power of $i$, a nonzero difference of norm below 1. Say that the statement is the counts plus this argument, so it is not read as proved.
5. **Remark 3.** Add the trivial bound $\xi\le2^n=8$ for three-qubit unit vectors, from the computational basis. It shows the window $(4.47,8]$ is not excluded, which the remark leaves implicit with "we know of none".
6. **Remark 2.** It relies on S45620 and PR 171, which are not on `main`. Mark it as conditional on that card's definition, or drop it until that card is merged.

Remarks 1 and 3 and the Log are otherwise stated with appropriate care: they are labelled as computation or as consequences through S45103, and are not part of the card's claim.

Correct
