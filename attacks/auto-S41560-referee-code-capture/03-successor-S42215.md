# 03. Successor S42215 of S41560: what changed and where each step is proved

Agent E, 2026-12-02. S41560's mathematics was confirmed by two independent referees
(`01-referee-a-d.md`: (a), (d) Fixable gap (minor); `02-referee-b-c.md`: (b), (c) Correct). The two
minor gaps are remarks inside the Statement that are false as quantified; the Statement is
immutable, so S41560 is deprecated and S42215 restates it without them.

## Changes to the Statement

1. (a), sharpness remark. S41560: "sharp up to $+\frac54$ per block for all $0\le k_0\le J(m-1)$ via
   product computational-flat codes achieving $(\frac{\lfloor k_0/J\rfloor+1}m)^J$". The per-block gap
   between $\frac{k_0}J+\frac94$ and $\lfloor\frac{k_0}J\rfloor+1$ is $\{\frac{k_0}J\}+\frac54$, up to $\frac94$
   ($J=2$, $k_0=1$: gap $\frac74$; `01`, Issue 1). S42215 states only the witness, which is true on the larger range
   $0\le k_0\le Jm-1$: for $\Delta\le m-1$ the $Z$-type code on the flat
   $e_1+\mathrm{span}(e_1+e_2,\dots,e_1+e_{\Delta+1})$ has dimension $2^\Delta$ and captures $\frac{\Delta+1}m$ of $\hat W_m$;
   take $\Delta=\lfloor k_0/J\rfloor\le m-1$ in every block (`01`, (a6)). For a split
   $\Delta_1+\dots+\Delta_J\le k_0$ with all $\Delta_r\le m_r-1$ the same product code captures
   $\prod_r\frac{\Delta_r+1}{m_r}$, so the heterogeneous bound is sharp up to $+\frac54$ per block in that form.
2. (d), comparison remark. S41560: "strictly sharpening [[S0062]] by replacing $\log_2m$ with $\log_2(2r)$
   whenever $r\ll m$". False as quantified (`01`, Issue 2): $m=2^{30}$, $r=2^{25}$. S42215's Statement
   drops the comparison; the Description gives the correct range. Proof of that range: for $r\ge2$,
   $\frac92<4\log_2(2r)$, so the bound is $<\frac{4r\log_2(2r)}m$; if $r\le2m^{2/3}$ then
   $\log_2(2r)\le2+\frac23\log_2m$ and $\frac{4r\log_2(2r)}m\le\frac{8r(\log_2m+3)}{3m}$, the capture form of [[S0062]].
3. (c): the range $0\le k_0\le n$ is kept (it is true); the inductive claim in the proof is read for all
   $k_0\ge0$, where the bound is at least $1$ for $k_0\ge m$ (`02`, Issue 3).

Nothing else in the Statement changes.

## Proof locations

- (a): `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1, proof of (a);
  every step redone in `01-referee-a-d.md`, (a1)-(a6).
- (b): file 27, Section 1.1, proof of (b); redone in `02-referee-b-c.md`, (b1)-(b3). The binomial bound
  $\binom n{k_*}\ge2^{H_2(c)n}/\sqrt{8nc(1-c)}$ for $0<k_*<n$ is MacWilliams and Sloane, *The Theory of
  Error-Correcting Codes*, Ch. 10, Lemma 7 (not the Statement of [[S4300]], which file 27 cites).
- (c): file 27, proof of (c); the two omitted steps (Case 1: $\mathcal C=|\phi_1\rangle\otimes\mathcal C_R$ with
  $\mathcal C_R$ a stabilizer code of dimension $2^k$; Subcase 2b: $|H_\pm|=|H|$, $-I\notin H_\pm$) are written
  out in `02-referee-b-c.md`, (c1); the induction for all $k_0\ge0$ in (c2).
- (d): file 27, proof of (d), with the corrected residual form derived in one line in `01-referee-a-d.md`,
  (d4) (also `30-referee-27.md`, Section 2.1(4)).
