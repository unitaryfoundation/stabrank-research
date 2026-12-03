# auto-S43742-two-letter-lists (agent E, run 31, 2026-12-03)

## Card

S43742, Conj HF: every span of $t$ stabilizer states lies in the span of $\mathrm{poly}(t)$
unit stabilizer states whose Gram matrix has $\lambda_{\min}\ge1/\mathrm{poly}(t)$, independent of $n$.
Chain: S43743 (refereed) → S42120 → S41800 via S42121 (refereed).
Reserved ids: S44380-S44419 (moved from S44300-S44339, which PR 135 reserved first).

## Why

The frames known for product lists (S43860 on main; S44100 in PR 130, pending, named only) are
quasi-polynomial at best, because of the depth of the Pauli splitting. Numerically, a list of
product states that uses only $|0\rangle$ and $|+\rangle$ is itself well conditioned:
$\log(1/\lambda_{\min})/\log k$ stays below $\log_2(2+\sqrt2)\approx1.77$, the value of a subcube
(scratch probe over balls, slices and local search, $n\le16$). If true in general, the list is its
own polynomial frame.

## Method

Two letters per block. For blocks $B_j$ with two letters $e_{j,0},e_{j,1}$ of overlap modulus at
most $a$, the Gram entry of $\psi_x,\psi_y$ factors over blocks. On one block,
$\begin{pmatrix}1&z\\\bar z&1\end{pmatrix}=(1-|z|)I+|z|\,\omega\omega^*$. So the Gram quadratic
form of $S$ is $(1-|z|)$ times the sum of the forms of its two halves, plus $|z|$ times the form
of their merged projection. The form is diagonal over the points of the merged set. Induction on the
number of blocks with $h(k)=k^{-2}$ reduces everything to one $2\times2$ determinant:
$1+2/(s(1-s))\ge9\ge(a/(1-a))^2$.

Target: $\lambda_{\min}\ge k^{-2}$ for every such list, so HF holds with the list as frame,
$\tau_{\rm stab}\le k^3$.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 proof written (`01-two-letter-lists.md`): $\lambda_{\min}\ge k^{-2}$ for letters of overlap at most $\frac34$; card S44380 (proved). Referee pending.
