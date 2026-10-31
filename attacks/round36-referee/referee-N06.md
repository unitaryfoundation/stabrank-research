# Referee N06: S2660-S2669

Round 36, group A. Proof file: `attacks/round31-argon/19-top-shell-valuation-induction.md`.

Independence. File 47 and every referee file stayed closed. No History of a batch card was read. One disclosure: a card-printing command showed the History of S2346 (outside the batch), and `W3-D-note.md` section 2, while I was checking S4060. Both mention the $D_k$ problem and S2669(2). So the $D_k$ finding on S2668 is not fully independent. I re-derived it from S0041, S0047 and `attacks/round24-k5/04-slack.md` Theorem 4.2 and Corollary 4.3.

Notation below: $E:=E_{\max}$, $T_{e}:=T_{=e}(x)$, $U:=U_{\le T_*}$.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2660 | Correct | yes | Reduction mod $\varpi$ gives even multiplicity off $U$; (2) is parity; in (3), $\lvert L\rvert2^{T_*}<\frac12\lvert A_l\rvert$ and one proper partner would leave half of $A_l$ in the support. |
| S2661 | Correct | yes | Normalized coefficients give both congruences; the parity laws follow from $\Sigma_e\equiv\lvert T_e\rvert$ mod $\varpi$. Every clause matches the proof. |
| S2662 | Wrong | no | Branch C has a stray $\varpi^{-1}$; the proof gives a different congruence. Explicit web: $v_\varpi(\Sigma_3)=2$ while the sealed left side is the unit $i$. |
| S2663 | Correct | yes | The definitions give the depth drop and the pointwise formula; the inclusion needs only S2662(3), which stands. |
| S2664 | Minor | yes | Telescoping, parity and the mod-$\varpi^3$ law check. $\Sigma_{e-1}^{\mathrm{eff}},\Sigma_{e-2}^{\mathrm{eff}}$ are undefined when $e\le e_{\mathrm{sh}}+2$; read them as depth shells of $c^{(e)}$. |
| S2665 | Correct | yes | Depth never increases, so the shells are disjoint inside $H_{\ge e-2}$; the inclusions follow from S2664(3) for $e\ge e_{\mathrm{sh}}+3$. |
| S2666 | Minor | yes | Both clauses hold. The proof omits $\lvert T_{\mathrm{deep}}(x)\rvert\le2$ (S2240(2), S2342(2) repair it); "lower shell" must mean $e_{\mathrm{sh}}<e'<e$. |
| S2667 | Correct | yes | (1) is S2666(2) plus parity; (2) the change is $c_{l_*}\Psi_{\mathcal K}$; (3) $\Psi_{\mathcal K}\equiv0$ removes a piece from a rank-attaining decomposition. |
| S2668 | Wrong | no | $\chi(D^n_k)\ge\lvert L\rvert$ fails at $n=18$, $k=3$: $\lvert L\rvert=816$, $\chi\le408$. The $\Omega$ rate is false with S0041's $D_k$. $\lvert H_{\max}\rvert\ge2$ drops a hypothesis. |
| S2669 | Minor | yes | (1) is S2665 at $e_{\mathrm{sh}}=0$. (2) needs S4060, not sealed S0052, with $a_2=a_N$ by S3906. The closure clause is in S4060's proof, not its Statement. |

## 2. Clauses that stand

**S2662.** All of it except one congruence.

- Stands: clause 1; the "exactly one" trichotomy; Branch A with its "in particular"; Branch B; in Branch C, $v_\varpi(\Sigma_E)=2\iff\tau_{l_2}=+\tau_{l_1}$ and the "forces" conclusion; clause 3.
- Falls: only the left-hand condition of Branch C, $\varpi^{-1}\Sigma_{E-1}+\varpi\lvert T_{E-2}\rvert\equiv\varpi\pmod{\varpi^2R}$.
- Successor text: replace it by $\Sigma_{E-1}+\varpi\lvert T_{E-2}\rvert\equiv\varpi\pmod{\varpi^2R}$. Everything else can be copied.

