# Referee 03: S45544 (NW => RCF1)

Referee: fresh-context agent, 2026-12-03. Prover: author of 01-reduction.md.

## Statements as read

- **S45544** (to prove): NW (S45540) implies RCF1 (S45543).
- **S45540 (NW)**: there are $\gamma<1/2$ and, for every $K\ge1$, a constant $C_K$, with $N_w(n)\le C_K^w2^{\gamma wn}$ for all $n\ge1$ and all $1\le w\le Kn$. Here $N_w(n)$ counts 3-balanced subsets of $\mathbb F_2^n$ of size $w$. The quantifier "for all $n\ge1$" lets one apply it in any dimension, in particular in the support dimension $d$.
- **S45543 (RCF1)**: $p=\sum_{i<j<k}a_{ijk}x_ix_jx_k+q$, $a_{ijk}$ independent uniform bits, $q$ of degree $\le2$, possibly depending on the $a$'s. For every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ as $n\to\infty$.
- The proof file states NW and RCF1 in the same form (lines 7-9 of `01-reduction.md`).

## Step checks

1. **Degree $\le2$ part.** For each fixed $q$ of degree $\le2$, $\mathrm{diag}((-1)^{q})$ is a product of $Z$ and $CZ$ gates, a Clifford unitary, so it permutes the stabilizer states and $F(u_{c+q})=F(u_c)$ for the cubic part $c$. This is a pointwise identity, so it holds when $q$ depends on the $a_{ijk}$. Hence $F(u_p)$ has the law of $F(u_c)$, which is also the law of $F(u_{p'})$ for $p'$ uniform in $\mathrm{RM}(3,n)$ (uniform cubic coefficients plus an independent uniform part of degree $\le2$). The character identity $\mathbb E_{p'}(-1)^{\sum_jp'(z_j)}=[\sum_j\mathrm{ev}(z_j)=0]$ holds because the monomials with distinct indices of degree $\le3$ are a basis of $\mathrm{RM}(3,n)$. Checked.
2. **Supports of dimension $d$.** A stabilizer state has support an affine subspace $A$ of dimension $d$ with all amplitudes of modulus $2^{-d/2}$ (standard, Dehaene-De Moor form). The triangle inequality gives $|\langle s,u_p\rangle|\le2^d\cdot2^{-d/2}2^{-n/2}$, so $|\langle s,u_p\rangle|^2\le2^{d-n}\le2^{-(1-\epsilon)n}$ when $d\le\epsilon n$; this covers $d=0$. For $d>\epsilon n$, $|\langle s,u_p\rangle|^2=2^{-(n+d)}|\Sigma_s|^2$ is correct. Checked.
3. **Moments and reduction to $\mathbb F_2^d$.** $|\Sigma_s|^{2t}=\Sigma_s^t\overline{\Sigma_s}^t$ expands as written; $s$ is fixed, so the $g$-factors are constants of modulus 1 and $\mathbb E_p|\Sigma_s|^{2t}\le M_t(A)$. For $\phi(y)=x_0+Ly$ with $L$ injective, $f\circ\phi$ has degree $\le\deg f$, and every $h$ of degree $\le3$ on $\mathbb F_2^d$ equals $f\circ\phi$ for $f(x)=h(L'(x-x_0))$, $L'$ a linear left inverse of $L$. So "$\sum_jf(\phi(y_j))=0$ for all $f$" is equivalent to "$\sum_jh(y_j)=0$ for all $h$", and $M_t(A)=M_t(d)$. Checked.
4. **Odd-multiplicity count.** Over $\mathbb F_2$, $\sum_j\mathrm{ev}(z_j)=\sum_{x\in O}\mathrm{ev}(x)$, so $O$ is 3-balanced (even, since the constant 1 has degree 0) with $w=|O|\le2t$. The encoding is injective: data = ($O$; an injective assignment $O\to[2t]$ of one occurrence each, at most $(2t)_w\le(2t)^w$; a perfect matching of the other $2t-w$ positions into equal-value pairs, at most $(2t-w-1)!!\le(2t)^{t-w/2}$, a product of $t-w/2$ factors each $<2t$; the $t-w/2$ pair values, $2^{d(t-w/2)}$), and the sequence is recovered from it. Multiplying gives exactly $(2t)^t2^{dt}\sum_wN_w(d)(2t)^{w/2}2^{-dw/2}$, with the $w=0$ term $N_0=1$. Checked.
5. **Range of NW.** NW is applied in dimension $d$ (allowed: "for all $n\ge1$", and $d>\epsilon n\ge1$ for large $n$) and only for $1\le w\le2t$. With $t=\lceil n/\epsilon\rceil$, $K=3/\epsilon^2\ge1$ and $d>\epsilon n$: $Kd>3n/\epsilon\ge2n/\epsilon+2\ge2t$ once $n\ge2\epsilon$. So $w\le Kd$, inside the stated range, although $d$ may be much smaller than $n$. $K$ depends on $\epsilon$ only, so $C_K$ is a constant. Then term $w$ is at most $C_K^w2^{\gamma wd}(2t)^{w/2}2^{-dw/2}=q^w$ with $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma)d}\le C_K\sqrt{2n/\epsilon+2}\,2^{-(1/2-\gamma)\epsilon n}\to0$, uniformly in $s$. For $q\le1/2$, $\sum_{w\ge1}q^w\le1$, so $M_t(d)\le2(2t)^t2^{dt}$. Checked.
6. **Markov and union bound.** With $\lambda=2^{d/2+\epsilon n}$, $\Pr[|\Sigma_s|\ge\lambda]\le M_t(d)\lambda^{-2t}\le2(2t)^t2^{dt}2^{-dt-2t\epsilon n}=2(2t)^t2^{-2t\epsilon n}$. Here $2t\epsilon n\ge2n^2$ and $t\log_2(2t)=O_\epsilon(n\log n)$, so the bound is $2^{-2n^2+O(n\log n)}$, the same for every $d\in(\epsilon n,n]$. The number of stabilizer states is $2^n\prod_{k=1}^n(2^k+1)\le2^n\cdot2^{n(n+1)/2}\prod_k(1+2^{-k})\le2^{n^2/2+3n/2+2}$ (as $\prod_k(1+2^{-k})<e<4$). The union bound gives failure probability $2^{-3n^2/2+O(n\log n)}\to0$. Off that event, every $s$ with $d>\epsilon n$ has $|\langle s,u_p\rangle|^2<2^{-(n+d)}2^{d+2\epsilon n}=2^{-(1-2\epsilon)n}$. Checked.
7. **Match with S45543.** With Step 1, $F(u_p)\le2^{-(1-2\epsilon)n}$ with probability $\to1$, for each fixed $\epsilon\in(0,1/4)$. For a given $\epsilon'>0$, take $\epsilon=\min(\epsilon'/2,1/8)$: then $\Pr[F(u_p)>2^{-(1-\epsilon')n}]\le\Pr[F(u_p)>2^{-(1-2\epsilon)n}]\to0$. This is the Statement of S45543 word for word: same distribution (by item 1, including $q$ that depends on the $a$'s), "for every $\epsilon>0$", and limit as $n\to\infty$. Checked.

**Minor remarks (no effect on the verdict).**
- The fact about supports and amplitudes of stabilizer states is used without a `uses` pointer. It is standard, and the RCF1 card cites S2301 for it.
- The proof writes the position count as $(2t)^w$ and the pairing count as $(2t-w-1)!!$ without saying that the encoding is injective. It is (item 4).
- The final step "since $\epsilon$ is arbitrary" is the rescaling in item 7.

## Verdict

Verdict: Correct
Every step checks: the Clifford invariance holds pointwise (so $q$ may depend on the cubic coefficients), NW is used only in dimension $d>\epsilon n$ and weights $w\le2t\le Kd$, the pairing count and the Markov and union-bound exponents ($-2n^2+O(n\log n)$ against $n^2/2+O(n)$) are right, and the conclusion is exactly S45543.
