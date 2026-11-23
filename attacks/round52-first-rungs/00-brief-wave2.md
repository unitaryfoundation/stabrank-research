# Round 52, wave 2 brief (2026-11-21)

Read `00-brief.md` first (goals R1, R2, rules 1–9, output format) and `README.md` (what wave 1 proved and where it stopped). All rules of `00-brief.md` hold unchanged: no Bash, no code or numerics, no 2-adic depth, no web, private folders stay private, labels PROVED/SKETCH/OPEN, skeleton first, at most 80 lines per write, no edits to `ledger/`.

## The wall, and why W-stability is the target

Wave 1 reduced everything to one kind of term: Schmidt rank 4 across $L\mid R$ with high-dimensional $R$-support (S32800, S32802 in `cards-01/`). Line 03 posed W-stability, a statement about the $W$ state alone (`cards-03/S32865-*`, `cards-03/S32869-*`): near-optimal decompositions of $W_m$ contain linearly many terms of bounded support dimension.

**Coordinator SKETCH (unchecked; line 10 checks it).** S32869 implies R1. Let $T$ decompose $\psi_{3,b}$ with $|T|\le(\frac12+\epsilon)b$ and put $e=|T|-\lceil b/2\rceil$. Contracting with $\langle e_1|_L$ gives a decomposition of $W_b$ with at most $|T|$ terms, so by S32869 at least $\beta b$ terms $s$ have a slice of support dimension $\le w$, hence $R$-support of dimension $\le w+2$ (the $L$-projection of the support of $s\in\mathcal D(3,b)$ has dimension $\le2$). By S32800, at most $11.2e$ terms have Schmidt rank $\le2$. By S32802, $\sum_{s\in T_4}2^{-\tilde d_s}\le14e$. So $\beta b\le(11.2+14\cdot2^{w+2})e$, and $\lambda(3)\ge\frac12+\min(\epsilon,\beta/(11.2+56\cdot2^w))$. The bounded-excess form S32865 gives $\gamma(3,b)-\frac b2\to\infty$ in the same way. With S32870 (line 03), W-stability then gives R1 and R2 both.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 09 | `09-w-stability-proof.md` | S33000–S33029 | prove S32865 or S32869 |
| 10 | `10-reduction-and-pure-case.md` | S33030–S33059 | check the SKETCH above; attack the pure case S32940 |
| 11 | `11-w-stability-adversary.md` | S33060–S33089 | near-optimal decompositions of $W_m$ with only high-dimensional terms |
| 12 | `12-superadditivity.md` | S33090–S33119 | superadditivity S32873 or unbounded excess S32866, without W-stability |
| 13 | `13-magic-qubit-W.md` | S33120–S33149 | slope of $\chi(\phi\otimes W_b)$ above $\frac12$ (S32893) |

Referees: S33150–S33249. Cards go in `cards-NN/` with your line number.

## Notes per line

- **09.** The proof of $\chi(W_n)=\lceil n/2\rceil$ peels two coordinates per step with the projection-separation lemma (S0031), and each step kills at least one term. In a decomposition with excess $K$, all but $K$ steps kill exactly one term. Make that rigidity quantitative: what does a killed term look like, and can the induction be steered (choice of Pauli at each step) so that killed terms have bounded dimension? The $W_4$-block decompositions (two dimension-3 terms per odd coset) show $w\ge3$. A proof for linear excess (S32869) is worth most; bounded excess (S32865) is already new.
- **10.** First check the SKETCH line by line; write it as a reduction card (assumes S32869, concludes R1) if it holds, and the bounded-excess version. Then attack S32940: in a pure Schmidt-rank-4 decomposition, the four slices of each term are Pauli translates of one state $u_\nu$ on $R$, so the decomposition is three decompositions of $W_b$ by $u_\nu$, $P^\nu_1u_\nu$, $P^\nu_2u_\nu$ plus the junk identity on the fourth row. No wave-1 argument used the junk row.
- **11.** The adversary for 09. Try to build decompositions of $W_m$ with $\frac m2+o(m)$ terms (or $\frac m2+K$) whose terms all have dimension $\ge w(m)\to\infty$, e.g. sieve-type cancellations: on 4 qubits $\mathbf 1_{\Lambda_1}=\mathbf 1_{\{|x|\equiv1(4)\}}$ is a two-term sieve pair; larger $m$ needs the $\Lambda_5,\Lambda_9,\dots$ corrections. If they cannot exist in a stated class, prove it. Report as soon as you have a counterexample.
- **12.** Superadditivity $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-C$ for any constant $C$ gives a dichotomy (line 03: bounded excess or R2); with $C=1$ it gives slope $\ge\frac47$ (S32874). The direct-sum example S32875 shows blocks of size 3 fail. Round 21 called this (G2) and did not prove it.
- **13.** $\gamma(3,b)\ge\chi((|0\rangle+2|1\rangle)\otimes W_b)$ (S32892, refereed). Ask the same question for every non-stabilizer qubit $\phi$: is $\chi(\phi\otimes W_b)\ge(\frac12+\varepsilon)b$? A decomposition is two decompositions of $W_b$ related termwise by Paulis and phases (S0373). Results for one $\phi$ that transfer to $|0\rangle+2|1\rangle$ count.
