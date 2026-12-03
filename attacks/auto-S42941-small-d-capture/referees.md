# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s43901

## 02 Referee report on S43901

Card: [[S43901]], `ledger/cards/S43901-reduction-SYN-C-implies-capture-exponent-at-most-C.md`.
Proof: `attacks/auto-S42941-small-d-capture/README.md#01-syndrome-split`, Lemmas 1-2, Theorem 3.
Referee: fresh-context agent, 2026-12-03. Judged: the `## Statement` only.

### Summary

All three parts of the Statement are correct and the proof proves them. The frame bound, the hull bound and the split bound each hold as written. The induction on $d$ closes, with the constant $A_0$ finite by [[S42942]](1), and [[S42942]](4) removes the constant. Part (2) applies IN-SPAN with $k=d$. Part (3) is part (1) at $C=16$, because the certificate list of [[S43900]] is the list of the card with $C=16$. Nothing below is a gap. The optional fixes only make implicit steps explicit.

Sources read: the card; the proof file; [[S0040]], [[S42940]], [[S42941]] (statement in its dossier), [[S42942]], [[S43822]], [[S43900]], [[S4550]], [[S4554]]. The dossier `ledger/dossiers/dossier-S43901.md` does not exist in this worktree: it has not been built yet. I used the dossiers of [[S42941]], [[S43822]] and [[S43900]] in its place.

### Checks

1. **Projectors $P_\sigma$.** $-I\notin A$ forces every element of $A$ to be Hermitian, since a Pauli with phase $\pm i$ squares to $-I$. So each $a_j^2=I$ and $\frac12(I+\sigma_ja_j)$ is a projector. The factors commute, so $P_\sigma$ is a projector. Summing over $\sigma$ factor by factor gives $\sum_\sigma P_\sigma=\prod_j I=I$. If $\sigma\ne\tau$ differ at $j$, then $P_\sigma P_\tau$ contains $\frac12(I+a_j)\cdot\frac12(I-a_j)=0$. The generators may be dependent. Then some $P_\sigma=0$ (for example $a_3=a_1a_2$ and $\sigma=(1,1,-1)$), which is harmless: that $P_\sigma W=0$ adds $0^C=0$. Correct.
2. **Lemma 1(1), images are stabilizer spans.** Put $g_j=-\sigma_ja_j$, so that $\frac12(I+\sigma_ja_j)=Q_{g_j}$ in the notation of [[S4554]]. If $P_\sigma\ne0$, [[S4554]](1) gives $P_\sigma=cU\Pi$ with $U$ Clifford and $\Pi$ a code projector. For a stabilizer state $s$, $\Pi s$ is $0$ or a multiple of a stabilizer state (Pauli measurement rule), and $U$ keeps stabilizer states. By linearity $P_\sigma W$ is spanned by the nonzero $P_\sigma s_i$. Correct.
3. **Lemma 1(2),(3), orthogonal sum containing $W$.** $P_\sigma W\subseteq\mathrm{range}\,P_\sigma$, the ranges are pairwise orthogonal, and $w=\sum_\sigma P_\sigma w$. With $U=\bigoplus_\sigma P_\sigma W\supseteq W$ we get $P_W\preceq P_U=\sum_\sigma P_{P_\sigma W}$, hence $\|P_Wu\|^2=\langle u,P_Wu\rangle\le\sum_\sigma\|P_{P_\sigma W}u\|^2$. Correct.
4. **Frame inequality (Lemma 2(a)).** With $S:\mathbb C^B\to\mathcal H$, $Se_b=b$, we have $G_B=S^*S$ and $\mathrm{range}\,SS^*=\mathrm{range}\,S=W$. $SS^*$ and $S^*S$ share their nonzero eigenvalues, so $SS^*|_W\succeq\lambda^+I_W$ and $\|S^*w\|^2\ge\lambda^+\|w\|^2$ on $W$. For $w=P_Wv$ and $b\in W$, $\langle b,P_Wv\rangle=\langle P_Wb,v\rangle=\langle b,v\rangle$. So $\lambda^+\|P_Wv\|^2\le\sum_b|\langle b,v\rangle|^2$. Repeated or dependent entries of $B$ are allowed, since only $\lambda^+$ enters. Correct.
5. **Fidelity bound $F^n$.** For a unit stabilizer state $b$, $|b\rangle\langle b|=P_{H_b}$ with $|H_b|=2^n$ and $-I\notin H_b$. [[S4550]] at $\ell=n$, $\phi=T$, gives $|\langle b,v\rangle|^2\le\cos^{2n}(\pi/8)=F^n$. So $\|P_Wv\|^2\le|B|F^n/\lambda^+\le d^CF^n$ under (a). Correct.
6. **Hull bound (Lemma 2(b)).** A stabilizer code of dimension $2^D$ is the joint $+1$ space of a signed abelian group $H$ with $-I\notin H$ and $|H|=2^{n-D}$, so $P_{\mathcal C}=P_H$ in the notation of [[S4550]]. Then $\|P_Wv\|^2\le\|P_Hv\|^2\le F^{n-D}=\xi^DF^n\le d^CF^n$. The edge case $D=n$ ($H$ trivial) gives the bound $1$, which is still right. Correct.
7. **Base of the induction.** $A_0=\max(1,\max_{d<d_0}f^*(d))$ is finite because $f^*(d)\le2^{12\sqrt{d\log_2(2d)}}$ by [[S42942]](1). If $d_0\le1$, the inner maximum is empty and $A_0=1$. Correct.
8. **Inductive step, types (a) and (b).** $d^CF^n\le A_0d^CF^n$ because $A_0\ge1$. Correct.
9. **Inductive step, type (c).** The induction is strong induction: assume $f^*(x)\le A_0x^C$ for all $1\le x<d$. Each $P_\sigma W$ is an $n$-qubit stabilizer span of dimension $x_\sigma<d$, so by the definition of $f^*$ (a supremum over $n$ and spans) $\|P_{P_\sigma W}v\|^2\le f^*(x_\sigma)F^n$ when $x_\sigma\ge1$.
   - Case $x_\sigma=0$: the term is $0$, and $0^C=0$ since $C\ge1$, so the bound $A_0x_\sigma^CF^n$ still holds.
   - Case $1\le x_\sigma<d_0$: $f^*(x_\sigma)\le A_0\le A_0x_\sigma^C$ by the choice of $A_0$ and $x_\sigma\ge1$.
   - Case $d_0\le x_\sigma<d$: the induction hypothesis.

   Summing over the finitely many $\sigma$ and using Lemma 1(3): $\|P_Wv\|^2\le A_0F^n\sum_\sigma x_\sigma^C\le A_0d^CF^n$. The hypotheses $\dim P_\sigma W<d$ for every $\sigma$ are what make the recursion well founded. Correct.