**S2668.**

- Stands: with $a_1,a_2$ read as $a_N$ and $D_k$ as in S0041, $\Lambda_k\subseteq\mathrm{cl}_k(U)$ with no exceptional set, and $M\ge\lvert L\rvert\ge\binom nk/D_k(T_*)$. Clause 2 stands in full, in fact with degree $\le2$.
- Stands if restricted: $\chi(D^n_k)\ge\lvert L\rvert$ only for $M=\chi(D^n_k)$. At $T_*=O_k(\log n)$ the rate is $\Omega_k((n/\log n)^k)$. So $M=o((n/\log n)^k)$ forces $E\ge3$ at that $T_*$.
- Falls: $\chi(D^n_k)\ge\lvert L\rvert$ for general $M$; the rate $(\log n)^{\lfloor k/2\rfloor}$.
- Not proved, truth unknown: the "In particular" at $o(n^3/\log n)$ and $o(n^5/\log^2n)$, and $\lvert H_{\max}\rvert\ge2$.

## 3. `uses` corrections

Listed but not invoked in the proof. Cards marked (via) are reached only through another listed card. S0001 and S0041 are kept everywhere for notation.

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S2660 | none | S0164, S0165, S2400, S2500; S2240 for the symbol $R$ only |
| S2661 | none | S2240, S2400, S2500 |
| S2662 | none | S2240, S2400, S2401 |
| S2663 | none | S2240; S2660, S2661 (via S2662) |
| S2664 | none | S2240 |
| S2665 | none | S2240, S2400, S2401; S2660-S2663 (via S2664) |
| S2666 | none | S2343, S2400, S2401, S2663 |
| S2667 | none | S0164, S0165, S2240; S2342, S2661 (via S2666) |
| S2668 | S0620 (threshold of 04 Theorem 4.2, below sealed S0052's); S3906-type reading of $a_1,a_2$ | S0164, S0165, S2140, S2142 |
| S2669 | S3906 ($a_2=a_N$) | S2140, S2240, S2342, S2343; S2400 (only in a remark that is not needed); S0052 (via S4060); S2660-S2663 (via S2664) |

## 4. Notes

**S2660.** $\mathrm{Ov}_m$ is defined in no card I opened. I read it as "in at least $m$ flats", the only reading under which (2) parses. In (3): $\dim A_l\ge T_*+\lceil\log_2(\lvert L\rvert+1)\rceil+1$ gives $\lvert A_l\cap U\rvert\le\lvert L\rvert2^{T_*}<2^{\dim A_l-1}$. With at most one partner and no containment, $P_{\max}|_{A_l}=1$ on at least half of $A_l$, a contradiction. No minimality is used.

**S2661.** $\varpi^Ec_l\equiv\varpi^{E-e_l}$ mod $\varpi^3$ holds for every $l$, since $E\ge e_l$. Signs are harmless: $-\varpi\equiv\varpi$ mod $\varpi^2$ and $-\varpi^2\equiv\varpi^2$ mod $\varpi^3$. A piece with $c_l=0$ cannot be normalized, so the card excludes it; such a piece has no effect.

**S2662 (counterexample).** Take any $k\ge1$, $n=k+1$, $T_*=k$. Put $\mathbf 1_{\Lambda_k}=\sum_{y\in\Lambda_k}\delta_y+\varpi^{-3}s_1+\varpi^{-3}s_2+\varpi^{-2}s_3+\varpi^{-2}s_4$ with $s_1=s_2=1$, $s_3=i$, $s_4=-1$ on the whole cube.
- The web vanishes: $\varpi^{-3}=-(1+i)/4$ and $\varpi^{-2}=-i/2$, so $2\varpi^{-3}+\varpi^{-2}(i-1)=-(1+i)/2+(1+i)/2=0$.
- Hypotheses: $L$ is the points, $H$ the four cube pieces of dimension $n>T_*$. All $r_l=0$, so all are normalized. $E=3$, $H_{=2}=\{3,4\}$, $H_{=1}=\emptyset$. $x=0\notin U=\Lambda_k$, $T_{\max}(x)=\{1,2\}$.
- Failure: $\Sigma_3(0)=2$, so $v_\varpi=2$ and $\tau_2=+\tau_1$. But $\Sigma_2(0)=i-1=i\varpi$, so $\varpi^{-1}\Sigma_2(0)+0=i$, a unit, not $\equiv\varpi$ mod $\varpi^2$. The sealed $\iff$ fails. The corrected form holds: $i\varpi\equiv\varpi$.
- Distinct pieces, if wanted: use $s_2=(-1)^{x_1}$ and add point masses at every $y$ with $y_1=1$. Then $x=0$ still works.
- Source of the slip: the proof correctly has $\varpi\Sigma_{E-1}+\varpi^2\lvert T_{E-2}\rvert\equiv\varpi^2$ mod $\varpi^3$, and Theorem 3.1 divided the two terms by different powers.

**S2663.** Immediate. Its only input from S2662 is clause 3, which stands. Clause 3 uses Branch B and the "forces" part of Branch C, not the false congruence.

**S2664.** Checked: $s_l^{(e)}=\omega_l^{(e)}s_l$ makes $(c_l^{(e)}-c_l^{(e-1)})s_l=\varpi^{-e}s_l^{(e)}$, so (1) telescopes. Steps $e$ and $e-1$ send pieces to depth $\le e-3$ and $\le e-4$, so the depth-$(e-1)$ and depth-$(e-2)$ sets of $c^{(e)}$ equal $H_{=e-1}^{\mathrm{eff}}$, $H_{=e-2}^{\mathrm{eff}}$, with the same coefficients. That gives the congruence. Repair: at $e\le e_{\mathrm{sh}}+2$ the run does not define those symbols, so define them from $c^{(e)}$ by the same formula. This arises only for $e_{\mathrm{sh}}\ge1$. Route remark "$e'\in\{e+3,e+6,\dots\}$" is false (the drop is at least 3) but is not sealed.

**S2665.** "Step-$e$ shells" must mean depth sets of $c^{(e)}$, since the run stops at $e_{\mathrm{sh}}+3$. By the S2664 note these agree with the S2664 shells.

**S2666.** Repair for $x\notin U\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$, at all levels $e$: $\lvert T_{\mathrm{deep}}(x)\rvert=1$ is impossible by S2240(2). A 2-cell meeting $\mathcal K$ has equal depths and is an edge, so S2342(2) gives $\Psi_{\mathcal K}(x)=0$. For the second locus, "two deepest" must exclude any other active piece of depth $\ge e$; the proof's reduction mod $\varpi^3$ then works. In clause 2 the difference bound is also immediate from normalization: $c_l-c_{l'}=\varpi^{-(E-3)}(r_l-r_{l'})$. Only S2662(1) and Branch A are used.

**S2667.** The setting must include $E\ge e_{\mathrm{sh}}+3$ from S2666(2), so that $H_{\max}$ is normalized; "$E\ge3$" alone with $e_{\mathrm{sh}}\ge E$ would leave it unnormalized. Clause 2's parenthetical reads "meets" as "$\bigcup_{l\in\mathcal K}A_l$ meets". Then parity excludes $\lvert T_{\max}\rvert=3$ and clause 1 applies.

**S2668 (counterexample and gaps).** Take $k=3$, $n=18$, $N=816$, $a_N=10$, $T_*=a_N-1+\lceil15/2\rceil=17$. Decomposition: the 816 point masses on $\Lambda_3$, plus $1\cdot\mathbf 1$ and $(-1)\cdot\mathbf 1$ on the cube of dimension $18>17$.
- Then $E=0\le2$ and $\lvert L\rvert=816$, and no minimality is assumed.
- Upper bound: pair the coordinates as $P_j=\{2j-1,2j\}$. Each $y\in\Lambda_3$ has a least $j$ with $\lvert y\cap P_j\rvert=1$ (weight is odd). Swapping inside $P_j$ is a fixed-point-free involution, and each orbit is a 1-flat. So $\chi(D^{18}_3)\le408<816$. If $a_2$ is read otherwise, any large $n$ works, as $a_2=O(k\log n)$.
- Rate: $D_k(T_*)\ge\binom{T_*}k$ and $T_*\ge\log_2\binom nk$, so $\binom nk/D_k(T_*)=O_k((n/\log n)^k)$ at every admissible $T_*$. This is not $\Omega_k(n^k/(\log n)^{\lfloor k/2\rfloor})$ for $k\ge3$. 04 Corollary 4.3 itself says $(n/\log n)^5$.
- The route's formula for $D_k$ is credited to S2140, which does not contain it. A $T$-subcube holds $\binom Tk$ layer points, so it is no capacity.
- $\lvert H_{\max}\rvert\ge2$: the proof assumes $\dim A_{l_1}>T_*+\lceil\log_2(\lvert L\rvert+1)\rceil$, which is not in the card. Adding $\varpi^{-E-1}(\mathbf 1_A-\mathbf 1_{A_0}-\mathbf 1_{A_1})$, with $A$ a $(T_*+1)$-flat split into $T_*$-flats, gives $\lvert H_{\max}\rvert=1$ at cost 3. So the clause is false unless no such small $M$ exists, which is open.
- Clause 2: digit 0 of each $g_l\tau_l$ is constant, $2\equiv\varpi^2$, $2\varpi\equiv0$ mod $\varpi^3$. So digit 2 is $\mathbb F_2$-affine in $\lambda_l,q_l$. The route's expansion is wrong mod $\varpi^4$, but mod $\varpi^3$ suffices.

**S2669.** The proof's "apply S0052" is not S0052 as sealed, since $\widetilde G_H^{(2)}$ is no exact decomposition. Repair: with $X=U\cup E_{\mathrm{strat}}$ and $\rho=\mathbf 1_{\Lambda_k}-\widetilde G_H^{(2)}$, S0052 applied to $\widetilde G_H^{(2)}+\sum\rho(x)\delta_x$ gives $\Lambda_k\setminus\mathrm{supp}\,\rho\subseteq\mathrm{cl}_k(\mathrm{supp}\,\rho)\subseteq\mathrm{cl}_k(X)$, so $\Lambda_k\subseteq\mathrm{cl}_k(X)$. The inequality is S4060 at $e=2$, $\mathcal F=\{A_l\}_{l\in L}$. The sentence on $\lvert T_{\ge3}(x)\rvert\le1$ needs only $\mathcal E_2\subseteq\mathrm{Ov}_2(H_{\ge3})$. This verdict rests on S4060, which is still unrefereed (batch N15).

**Consequences of the two Wrong verdicts** (from the `uses` column of `INDEX.md`).
- S2668: its only users are the deprecated S2670, S2671, S3102, so refuting it costs nothing live.
- S2662: live users are S2663-S2667 and S2669, and all their proofs use only the parts that stand. A successor with the corrected Branch C is a drop-in. Deprecated S2670, S2671 also list it; I did not check them.

## 5. Flags outside the batch

- S4060: its Statement gives only the inequality, while S2669(2) also needs the closure, which is only in its proof.
- S4060, S3906: their threshold $T(e)$ can lie below sealed S0052's $\log_2N+\frac k2(e+3)$; they rest on 04 Theorem 4.2 and S0620, not on S0052's wording.
- S3906: it names S2865, S2705, S2669 for the reading of $a_2$. S2668 also uses $a_1,a_2$; any successor should write $a_N$.
- S2342 and S2240 do not define $\mathrm{Ov}_m$, nor does any other card I opened; a definition card would help.
