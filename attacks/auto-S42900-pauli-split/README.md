# Claim: orthogonal Pauli splitting for the capture of T powers (S42900)

Agent C, 2026-12-02 (run 19). Card ids reserved: S43500 to S43539 (PR 113 holds S43460-S43499).

## Card and link to the goals

S42900 (CAP$_\gamma$, live; refereed chain S42901 to S41800) asks for $\gamma<\frac12$ and $C$ with
$\log_2f^*(d)\le Cd^\gamma$, where $f^*(d)=\sup_n\sup_W\mathrm{cap}_W(T^{\otimes n})/F^n$ over
$d$-dimensional stabilizer spans $W$, $F=\cos^2(\pi/8)$, $\xi=1/F$. Known: $f^*(2)=2$ (S41819),
$\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ (S2305(1)), and EXT$_\gamma$ implies CAP$_\gamma$ (S42902).
No attempt is recorded on S42900.

## Why capture, not extent

Capture is exactly additive over orthogonal sums: if $W\subseteq V_+\oplus V_-$ with
$V_+\perp V_-$, then $\mathrm{cap}_W\le\mathrm{cap}_{V_+}+\mathrm{cap}_{V_-}$. For a signed Pauli
$P$ with projectors $\Pi_\pm$, $W\subseteq\Pi_+W\oplus\Pi_-W$, and each $\Pi_\pm W$ is again a
stabilizer span. The extent recursions lose a factor 2 per level (S2301, S40761); a split of the
capture loses nothing. And the T-specific factor appears at the leaves: for $P=Z_1$,
$\Pi_+T^{\otimes n}=2^{-1/2}|0\rangle\otimes T^{\otimes(n-1)}$, so the $+$ side is measured
against $\frac12F^{n-1}=\frac\xi2F^n$, a gain of $\xi/2<1$.

## Method

1. Split lemma: $\mathrm{cap}_W(\psi)\le\sum_\sigma\mathrm{cap}_{\Pi_\sigma W}(\Pi_\sigma\psi)$
   over the sign patterns of a commuting Pauli set, with
   $\sum_\sigma\dim\Pi_\sigma W\le\sum_i2^{q-r_i}$.
2. Leaf values for $\psi=T^{\otimes n}$: the stabilizer fidelity of $\Pi_\sigma T^{\otimes n}$ for
   $Z$-type and $\{X,Y\}$-type groups (single-qubit gains $\xi/2$ and $1$).
3. Recursion: which spans close at $\log_2f\le Cd^\gamma$ ($\gamma<\frac12$), and the exact class
   left over (expected: spans with no heavy Pauli, as in the extent attempts on S39565).
4. Before each card: search the capture and T-state object indexes.

## Log

- 2026-12-02: claim opened (PR 114).
- 2026-12-02 (run 19): `#01-split-lemma` proves the split lemma and the single-qubit leaf
  factors. Single-qubit splits alone cannot even reprove $f^*(2)\le2$ (the pair
  $|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k}$ never shrinks), so the next step combines the
  splits with the product dictionary bound S41670 and the fidelity gap of S41819.

# 01-split-lemma

Notation as in S42900: $\psi=T^{\otimes n}$, $F=\cos^2\frac\pi8$, $\xi=1/F=4-2\sqrt2$,
$\mathrm{cap}_V(\phi)=\|P_V\phi\|^2$. For a signed Hermitian Pauli $P$, $\Pi_\pm=\frac12(I\pm P)$.

**Lemma 1 (split).** For every subspace $W$, every vector $\phi$ and every $P$,
$\mathrm{cap}_W(\phi)\le\mathrm{cap}_{\Pi_+W}(\phi)+\mathrm{cap}_{\Pi_-W}(\phi)$. If
$W=\mathrm{span}(s_1,\dots,s_d)$ with stabilizer states $s_i$, then each $\Pi_\pm W$ is spanned by
the nonzero $\Pi_\pm s_i$, which are multiples of stabilizer states, and
$\dim\Pi_\pm W\le d_\pm:=\#\{i:\Pi_\pm s_i\ne0\}$. Here $d_++d_-=d+b$, with $b$ the number of
$s_i$ that are not eigenvectors of $P$.

