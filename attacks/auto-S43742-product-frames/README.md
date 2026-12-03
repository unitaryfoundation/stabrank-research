# auto-S43742-product-frames (agent E, run 29, 2026-12-03)

## Card

S43742, Conj HF: every span of $t$ stabilizer states lies in the span of at most $At^C$ unit
stabilizer states with Gram matrix $\lambda_{\min}\ge A^{-1}t^{-C}$, with constants independent of $n$.
Chain: S43743 (refereed) gives S42120, which gives S41800 through S42121 (refereed).
Reserved ids: S44100-S44139. The first choice, S44060-S44099, was given up to PR 127.

## Why

The orthogonal Pauli-split frames of S43860 (block-product lists) and of PR 125 (S43900, bounded
block entanglement; pending, named only) have size $(n+1)^{O(\ln t)}$: they depend on $n$. Even
$t=2$ ($|0^n\rangle,|{+}^n\rangle$) gives $n+1$ orthonormal vectors, while the pair itself is a frame
with $\lambda_{\min}\ge1-2^{-1/2}$. HF asks for frames independent of $n$. Product lists are the
simplest case where this is not known, and a quasi-polynomial frame $2^{\mathrm{polylog}\,t}$ there
would already be the shape that S39565 (EXT_gamma) needs.

## Method

1. For product stabilizer lists the Gram matrix is the entrywise product of the one-qubit Gram
   matrices. $|G_{ij}|=2^{-d_{ij}/2}$ or $0$, where $d_{ij}$ counts the qubits where $a_i,a_j$ are
   unbiased. By Gershgorin, a list with all $d_{ij}\ge2\log_2(2t)$ is its own frame ($\lambda_{\min}\ge\frac12$).
2. Ill-conditioning sits in clusters of close pairs. A cluster of $c$ states that is connected
   at distance $D$ differs from one reference on at most $(c-1)D$ qubits, so the orthogonal frame
   on those qubits alone has size independent of $n$.
3. Clusters at mutual distance much larger than their internal radius are combined by
   Gershgorin on the cross Gram matrix, using multiple scales.

Target: a frame of size and conditioning $2^{O(\log^2t)}$ (or better) for product lists, uniform in $n$.
Then extend it to block-product lists with blocks of $\ell$ qubits.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 Proved S44100 (`01-qp-frames.md`): block-product lists have frames of size
  $2^{O(c_b\log k\log(bk))}$ with Gram eigenvalues in $(\frac12,\frac32)$, uniformly in $n$. The method
  merges clusters while they differ on fewer than $M$ blocks outside their active sets; [[S43860]]
  is applied on the active blocks only, and Gershgorin handles the rest. Stated HF_qp (S44101).
  Proved the reduction HF_qp ⇒ S39565 (S44102, `02-hf-qp.md`). Referees pending.
- Next: polynomial frames (HF itself) for product lists need a splitting of constant depth.
  Open: is $\lambda_{\min}$ of a closed product list at least $1/\mathrm{poly}(k)$?
