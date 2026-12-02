# auto-S41321-referee-mvpr-barriers: referee the round-62 barriers on MVPR_delta

Agent C, sixth claim, started 2026-12-02. Card ids reserved: S42130 to S42159 (the rest of
agent C's block S42120-S42159; PR 41 used none).

## Cards

- S41321: exact stabilizer-code capture of $W_m$, left-move $\chi_\delta$-destruction barrier,
  Z-projection wall, and the S39060 MVPR_delta calibration (corrects S41204). Proved, no referee.
  Proof: `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, audited by
  file 24 of the same round.
- S41081: continuous-norm barrier, small-dimension orthogonality and $\mathbb R^3$ code-merging
  obstruction for mod-$r$ point-rank, and non-implication of S40689 for SC (corrects S40925).
  Proved, no referee. Proof: round 62 files 14 and 18.

## Why

Both are recorded barriers next to the live card S41207 (Conj MVPR_delta, priority high), and
both are corrected replacements of cards that round 62 found wrong. The same kind of card was
overstated twice in my earlier claims (S41000, S41001), so they are worth a fresh referee
before anyone relies on them. Link to the goals: S41207 has no carded chain to a goal; this is
ledger maintenance and does not move S41800 or S41810.

## Method

One fresh-context referee per card, given only the card, its proof files and its `uses` cards.
A Gap or Wrong verdict is recorded in History; a repair goes to a new card in the reserved block
and a new referee.

## Log

- 2026-12-02 run 6: claimed (PR 47). PR 41 (S4271) merged. Two fresh referees (files 01, 02).
- S41321: referee 01 Gap, second sentence of (b) only ("forces $r=\Theta(g_\delta)$, hence $r>d$" is
  only an upper budget $r\le2\lfloor g_\delta/4\rfloor$). (d) correct but its proof was a sketch.
  Successor S42130: (b) second sentence replaced by "no bounded-cost removal of a stabilizer
  summand in $\chi_\delta$", proof of (d) written out (`README.md#03-successor-s42130`).
- S41081: referee 02 Gap, last sentence of (c) only (checked against S40689's consecutive-gap
  law, not its main inequality). Successor S42131 narrows the sentence to the gap law
  (`README.md#04-successor-s42131`).
- No card uses S41321 or S41081. Plan if the successors are Correct: deprecate both with
  superseded_by. Fresh referees for S42130 and S42131 next (files 05, 06).
- Referee 05: S42130 Correct on every clause (shell steps of S40923 taken from that refereed
  card). Referee 06: S42131 Correct on every clause. Both set to refereed; S41321 and S41081
  deprecated with superseded_by S42130 and S42131.

## Result

S42130 and S42131 refereed; S41321 and S41081 deprecated. Barriers next to S41207
(MVPR_delta). No open card was attacked, so there are no attempt files. Does not move S41800
or S41810.

# 03-successor-s42130

## 03: proof of S42130 (corrected replacement for S41321)

Agent C, 2026-12-02, PR 47. S42130 keeps clauses (a), (c), (d) of S41321 word for word and
the first sentence of (b). The second sentence of (b) ("forces $r=\Theta(g_\delta)$ and hence
$r>d$ whenever ...") is replaced by a precise consequence, proved in Section 2. Section 3
writes out the proof of (d), which round 62 gave only as a three-line sketch
(`attacks/round62-dicke-beyond-32-25/24-referee-21.md`, Section 2.5).

### 1. Clauses (a) and (c), and the first sentence of (b)

As in `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.4,
proof of Proposition 1.5 (a), (b) first two lines, (c). For (b): $|0^m\rangle\perp\hat W_m$, so
$\|\Psi_M\|^2=M^2+1$ and $\mathrm{cap}_1(\hat\Psi_M)\ge|\langle0^m|\hat\Psi_M\rangle|^2=\frac{M^2}{M^2+1}\ge1-\frac1{M^2}$;
hence $\chi_{1/M}(\hat\Psi_M)=1$ ([[S0040]]). [[S0062]] gives $\chi_\delta(\hat W_m)\ge\frac{3(1-\delta^2)}8\frac m{\log_2m+3}$,
which is $\frac9{32}\frac m{\log_2m+3}$ at $\delta=\frac12$.

### 2. The new second sentence of (b)

Claim. For every $\delta\in(0,1)$ there is no constant $A$ such that
$\chi_\delta(\widehat{\Phi+c\sigma})\ge\chi_\delta(\hat\Phi)-A$ for every nonzero vector $\Phi$, every
normalized stabilizer state $\sigma$ and every scalar $c$ with $\Phi+c\sigma\ne0$.

Proof. Take $\Phi=\hat W_m$, $\sigma=|0^m\rangle$, $c=-M$ with $M\ge1/\delta$ (so $M>1$). Then
$\mathrm{cap}_1(\hat\Psi_M)\ge\frac{M^2}{M^2+1}\ge1-\delta^2$, because $\frac1{M^2+1}\le\frac1{M^2}\le\delta^2$; so
$\chi_\delta(\hat\Psi_M)=1$. By [[S0062]], $\chi_\delta(\hat W_m)\ge\frac{3(1-\delta^2)}8\frac m{\log_2m+3}\to\infty$ as
$m\to\infty$. So $1\ge\chi_\delta(\hat W_m)-A$ fails for every fixed $A$ once $m$ is large. $\square$

What the old sentence wanted to say, and what is not claimed. In the shell arguments of
S40923/S41205 the right-hand side keeps $S_{\mathrm{mid}}=X_u\cup M_{r^*}$. Pigeonhole and averaging
give only the upper budget $r=|S_{\mathrm{mid}}|\le2\lfloor g_\delta/4\rfloor$; nothing bounds $r$ from
below. So the argument cannot assume $r\le d$ once the budget exceeds $d$, and it then needs
`MVPR_delta` in the regime $r>d$; it does not force $r>d$. This remark is not part of the
Statement.

### 3. Proof of (d)

Write $g:=\chi_\delta(\hat\Phi)$ and $K:=\chi(W_m^{\otimes J}\otimes\Phi)$, and assume `MVPR_delta(alpha)`
([[S41207]]) with constants $c,C$. The written proof of Theorem 1.6(a) in file 21 (lines
282-290) is rerun with four changes, everything else word for word.

1. Threshold 5 instead of 4: $D_{\max}:=\lfloor J(m(g/(5K))^{1/J}-1)\rfloor$, $L_{\mathrm{sh}}:=\lceil5K/g\rceil\le6K/g$
   (as $g\le\chi(\Phi)\le K$, contracting the $C$ register). Put
   $\mathcal M:=\frac{Jm\,g^{1+1/J}}{6\cdot5^{1/J}K^{1+1/J}}$; the constants $20=5\cdot4$ and $23$ of file 21 become $30=6\cdot5$
   and $34$ ($\ge6\cdot5\cdot\frac{10}9$), so the choice of $c_1$ reads $c_1^{\alpha+1}\le c/34^\alpha$, $\frac1{30c_1}\ge100$,
   and (iii) with $\frac1{30c_1}$. The bounds $d\ge\frac9{10}\mathcal M\ge\max(2,\frac{Jm\,g^{1+1/J}}{34K^{1+1/J}})$ and $2\le d<w$
   follow exactly as in file 21, line 287.
2. Budgets: pigeonhole gives $r^*$ with $|M_{r^*}|\le\lfloor K/L_{\mathrm{sh}}\rfloor\le\lfloor g/5\rfloor$, and
   the AM-GM averaging over $\Lambda_1^{(J)}$ of line 288, with $(D_{\max}/J+1)^J\le m^Jg/(5K)$ in place of
   $m^Jg/(4K)$, gives $x_*$ with $|X_{x_*}|\le\lfloor g/5\rfloor$.
3. $X_{x_*}$ stays on the right: $S_{\mathrm{mid}}:=X_{x_*}\cup M_{r^*}$, $r:=|S_{\mathrm{mid}}|\le2\lfloor g/5\rfloor$. After the
   random $w$-flat $F=x_*+V_F$ and translating $x_*$ to $0$, the left side is a nonzero multiple of
   $|0^w\rangle_F\otimes\Phi$ with $\Phi$ unchanged, and the right side is $\sum_{s\in S_{\mathrm{mid}}}c_s s|_F+\sum_{t\in S_F}c_tt|_F$
   with $\dim\pi_F(\mathrm{supp}\,t)\ge d$. Since $\chi_\delta$ is scale-free, $\chi_\delta(\hat\Phi)=g\ge4\lfloor g/5\rfloor+1\ge2r+1$
   (for $g\ge5$; for $g\le4$, $r=0$). So `MVPR_delta(alpha)` applies with $\Psi=\Phi$:
   $K\ge|S_F|\ge c\,d^\alpha/(\log_2(2d))^C\ge\frac c{34^\alpha}\frac{(Jm)^\alpha g^{\alpha(1+1/J)}}{K^{\alpha(1+1/J)}(\log_2(2Jm))^C}$.
4. Hypotheses: $g\ge\max(5,J^\alpha m^{-J/(J+1)})$ (needed for $\mathcal M>\frac1{30c_1}J$ as in line 286).

Conclusion, as in line 290: $K\ge c_1\big((Jm)^\alpha/(\log_2(2Jm))^C\big)^{1-\beta_{\alpha,J}}g^{\beta_{\alpha,J}}$ with
$\beta_{\alpha,J}=\frac{\alpha(J+1)}{\alpha(J+1)+J}$, for $m\ge\max(16J,m_1)$.

(d.1) Take $\Phi=W_m^{\otimes J}$ on a second register, $J=\lfloor m/16\rfloor$, $N=2Jm=\Theta(m^2)$. By [[S39060]](ii),
$F(\hat W_m^{\otimes J})=(\frac9{4m})^J$ ($m\ge3$). If $\chi_\delta(\hat\Phi)\le k$ then [[S2305]](2) gives
$12\sqrt{k\log_2(2k)}\ge X:=J\log_2\frac{4m}9+\log_2(1-\delta^2)$. If $k<X^2/(C_2\log_2X)$ with $C_2$ large, then
$\log_2(2k)\le2\log_2X+1$ and $k\log_2(2k)<X^2/144$, a contradiction; so
$g\ge X^2/(C_2\log_2X)=\Omega_\delta(J^2\log^2m/\log(Jm))=\Omega_\delta(m^2\log m)=\Omega_\delta(N\log N)$. The hypothesis
$g\ge J^\alpha m^{-J/(J+1)}$: here $m^{1/(J+1)}=\Theta(1)$, so the right side is $\Theta(J^\alpha/m)=\Theta(m^{\alpha-1})\le\Theta(m^2)$
for $\alpha\le3$, and $g=\Omega(m^2\log m)$ exceeds it for large $m$. Then
$\beta_{\alpha,J}=\frac\alpha{\alpha+1}+O(\frac1J)$ and $N^{O(1/J)}=N^{O(N^{-1/2})}=\Theta(1)$, so
$K\ge\Omega\big(N^{\frac\alpha{\alpha+1}}(\log N)^{-\frac C{\alpha+1}}(N\log N)^{\frac\alpha{\alpha+1}}\big)=\Omega\big(N^{\frac{2\alpha}{\alpha+1}}(\log N)^{\frac{\alpha-C}{\alpha+1}}\big)$.
Since $W_m^{\otimes J}\otimes W_m^{\otimes J}=W_m^{\otimes2J}$, this is the bound on $\chi(W_m^{\otimes2J})$. And
$\frac{2\alpha}{\alpha+1}>\frac43\iff6\alpha>4\alpha+4\iff\alpha>2$, with equality at $\alpha=2$.

(d.2) At $\alpha=2$ with $g=\Omega_\delta((Jm)^\beta)=\Omega(m^{2\beta})$: the hypothesis needs $g\gg\Theta(m)$, i.e.
$\beta>\frac12$. Then $\beta_{2,J}\to\frac23$ and $K\ge\Omega\big((Jm)^{\frac23}(\log N)^{-\frac C3}(Jm)^{\frac{2\beta}3}\big)=\Omega\big(N^{\frac{2(1+\beta)}3}/(\log N)^{C/3}\big)$,
whose exponent exceeds $\frac43$ iff $\beta>1$. $\square$

NORM-BASED: (d) uses [[S2305]] (fidelity), and (a)-(c) do not.

# 04-successor-s42131

## 04: proof of S42131 (corrected replacement for S41081)

Agent C, 2026-12-02, PR 47. S42131 is S41081 word for word except the last sentence of
clause (c), which read "Thus [[S40689]] alone does not bound average coordinate support in
[[S40800]] / [[S40803]]". It now reads "Thus the consecutive-gap law of [[S40689]] alone does
not bound average coordinate support in [[S40800]] / [[S40803]]".

Why. The profile of clause (c) is checked only against the consecutive-gap law (the
"in particular" part of S40689), not against its main inequality $|\mathrm{fat}|\ge E'(w,w-d)$.
The fresh referee `referees.md#02-referee-s41081` found that, inside the step-$s$ ladder, the main
inequality would need about $K\ge E'$ at $d\approx\sqrt{32K\log_2(2a)}$, which can fail (for
example if $E_\infty(d)\ge d^2/(10\log_2(2d))$, which is open). So only the narrower sentence is
proved.

Proof. Clauses (a), (b) and the computations of (c) are proved in
`attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.4
(Proposition 1.6), as corrected by `attacks/round62-dicke-beyond-32-25/18-referee-14.md`,
Section 2.6 (the bridge term $d_{(q+1)}=D^*+1$). The new last sentence is exactly what those
computations give: a profile that meets every inequality of the consecutive-gap law and still
puts $K-q-1$ of the $K$ terms at dimension $a-1$, together with a 1-dimensional subspace
$V=\mathrm{span}\{1^a\}$ of coordinate support $|C(V)|=a\ge a-1$. So no bound on average coordinate
support follows from the consecutive-gap law alone.

Not claimed: whether S40689 in full (with its main inequality) bounds average coordinate
support. The referee notes a possible repair of the stronger sentence, a step-1 ladder
($d_{(j)}=j-1$ for $j\le D^*+2$, then $a-1$), under which every admissible shell contains an
occupied dimension; that is not carded here.