10. **Supremum.** SYN_C covers every $W$ of dimension $d\ge d_0$ on every $n$, so $f^*(d)\le A_0d^C$ for all $d\ge1$, uniformly in $n$. Correct.
11. **Removing the constant.** [[S42942]](4) with $A=A_0>0$ and the real $C$ gives $f^*(d)\le d^C$ for every $d\ge1$. This is part (1). Correct.
12. **Part (2).** Let $W$ have dimension $d$ and be spanned by stabilizer states. A basis can be extracted from any spanning set, so $W$ is spanned by $k=d$ stabilizer states. IN-SPAN ([[S43822]]) with $k=d$ gives a basis $B\subseteq W$ of $d$ unit stabilizer states with $\lambda_{\min}(G_B)\ge A^{-1}d^{-C'}$. $G_B$ is invertible, so $\lambda^+=\lambda_{\min}$ and $|B|/\lambda^+\le Ad^{C'+1}$. This is at most $d^C$ iff $d^{C-C'-1}\ge A$, which holds for $d\ge d_0=\lceil A^{1/(C-C'-1)}\rceil$, using $C-C'-1>0$. Also $C>C'+1\ge1$, so the standing hypothesis $C\ge1$ holds. Correct.
13. **Part (3).** Items (a), (b), (c) of [[S43900]] coincide word for word with the card's (a), (b), (c) at $C=16$, with the same quantifiers ($d_0$, any $n$). So [[S43900]] is SYN_16, and part (1) gives $f^*(d)\le d^{16}$, which is [[S42941]] with $A=1$. Correct.
14. **Side remarks (not in the Statement).** Remark 1 of the proof file: $\ker(P_+|_W)=W\cap E_-(g)$, so $x_+=d-\dim(W\cap E_-)$, and two-sided intersections of size $\alpha d$ with $\alpha=1-2^{-1/C}$ give $x_\pm\le2^{-1/C}d$ and $x_+^C+x_-^C\le d^C$. At $C=16$, $\alpha\approx0.0424$. Correct.

### Optional fixes

None of these touches the Statement.

1. In the proof of (1), say "strong induction" and spell out the case $1\le x_\sigma<d_0$, where the bound uses $A_0\le A_0x_\sigma^C$.
2. In Notation, note that $-I\notin A$ makes every element Hermitian, so the $P_\sigma$ are projectors, and that dependent generators are allowed (some $P_\sigma$ then vanish).
3. In the proof of (2), say that IN-SPAN is applied with $k=d$, through a basis of $W$ extracted from a spanning set of stabilizer states.
4. Metadata only: part (2) is conditional on [[S43822]], which appears in `related` but not in `assumes`. The coordinator may want to note this in the Description, since `assumes`/`concludes` record only the S43900 to S42941 implication.

Verdict: Correct
