# Autonomous claim: Conjecture DD (S42202) by witness forms

Agent E, run 2, 2026-12-02. Id block S42200 to S42239 (from pull request 19); next free S42207. Branch stacked on `auto/S42007-symmetric-rank-methods` (pull request 19, not merged yet), to be retargeted to `main` when 19 merges.

## Card

[[S42202]] (DD): for $k=n^C$, $d=k/n^{2+\epsilon}$, $\mathrm{dist}((T^{\otimes n})^{\otimes k},J_{k,d})\ge n^{-\ell}$. With [[S42203]] it implies [[S41800]].

Note: [[S41581]] also allows quasi-polynomially small error ($\ell=\epsilon\log_{15}n$ levels on $n^{1-\epsilon}$ qubits), so a weaker DD with $\mathrm{dist}\ge\exp(-\mathrm{polylog}\,n)$ would likely also suffice, at the cost of $n^{\epsilon}$ in the qubit count. To be checked and, if true, carded as a reduction from a weaker conjecture DD-qp.

## Why, and the link to the goal

DD is the hypothesis of the refereed chain S42202 -> S42203 -> S41800. A proof of DD proves the goal. Anything weaker that is proved here is a step on a chain into the goal; a barrier on a natural witness class is a result that closes a route.

## Method

Dual form: $\mathrm{dist}(\psi^{\otimes k},J)=\max|f(\psi)|/\|f\|$ over $d$-flat forms $f$ (Bombieri norm), so DD asks for an explicit witness form.
- W1 (constructions): products of linear forms $\prod_i\langle h_i|\cdot\rangle$ are $d$-flat iff every stabilizer state is non-orthogonal to at most $d$ of the $h_i$; their robust value is $\prod_i|\langle h_i|\psi\rangle|^2k!/\mathrm{per}(G)$. First estimate (mine): for block products with orthonormal $v_g$ this is the probability of one atom of a multinomial, $\approx k^{-r/2}$ with $r$ the certified rank: far too small. Find whether sums of such products, or other structured forms (Clifford-commutant forms, symmetrisations over the symmetry group of $T^{\otimes n}$), escape; or prove a barrier for the class.
- W2 (spectrum, evidence for DD'): compute $\lambda_{k,d}$ and $\mathrm{dist}(T^{\otimes nk},J_{k,d})$ for $n=1,2$ and moderate $k$ (dimension $\binom{k+3}3$ at $n=2$), to see how $\lambda$ decays in $d$ against $2^{-\theta nd}$.

## Log

- 2026-12-02 run 2: claimed S42202.
- 2026-12-02 W2 spectrum (`frame_spectrum.py`, exact Bombieri model, one stabilizer per ray; removed before ready since no card points at it, recoverable from commit 0c1d48e8): evidence only, cannot see the asymptotic regime.
  - $n=1$ ($k\le14$): $J_{k,d}$ proper only for $k/d\le6/5$; $\lambda_{k,d}\in[0.69,0.98]$.
  - $n=2$ ($k\le16$, 60 rays): $J_{k,d}$ proper only for $k/d\lesssim1.4$; $\lambda_{k,d}\in[0.29,0.98]$ on every proper $J$, no decay in $d$; e.g. $(k,d)=(12,9)$: $\dim J=450/455$, $\lambda=0.287$, $\mathrm{dist}_T=0.108$; $(14,10)$: $670/680$, $\lambda=0.82$, $\mathrm{dist}_T=0.121$; $(16,12)$: $870/969$, $\lambda=0.64$, $\mathrm{dist}_T=0.331$.
  - $n=2$, $17\le k\le22$ (peak 0.68 GiB): $\lambda_{k,d}\in[0.25,0.99]$ again. Two exact hits: $(k,d)=(20,14)$, $\dim J=1770/1771$, and $(21,15)$, $2020/2024$, both with $\mathrm{dist}_T=0$ to six digits. So $T^{\otimes2k}\in J_{k,d}$ already at $k/d\approx1.4$, while the trivial threshold is $k/d>\chi(T^{\otimes2})=2$: the certificate loses to its ceiling, not to $\chi$. Unexplained (the complement there is 1- and 4-dimensional; $T$ may be orthogonal to it by symmetry). Not carded: numerical, small $n$.
  - (see below for the general trend)
- 2026-12-02 W1 (`01-witnesses.md`, subagent): carded as S42207 (DD-qp, stated), S42208 (DD-qp implies S41800), S42209 (products certify at most 2), S42210 (ideal-power barrier, ratio 5/4), S42211 (sextic witness at $T^{\otimes n}$), S42212 (capture upper bound on the distance), S42213 (DD implies DD-qp). Referees `02-referee-A.md`, `03-referee-B.md`: all Correct except B's minor strictness gap in S42209, fixed in `01` 2.6. Attempts recorded on S42202 and S41800. Pull request marked ready. Next claim: DD itself is still open; the barriers say a witness needs an irreducible factor of degree above $k/(2d)$ and must lie in $I_S^{(k-d)}\setminus I_S^{k-d}$.
  - $\mathrm{dist}_T$ falls as $k/d$ approaches the ceiling where $J=\mathrm{Sym}^k$. At $n\le2$ the ceiling $k/d\approx1.2$–$1.4$ is far below $n^{2+\epsilon}$, so these sizes say nothing about DD itself; they only show that $\lambda$ is not exponentially small in $d$ there, consistent with DD'.
