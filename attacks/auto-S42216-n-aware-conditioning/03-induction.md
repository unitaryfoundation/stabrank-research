# 03: an induction on n for a weaker exponent, and where it breaks (run 11)

Target (weaker form of S42216, still new if true): constants $A,B,\delta>0$ with
$S(t,n)\le A\,t^B\,2^{(1-\delta)n}$ for every list of $t$ stabilizer states on $n$ qubits.
At $t=n^{2+\epsilon}$ this is EXT_lin with $\theta'=1-\delta$ in place of $\theta'<\theta$. It would not reach S41800.

## Lower bound on what Lemma 1 can give

For a split by $G$ of dimension $h$, $\sum_{\sigma\ \rm active}S(\mathcal L_\sigma)\ge\#\{\sigma:\Pi_\sigma v\ne0\}$, and for $v=s_i$
this is $2^{h-\dim(G\cap\pm L_i)}$. So a split pays for every state it spreads: $G$ must lie mostly
inside the Lagrangians it splits. Example: $\phi_0^{\otimes q}$ in family B split by all $Z_{a_k}$ costs $2^q$,
while its extent is $1$.

## The induction step

Suppose some Pauli $P$ fixes $a_+$ states with sign $+$ and $a_-$ with sign $-$. Lemma 1 with $G=\langle P\rangle$
and the induction hypothesis give
$$S(t,n)\le A\,2^{(1-\delta)(n-1)}\big[(t-a_-)^B+(t-a_+)^B\big],$$
which is at most $A t^B2^{(1-\delta)n}$ as soon as $1+(1-\alpha)^B\le2^{1-\delta}$ with $\alpha=(a_++a_-)/t$; this needs
only $a_++a_-$ large, not balanced signs. For $\delta=0.1$, the condition holds when $\alpha\ge0.144/B$.
So the induction closes if every list that is not a leaf has a Pauli fixing a constant
fraction of it. Leaves: block Gershgorin, i.e. the close graph (overlap above $\eta$) has components of
bounded size $b$ with Gram $\lambda_{\min}\ge\lambda_0$ inside each component, and $\eta\le\lambda_0/(2bt)$. That gives $S\le2t/\lambda_0$.

## Where it breaks

A component of the close graph with diameter $D$ around a centre $s_0$ has all $L_i\cap L_0$ of
codimension at most $Dm$ in $L_0$ ($m=2\log_2(2t)$, overlaps compose along paths). Averaging over $P\in L_0$
gives a Pauli fixing at least $b\,2^{-Dm}=b\,t^{-O(D)}$ states, with consistent signs. That is a
polynomially small fraction, not a constant one. With fraction $t^{-c}$ the step costs about
$2^{1-O(t^{-c})}$, and the induction fails.

So the open case is this: a list whose close graph has a component that is large, ill
conditioned, and has no Pauli fixing a constant fraction of it. The chain (family A) is not
such a case: $Z_k$ fixes $k$ of its states. Family B is not one either: its Möbius basis
$\psi_y$ has Gram $2^{-|y\oplus y'|}$ on a Hamming ball. Its $\lambda_{\min}$ is the least ratio
$\mathbb E_\mu p^2/\mathbb E_{\rm unif}p^2$ over multilinear $p$ of degree at most $r$, with $\mu$ the $\frac34$-biased product
measure (NORM-BASED, from $M=\frac32|{+}\rangle\langle{+}|+\frac12|{-}\rangle\langle{-}|$). The degree-one example $p=2N-q/2$ with
$N=\#\{i:\sigma_i=-1\}$ gives $\mathbb E_\mu p^2=\frac{3q}4$ (Bin$(q,\frac14)$) and $\mathbb E_{\rm unif}p^2=q+\frac{q^2}4$, a ratio of $3/(q+4)$; the
correspondence uses $\langle\psi_y|\psi_{y'}\rangle=2^{-|y\oplus y'|}=\mathbb E_\mu\sigma^{y\oplus y'}$ since $\mathbb E_\mu\sigma_i=\frac12$. So the conditioning is polynomial in $q$,
not constant, and a leaf test must allow $\lambda_0=t^{-O(1)}$.

## Next

(Run 12: family B is cheap through the X-basis support bound. The open case has a carded
instance, S40641, and its span re-bases to a near-orthonormal basis. See `04-rebasis.md`.)

Look for a list in the open case. Candidates: unions of many family-B blocks placed in
transversal positions, so that no Pauli is heavy across blocks while every block is internally
ill conditioned. If such a list has extent $2^{\Omega(n)}$ at polynomial rank, that is a
counterexample to EXT_lin. If its extent is small, the induction needs a third case.
