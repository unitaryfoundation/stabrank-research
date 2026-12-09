# Near-null exchange (run 138; notes)

Setting: $f=\sum_{i\le k}c_is_i$ is a unit vector with $\chi(f)=k$, and SRE_C holds below rank $k$ with constant $A$. By [[S42222]], $|\Psi_2(v)-\Psi_2(w)|\le8\|v-w\|$ for unit $v,w$.

## The exchange

Let $u=\sum_ia_is_i$ with $\|a\|=1$ and $\|u\|=\epsilon$; this is a near-null direction of the Gram matrix, $\epsilon^2\ge\lambda_{\min}(G)$. For any $j$ with $a_j\ne0$, put
$$f'=f-\frac{c_j}{a_j}u=\sum_{i\ne j}\Big(c_i-\frac{c_ja_i}{a_j}\Big)s_i,\qquad\chi(f')\le k-1,\qquad\|f-f'\|=\frac{|c_j|}{|a_j|}\epsilon .$$
The stabilizer state $\sigma$ of run 137 is not needed: any near-dependency drops a term. Put $\delta_j=|c_j|\epsilon/|a_j|$. If $\delta_j\le\frac14$, Lipschitz plus renormalisation (which costs another $2\delta_j$) give
$$\Psi_2(f)\ \ge\ A^{-1}(k-1)^{-C}-24\,\delta_j .$$
This is at least $A^{-1}k^{-C}$ when $\delta_j\le\frac{C}{24A}k^{-C-1}$, since $(k-1)^{-C}-k^{-C}\ge Ck^{-C-1}$.

**Lemma R (robust minimality).** A minimal counterexample to SRE_C has $\delta$-approximate rank $k$ with $\delta=\frac{C}{24A}k^{-C-1}$. For every length-$k$ decomposition and every near-dependency $a$, $\min_j|c_j|\epsilon/|a_j|>\delta$.

This is [[S42222]] applied once. It is too thin to card alone.

## Why it does not close the tight case

Write $c=ta+c_\perp$ with $c_\perp\perp a$. Then $f=tu+\sum_i(c_\perp)_is_i$, and the near-null part of $f$ has norm $|t|\epsilon$.
- If $c_\perp$ is small, then $c_j/a_j\approx t$ for every $j$, so $\delta_j\approx|t|\epsilon$, which is the mass of $f$ along $u$. That mass need not be small: it can be a constant.
- So the exchange removes only near-dependencies that $f$ *does not use*. In those cases $f$ is close to the span of a better-conditioned sublist, and the list witness already applies.
- When $f$ puts constant mass on a near-null direction, Lemma R gives nothing. That is exactly the ill-conditioned case that the vector-blind barrier [[S41402]] isolates.

On the compressed chain this case is harmless (run 137) only because $u$ is itself a stabilizer phase: $f$'s mass along $u$ then sits on one stabilizer state, and coset splitting along the code of $u$ separates it.

## What would be needed

A lemma that, whenever $f$ has constant mass on a near-null $u$ of a minimal decomposition, makes $u/\epsilon$ (a vector of rank $\le|S|$) a large-$\Psi_2$ piece that splits off from $f$. That is, a vector-aware splitting
$$\Psi_2(f)\ \gtrsim\ \|tu\|^8\,\Psi_2(u/\|u\|)+\|f-tu\|^8\,\Psi_2\Big(\frac{f-tu}{\|f-tu\|}\Big)$$
with polynomial loss. For orthogonal pieces in different cosets this is S41400(3). For pieces that are not coset-separated it fails in general: $\Psi_2$ is not superadditive in this sense (the Kerdock multiplexer of [[S41402]](1) is sharp only for coset-separated pieces). I found no route to such a splitting in this run.

## Status

Five runs (134-138) and no card. Run 139 is the sixth. Unless something new appears, it closes the claim as `[attempts] S43108` with lines for:
- the qubit budget (duplicate of S46660 / S41400(5));
- Pauli sign splits and coset counting (barrier S41402);
- the chain numerics;
- the near-null exchange (Lemma R).
