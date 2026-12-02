# 04: the zero-sum packing conjecture ZSP, and ZSP implies HALF (runs 21 and 23)

## Definitions

- $\omega=e^{i\pi/4}$. For an integer $n\ge1$, $\Psi_n=(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$, a one-qubit state. Then $\Psi_1=\sqrt2\,(|0\rangle+\omega|1\rangle)$ is $|T\rangle$ up to a scalar. $\Psi_n$ is the result of fusing $n$ $T$ states (`03-check-pair.md`).
- For $\mathbf n=(n_1,\dots,n_m)$, a postselected-Clifford image of $\Psi_{\mathbf n}=\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ is meant in the sense of [[S42260]], with $\Psi_{\mathbf n}$ in place of $|T\rangle^{\otimes k}$.
- For an image $\psi\ne0$, write $P$ for the affine hull of $\mathrm{supp}\,\psi$. For $g\in\mathrm{supp}\,\psi$, $c_g(\psi)$ is the least $\dim P-\dim B$ over affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$. Then $c(\mathbf n)=\max_{\psi,g}c_g(\psi)$. For $\mathbf n=(1^k)$ this is $c^*(k)$ of [[S42095]].
- **Zero-sum packing.** $\pi(\mathbf n)$ is the largest number of pairwise disjoint nonempty $S\subseteq\{1,\dots,m\}$, each admitting signs $\varepsilon_j\in\{\pm1\}$ ($j\in S$) with $\sum_{j\in S}\varepsilon_jn_j=0$.

## Conjecture ZSP

For every $m\ge1$ and every $\mathbf n\in\mathbb Z_{\ge1}^m$, $c(\mathbf n)\le\pi(\mathbf n)$.

In all computed cases equality holds for the computed quantity (`06-zsp-computation.md`), but the conjecture is the upper bound.

## Lemma Z (ZSP implies HALF)

If ZSP holds for $\mathbf n=(1^k)$ for every $k$, then [[S42094]] holds.

Proof.
1. Since $\Psi_1$ is a nonzero multiple of $|T\rangle$, the images of $\Psi_{(1^k)}$ and of $|T\rangle^{\otimes k}$ are the same vectors up to nonzero scalars. Scalars do not change supports, so $c(1^k)$ is the quantity bounded in [[S42094]].
2. $\pi(1^k)\le\lfloor k/2\rfloor$, because a set $S$ with $\sum_S\varepsilon_j\cdot1=0$ has $|S|$ even and nonzero, hence $|S|\ge2$, and the sets are disjoint.
3. So $c(1^k)\le\pi(1^k)\le\lfloor k/2\rfloor$, which is the statement of [[S42094]]. $\square$

(Equality $\pi(1^k)=\lfloor k/2\rfloor$ holds via $\lfloor k/2\rfloor$ disjoint pairs, but it is not needed.)

## Why zero sums (heuristic, not used)

In the $\pm$ basis $\Psi_n$ has amplitude ratio $r^n$ with $r=(1-\omega)/(1+\omega)=-i\tan(\pi/8)$, and $|r|\ne1$. Fusing a set $S$ at $\tau=\pm1$ multiplies ratios, giving $\Psi_{|\sum_S\varepsilon_jn_j|}$. This is the stabilizer state $\Psi_0$ exactly when the signed sum vanishes, and each such stabilizer factor is a check of cost 1. So $c\ge\pi$ should hold by construction. The upper bound says that zeros arise only from such balances. `05-h-frame.md` shows that these balances are arithmetic (divisibility by $x^2+2x-1$), not formal identities.

## Use in the pairing induction

The $\tau=\pm1$ fusions of `03-check-pair.md` replace $n_j,n_{j'}$ by $n_j\pm n_{j'}$, so ZSP is the natural class for an induction on $m$. The correction in `03-check-pair.md` still applies: the two halves $\nu_\beta=0,1$ must be combined, and the inductive step is not proved.
