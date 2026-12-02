# 04: the zero-sum packing conjecture (notes, run 21)

Notation of `03-check-pair.md`: $\Psi_n\propto(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$ is the fusion of $n$ $T$ states. Write $\mathbf n=(n_1,\dots,n_m)$, $n_j\ge1$, and $c(\mathbf n)$ for the maximal affine cost of the support of a postselected-Clifford image of $\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ (computed by `half_gen.py --psi`).

**Zero-sum packing.** $\pi(\mathbf n)$ is the largest number of pairwise disjoint sets $S\subseteq\{1,\dots,m\}$, each with signs $\varepsilon_j\in\{\pm1\}$ such that $\sum_{j\in S}\varepsilon_jn_j=0$. Each such $S$ has at least two elements, so $\pi(\mathbf n)\le\lfloor m/2\rfloor$, and $\pi(1,\dots,1)=\lfloor m/2\rfloor$.

**Conjecture ZSP.** $c(\mathbf n)=\pi(\mathbf n)$.

ZSP implies HALF_gen ($c\le\lfloor m/2\rfloor$), and so HALF ($\mathbf n=(1,\dots,1)$). It also gives the exact values $c^*(k)=\lfloor k/2\rfloor$.

## Data

| factors | multisets | $c=\pi$ in |
|---|---|---|
| $m=3$, $n_j\le9$ | 165 | all 165, including every case with $c=\pi=0$ (e.g. $(1,2,4)$, $(2,3,4)$) |
| $m=4$, $n_j\le5$ | 70 | all 70 |
| $m\le6$, $n_j\in\{1,2\}$ | all $(a,b)$ | all, e.g. $(1^5,2)$: $c=\pi=2$; $(1^4,2^2)$: $c=\pi=3$ (`half_gen_TR6.log`) |
| $m=5$, $n_j\le5$ | 126 | all 126 (`half_gen_psi5.log`) |

Examples that separate $\pi$ from $\lfloor m/2\rfloor$: $(1,2,3)$ has $\pi=1$ ($1+2-3=0$), $(1,2,4)$ has $\pi=0$, $(2,4,6)$ has $\pi=1$, $(1,1,2,4)$ has $\pi=1$.

## Why zero sums (heuristic)

In the $\pm$ basis the amplitude ratio of $\Psi_n$ is $r^n$ with $r=(1-\omega)/(1+\omega)=-i\tan(\pi/8)$, and $|r|\ne1$. Fusing a set $S$ at $\tau=\pm1$ (`03-check-pair.md`) multiplies ratios, so it produces $\Psi_{|\sum_S\varepsilon_jn_j|}$. The result is the stabilizer state $\Psi_0$ exactly when the signed sum vanishes. Each stabilizer factor obtained this way is a check of cost 1, as $|00\rangle-|11\rangle$ is for $T\otimes T$. So $c\ge\pi$ should follow by composing these checks. The upper bound $c\le\pi$ says that zeros arise only from such magnitude balances, with no accidental cancellation among $\Theta(2^d)$ terms.

## Use in the pairing induction

ZSP is closed under the moves of case 3. A $\tau=\pm1$ fusion of factors $j,j'$ replaces $n_j,n_{j'}$ by $n_j\pm n_{j'}$ (or removes both when the result is 0), so it suits an induction on $m$ with the packing as the potential. The inductive step needs:
1. $\pi$ of the fused tuple plus 1 (for a check) is at most $\pi(\mathbf n)$;
2. the open cases 3c and 4.

Step 1 is a statement about signed sums only: if $n_j=n_{j'}$, then $\pi(\mathbf n\setminus\{j,j'\})+1\le\pi(\mathbf n)$, which is clear. A $\tau=+1$ fusion gives $\pi(\dots,n_j+n_{j'})\le\pi(\mathbf n)$, which is also clear, since a signed sum using $n_j+n_{j'}$ is one using $n_j$ and $n_{j'}$ with the same sign.

Status: conjecture with data. The lower bound $c\ge\pi$ looks provable by construction (not written). The upper bound is HALF in a stronger form.
