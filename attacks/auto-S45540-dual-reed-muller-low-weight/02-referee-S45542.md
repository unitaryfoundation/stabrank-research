# Referee report on S45542 (NW => RCF1)

Referee: fresh-context agent, did not write the proof.
Proof checked: `attacks/auto-S45540-dual-reed-muller-low-weight/01-reduction.md`.

## Statements

- Hypothesis: the Statement of S45540 (NW): $\gamma<1/2$ and constants $C_K$ ($K\ge1$) with $N_w(n)\le C_K^w2^{\gamma wn}$ for all $n\ge1$, $1\le w\le Kn$.
- Conclusion: the Statement of S45541 (RCF1): cubic coefficients $a_{ijk}$ independent uniform implies $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ for each $\epsilon>0$.
- The proof file restates both (lines 7-9) faithfully.

## Step 0

- For $q'$ of degree $\le2$, $\mathrm{diag}((-1)^{q'})$ is a product of $Z$'s, $CZ$'s and a global sign $\pm1$: a diagonal Clifford $D$. It is unitary and maps the set of stabilizer states bijectively onto itself (with $D^{-1}=D$), so $F(Dv)=F(v)$.
- Hence $F(u_p)$ is a function of the cubic coefficients $(a_{ijk})$ alone, provided $\deg p\le3$. The lower-degree part may be arbitrary, even correlated with the cubic part: the event $\{F(u_p)>\theta\}$ is an event about the cubic part only.
- For $p$ uniform in $\mathrm{RM}(3,n)$, the cubic coefficients are independent uniform bits. So the probability in RCF1 equals the probability for uniform $p\in\mathrm{RM}(3,n)$. Correct.
- Note: $\Sigma_s$ in Step 2 depends on all of $p$, not only its cubic part. This is harmless, since the union bound is carried out under the uniform distribution on $\mathrm{RM}(3,n)$, and only the final event $F(u_p)\le\theta$ is transferred back.

## Step 1

