# 02: where restriction must fail - deltas (run 17)

## The peak forces it

By S4547(1), $K_V(x)\le\tau(V)$, where $K_V(x)=\sup_{v\in V}|v(x)|^2/\mathbb E|v|^2$. If $V$ contains the point function
$\delta_0$ of $\mathbb F_2^\ell$ (tensored with anything on other qubits), then $K_V(0)\ge2^\ell$, so $\tau(V)\ge2^\ell$. Let
$\mathrm{fs}(|0^\ell\rangle)$ be the least number of full-support phases whose span contains $\delta_0$ (the full-support
rank; tag full-support; $\Omega(\ell^2/\log\ell)\le\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$ per the S42120 attempt notes). Then:

- a positive answer $\tau\le2^{Cs^c}$ to S4580 gives $\mathrm{fs}(|0^\ell\rangle)\ge(\ell/C)^{1/c}$, superquadratic for $c<\frac12$
  (this is why S4580 would settle S39404);
- any lift-restrict theorem "$\tau(V)\le s^{O(\log s)}$ whenever the lift of $V$ has property $\mathcal P$" gives
  $\mathrm{fs}_{\mathcal P}(|0^\ell\rangle)\ge2^{\Omega(\sqrt\ell)}$: deltas built from phases whose lift has $\mathcal P$ are exponentially
  expensive.

So the restriction formula of note 01 must fail badly exactly on spans that contain (near-)deltas, and the
natural property $\mathcal P$ is one that the cheap delta constructions violate.

## Cheap deltas violate independence

The point function is a product, $\delta_0=\prod_{i\le\ell}\frac{1+(-1)^{x_i}}2$, an average of all $2^\ell$ characters. In the
lift, characters are $(-1)^{y_j}$ for single coordinates, and all of them are products of the letters $\pm1$:
$\delta_0$ lies in the span of the $2^\ell$ product phases $(-1)^{T\cdot y}$ on the coordinates $y_i=x_i$, with independent
forms, and there restriction is exact: $\tau=2^\ell=s$, no contradiction. Any delta from $s\ll2^\ell$ phases must
use $\mathbb Z_4$ letters on dependent forms: on $\mathbb F_2^L$ the lifted phases span no delta (a product-phase span
has $\tau\le s^{O(\log s)}$ by S4545, so its peak is at most that), and the peak $2^\ell$ appears only after restriction,
through the dual-code terms of Lemma 1.

Proposed property: **the forms used by the span are $k$-wise independent** (dual distance of $\mathcal C$ above $k$).
Question for run 18: is there $k=\mathrm{polylog}(s)$ such that $k$-wise independent lifts have $\tau\le s^{O(\log s)}$?
Test it first on the known cheap deltas ($\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$, the construction behind it), on
the compressed chain (independent windows of length up to about $n/\log s$), and on $V_L$ of S4541.
