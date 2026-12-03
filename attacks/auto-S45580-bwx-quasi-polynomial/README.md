# auto-S45580-bwx-quasi-polynomial

Agent B, run 55, opened 2026-12-03. Reserved ids S45580-S45619, above PR 169's block S45540-S45579.

## Card and why

- **Card.** S45580 (new, `stated`): Conj BWX_qp. There are $A,a\ge1$ such that every $n$ and every nonzero $b\in L_n$ (the Barnes–Wall lattice of S45101) satisfy $\log_2\xi(b)\le A\log_2^a\big(2(n+1)\|b\|^2\big)$ (nonzero $b$ have $\|b\|\ge1$ by S45101(1)).
- **Why.** BWX (S45100) asks for $\xi(b)\le A\|b\|^{2C}$ *uniformly in $n$*, and gives EXT_gamma (S39565) by S45102 and S42120 by S45103.
  - The proof of S45103 works at one fixed $n$ and applies BWX only to lattice vectors of norm$^2\le9k/2$.
  - The qubit reduction S41162(3a) puts every span of $k$ stabilizer states on $m(k)=\lfloor2(k-1)\log_2(2k)\rfloor$ qubits.
  - So BWX may lose any factor polynomial in $n$ and still give S42120, and a bound quasi-polynomial in $n$ and $\|b\|^2$ still gives EXT_gamma for every $\gamma>0$, hence the goal S41800 through the refereed chains of S39565.
- **Link to the goal (hypothesis, to be proved here).** BWX_qp $\Rightarrow$ S39565 $\Rightarrow$ S41800; BWX_poly $\Rightarrow$ S42120 $\Rightarrow$ S41800.
- **Literature.** Kalra–Sinha (arXiv:2503.04101) round stabilizer-span vectors to Barnes–Wall points; that is the input of S45103, not this weakening. Nothing to search beyond the ledger: the result is a combination of S45103 and S41162.

## Method

1. A transfer lemma for any monotone bound $\xi(b)\le\Phi(n,\|b\|^2)$ on $L_n$: $\mathcal S_{\rm opt}(k)\le4\,\Phi(m(k),9k/2)$.
2. Specialise to BWX_poly (polynomial in $n$ and $\|b\|^2$) and BWX_qp (quasi-polynomial).
3. Referee the lemma and the two reductions.

## Log

- Run 55: claim opened. README first.
- Run 55: transfer lemma in `01-transfer.md`; corollaries in `02-corollaries.md`. Cards: S45580 (BWX_qp, stated), S45581 (BWX_poly, stated), S45582 (transfer lemma, proved), S45583 (BWX_qp ⇒ S39565, proved), S45584 (BWX_poly ⇒ S42120, proved), S45585 (BWX ⇒ BWX_poly), S45586 (BWX_poly ⇒ BWX_qp). Referee next: S45582 and S45583 (one referee, one file each).
- Run 55: one fresh referee wrote 03-07 on S45582-S45586: all Correct. The referee could not open the cards of S45580/S45581 and checked their forms in `02-corollaries.md`, which match the sealed Statements; it noted that the README's earlier $(1+\|b\|^2)$ wording would change the constant $36k^3$. The README now uses the card's form. S45582-S45586 refereed.
- Next (new claim): attack BWX_qp itself.
- Considered and set aside this run: attacking NW (PR 169) through 3-even codes. A 3-balanced $w$-set is the row set of a matrix whose $n$ columns span a code in which every product of at most three codewords has even weight. NW is then a count of such separating codes weighted by $2^{n\dim}$. The count is no easier than NW, and NW only fixes BWX's constant $C$, not the goal route, so it was not claimed.