- A stabilizer state has the form $s=2^{-d/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$ on an affine subspace $A$ of dimension $d$ (Dehaene–De Moor), so $|s(x)|=2^{-d/2}$ on $A$.
- $|\langle s,u_p\rangle|\le\sum_{x\in A}2^{-d/2}2^{-n/2}=2^{d/2-n/2}$, so the square is $\le2^{d-n}\le2^{-(1-\epsilon)n}$ for $d\le\epsilon n$. Correct.

## Step 2

- $\langle s,u_p\rangle=2^{-d/2}2^{-n/2}\sum_{x\in A}\overline{g(x)}(-1)^{p(x)}$, so $|\langle s,u_p\rangle|^2=2^{-(n+d)}|\Sigma_s|^2$. Correct.
- $|\Sigma_s|^{2t}=\Sigma_s^t\,\overline{\Sigma_s}^t$ expands as written on line 18. Correct.
- For uniform $p\in\mathrm{RM}(3,n)$, $(-1)^{\sum_jp(z_j)}=(-1)^{\langle c(p),\sum_j\mathrm{ev}(z_j)\rangle}$ with $c(p)$ the uniform coefficient vector, so its mean is the indicator of $\sum_j\mathrm{ev}(z_j)=0$. Correct.
- Therefore $\mathbb E_p|\Sigma_s|^{2t}=\sum_{\text{balanced tuples}}\prod_i\overline{g(x_i)}g(y_i)$. This is real and nonnegative (it is the mean of a nonnegative quantity), and by the triangle inequality with $|g|=1$ it is at most the number $M_t(A)$ of balanced $2t$-tuples. The proof claims only the inequality, which is what holds. Correct.
- Reduction to $\mathbb F_2^d$: write $\phi(y)=x_0+Ly$ with $L$ injective linear.
  - $f\circ\phi$ has degree $\le\deg f$, since substituting affine forms into a monomial does not raise degree.
  - Onto: $L$ has a linear left inverse $P$ (extend a basis of $\mathrm{im}L$), so $\psi(x)=P(x-x_0)$ is affine with $\psi\circ\phi=\mathrm{id}$. For $h$ of degree $\le3$ on $\mathbb F_2^d$, $f=h\circ\psi$ has degree $\le3$ and $f\circ\phi=h$.
  - So for $z_j=\phi(y_j)$: $\sum_jf(z_j)=0$ for all $f$ of degree $\le3$ iff $\sum_jh(y_j)=0$ for all $h$ of degree $\le3$. With $\phi$ a bijection on tuples, $M_t(A)=M_t(d)$. Correct.

## Step 3

- $\sum_j\mathrm{ev}(z_j)=\sum_x(\text{mult}(x)\bmod2)\,\mathrm{ev}(x)=\sum_{x\in O}\mathrm{ev}(x)$, so $O$ is 3-balanced. Its size is even because the constant monomial is a coordinate of $\mathrm{ev}$ (also because $|O|\equiv2t$). And $|O|\le2t$. Correct; $w=0$ is covered by $N_0=1$.
- Encoding. A code is $(O,\ \iota:O\to[2t],\ \text{pairing of }[2t]\setminus\iota(O),\ \text{a value per pair})$, and decoding writes $x$ at $\iota(x)$ and the pair value at both places of each pair.
  - Every balanced sequence has a code: take $\iota(x)$ = some position carrying $x$; after removing these $w$ positions every value has even multiplicity, so the rest pair up into equal-value pairs.
  - Decoding is a function on codes whose image contains every balanced sequence, so $M_t(d)\le\#\text{codes}$. (Decoding codes that do not come from a sequence only overcounts.)
  - Counts: $\iota$ at most $(2t)^w$ (with $O$ in a fixed order); pairings of $2t-w$ points $(2t-w-1)!!$, a product of $t-w/2$ factors each $<2t$, so $\le(2t)^{t-w/2}$ (also for $w=2t$, where both sides are $1$); values $2^{d(t-w/2)}$.
- Multiplying: $N_w(d)(2t)^w(2t)^{t-w/2}2^{d(t-w/2)}=(2t)^t2^{dt}N_w(d)(2t)^{w/2}2^{-dw/2}$, which is line 27. Correct.
- With NW in dimension $d$ and $1\le w\le2t\le Kd$: the term is at most $(C_K\sqrt{2t}\,2^{-(1/2-\gamma)d})^w=q^w$. With the $w=0$ term equal to $1$ and $\sum_{w\ge1}q^w\le1$ for $q\le1/2$, $M_t(d)\le2(2t)^t2^{dt}$. Correct.

## Use of NW

- NW's Statement quantifies over all $n\ge1$, so it applies with $n$ replaced by $d$; $d>\epsilon n>0$ gives $d\ge1$. $K=3/\epsilon^2\ge48\ge1$, and $C_K$ depends only on $\epsilon$.
- Range: $w\le2t\le2n/\epsilon+2$ and $Kd>(3/\epsilon^2)\epsilon n=3n/\epsilon$. Since $\epsilon<1/4$ and $n\ge1$, $2\le n/\epsilon$, so $2t\le3n/\epsilon<Kd$, for every $n\ge1$ (not only large $n$).
- $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma)d}\le C_K\sqrt{3n/\epsilon}\,2^{-(1/2-\gamma)\epsilon n}$, uniformly over $d>\epsilon n$. Since $\gamma<1/2$, this tends to $0$, so $q\le1/2$ for $n\ge n_0(\epsilon)$, for all such $d$ at once. Correct.

## Step 4

