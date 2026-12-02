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