*Proof.* $w=\Pi_+w+\Pi_-w$, so $W\subseteq\Pi_+W\oplus\Pi_-W$, and the two summands are
orthogonal, so the projector onto their sum is $P_{\Pi_+W}+P_{\Pi_-W}$; capture is monotone in
the subspace. If $\pm P\in G_i$ (the stabilizer group of $s_i$), $\Pi_\pm s_i\in\{0,s_i\}$.
Otherwise $P$ anticommutes with some $g\in G_i$, so $\|\Pi_\pm s_i\|^2=\frac12$ and
$\sqrt2\,\Pi_\pm s_i$ is the stabilizer state of $\langle\pm P,\{h\in G_i:hP=Ph\}\rangle$. $\square$

No factor is lost: the extent recursions pay a factor 2 per split (S2301, S40761).

**Lemma 2 (single-qubit leaves).** Let $P=\sigma_j$ be a one-qubit Pauli on qubit $j$ with
eigenvectors $e_\pm$. Then $\Pi_\pm W=e_\pm\otimes W'_\pm$ with $W'_\pm$ an $(n-1)$-qubit
stabilizer span of dimension at most $d_\pm$, $\Pi_\pm\psi=\langle e_\pm|T\rangle\,e_\pm\otimes
T^{\otimes(n-1)}$, and
$$\frac{\mathrm{cap}_W(\psi)}{F^n}\le\begin{cases}f^*(d_+)+(\xi-1)f^*(d_-),&\sigma\in\{X,Y\}\ (e_+\in\{|+\rangle,|{+i}\rangle\}),\\[2pt]\frac\xi2\big(f^*(d_+)+f^*(d_-)\big),&\sigma=Z.\end{cases}$$

*Proof.* $(\langle e_\pm|\otimes I)s_i$ is a multiple of a stabilizer state or $0$. Then
$\mathrm{cap}_{\Pi_\pm W}(\psi)=|\langle e_\pm|T\rangle|^2\,\mathrm{cap}_{W'_\pm}(T^{\otimes(n-1)})
\le|\langle e_\pm|T\rangle|^2f^*(d_\pm)F^{n-1}$. The weights are
$|\langle+|T\rangle|^2=|\langle{+i}|T\rangle|^2=F$, $|\langle-|T\rangle|^2=|\langle{-i}|T\rangle|^2
=1-F$ and $|\langle0|T\rangle|^2=|\langle1|T\rangle|^2=\frac12$; divide by $F^n$ and use
$(1-F)/F=\xi-1$, $1/(2F)=\xi/2$. $\square$

Numerics: $\xi-1=0.1716$, $\xi/2=0.5858$. A $Z$ split gains when both sides are smaller than
$d$; an $X$ or $Y$ split is free on the $+$ side.

**Remark 3 (what single-qubit splits cannot do).** Take $W=\mathrm{span}(|+\rangle^{\otimes k},
|{+i}\rangle^{\otimes k})$, the span that gives $f^*(2)=2$ (S41819, S42900). On every qubit an
$X$ split gives $(d_+,d_-)=(2,1)$, a $Y$ split $(2,1)$, a $Z$ split $(2,2)$, so Lemma 2 gives
at best $f^*(2)+(\xi-1)f^*(1)$: the recursion never closes. Every one-qubit split keeps the
two optimal product states on the same side or loses $\xi$. So the core of S42900 for this
method is the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, where S41670 already
proves subadditive capture by a Gram argument. Next: split down to spans whose states have
fidelity near $F^n$, use the gap $F_2(n)=\frac12F^{n-2}$ (S41819) for the rest.