- Markov with $\lambda=2^{d/2+\epsilon n}$: $\Pr[|\Sigma_s|\ge\lambda]\le\mathbb E|\Sigma_s|^{2t}/\lambda^{2t}\le2(2t)^t2^{dt}/2^{dt+2t\epsilon n}=2(2t)^t2^{-2t\epsilon n}$. Correct.
- $2t\epsilon n\ge2(n/\epsilon)\epsilon n=2n^2$, and $\log_2(2t)^t\le(n/\epsilon+1)\log_2(2n/\epsilon+2)=O_\epsilon(n\log n)$. So the bound is $2^{-2n^2+O(n\log n)}$. Correct.
- Stabilizer states (Aaronson–Gottesman count, up to global phase; $|\Sigma_s|$ does not see the phase): $2^n\prod_{k=1}^n(2^k+1)=2^{n+n(n+1)/2}\prod_k(1+2^{-k})\le2^{n^2/2+3n/2}\cdot e<2^{n^2/2+3n/2+2}$. Correct.
- Union bound over states with $d>\epsilon n$: failure probability $\le2^{n^2/2+O(n)}2^{-2n^2+O(n\log n)}=2^{-3n^2/2+O(n\log n)}\to0$. Correct.
- On the good event, $|\langle s,u_p\rangle|^2=2^{-(n+d)}|\Sigma_s|^2<2^{-(n+d)}2^{d+2\epsilon n}=2^{-(1-2\epsilon)n}$ for $d>\epsilon n$; Step 1 gives $\le2^{-(1-\epsilon)n}\le2^{-(1-2\epsilon)n}$ for $d\le\epsilon n$. So $F(u_p)\le2^{-(1-2\epsilon)n}$. Correct.
- "Since $\epsilon$ is arbitrary": for a target $\epsilon'>0$ take $\epsilon=\min(\epsilon'/2,1/8)\in(0,1/4)$; then $\{F>2^{-(1-\epsilon')n}\}\subseteq\{F>2^{-(1-2\epsilon)n}\}$, whose probability tends to $0$. Correct (left implicit in the proof, but immediate).

## Match with RCF1

- The proof yields exactly RCF1 for $p$ of degree $\le3$ whose cubic coefficients are independent uniform bits, with the lower-degree part arbitrary (possibly random and correlated with the cubic part). This is the reading of S45541 that its title ("random cubic phase states") and the phrase "the cubic part of $p$" indicate, and the reading the proof file states on line 8.
- Editorial flag on S45541's Statement (not on the proof). It opens with "for $p:\mathbb F_2^n\to\mathbb F_2$" and never says $\deg p\le3$. Read literally (an arbitrary function whose ANF has uniform cubic coefficients), RCF1 is false. Given $a$, let $p(e_S)=a_S$ for $|S|=3$ and $p=0$ elsewhere. By Möbius inversion the coefficient of $x_S$ is $\sum_{T\subseteq S}p(e_T)=a_S$. Yet $\langle +^n,u_p\rangle\ge1-2\binom n3 2^{-n}\to1$, so $F(u_p)\to1$. So Step 0 genuinely needs $\deg p\le3$. If S45541 is ever superseded, say "$p$ of degree at most $3$" explicitly. I judge the reduction against the intended (degree $\le3$) reading.
- The card S45542 restates the conclusion as "for a random cubic $p$", which agrees with that reading.

## Remarks (not part of the claim)

- Remark 1 ($\gamma\ge5/16$): correct. The indicator of an affine 4-flat is a minimum-weight codeword of $\mathrm{RM}(n-4,n)=\mathrm{RM}(3,n)^\perp$. There are $2^{n-4}\binom n4_2=\Theta(2^{5n})$ of them. Comparing with $C_K^{16}2^{16\gamma n}$ at $w=16\le Kn$ forces $\gamma\ge5/16$.
- Remark 2: correct (strictly, the proof uses dimensions $d>\epsilon n$ and weights $w\le2n/\epsilon+2$).
- Remark 3 (NW "fails" for $w\gg n^2$): a heuristic stated as fact. "3-balanced with probability $2^{-\binom n{\le3}}$" is an equidistribution assumption, not proved here. The comparison also needs $w\le2^{(1-\gamma)n-O(1)}$ so that $w!$ does not dominate. It is harmless, since NW only quantifies over $w\le Kn$, and the card S45540 states it as a heuristic. It should be hedged in the file.

## Minor presentation points (no effect on correctness)

- Line 31's "$2t\le Kd$ for large $n$" in fact holds for all $n\ge1$.
- The final passage from $1-2\epsilon$ to an arbitrary $\epsilon'$ is left to the reader (see Step 4 above).

Verdict: Correct
Every step checks (diagonal-Clifford invariance, the moment inequality, the affine reduction to $\mathbb F_2^d$, the odd-multiplicity encoding, NW applied in dimension $d$ with $w\le2t<Kd$, Markov and the $2^{n^2/2+O(n)}$ union bound), proving RCF1 under its intended reading $\deg p\le3$; the Statement of S45541 should make $\deg p\le3$ explicit, since without it RCF1 is false.
