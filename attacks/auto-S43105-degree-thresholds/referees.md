# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## 02-referee: S43107, S43109, S43111

Fresh-context referee, 2026-12-02. Proof read: README.md, section "# 01-thresholds".

### Cards used (statements checked)

- S0001: $\chi$ and $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. Submultiplicativity
  $\chi(a\otimes b)\le\chi(a)\chi(b)$ is elementary (products of stabilizer states are stabilizer).
- S0040: $F(\psi)=\mathrm{cap}_1(\psi)=\max_\phi|\langle\phi|\psi\rangle|^2$ for unit $\psi$. Matches $F_S$.
- S2301: $\xi=\Lambda_S^2$, the squared least $\ell_1$ norm over stabilizer decompositions.
- S4550 (refereed): for $\phi=T$, $r=(1/\sqrt2,1/\sqrt2,0)$, $F_T=\frac12(1+\frac1{\sqrt2})=\cos^2\frac\pi8$.
  At $\ell=n$: every $n$-qubit stabilizer state $s$ has $|s\rangle\langle s|=P_H$ with $H$ its
  signed stabilizer group, abelian, $-I\notin H$, $|H|=2^n$. So $|\langle s|T^{\otimes n}\rangle|^2
  =\|P_HT^{\otimes n}\|^2\le\cos^{2n}\frac\pi8$ for every $n$ and every $s$. Confirmed.
- S42220(1) (refereed): hypothesis $\Psi_q\ge A^{-1}\chi^{-C}$ for all unit $f$, all $n$, with
  $q>1$, $A\ge1$, $C>0$; conclusion $\chi(T^{\otimes n})\ge2^{\lambda_qn/C}$ for every $n$, $A$
  already removed. $q=2$, $C=5$ is admissible.
- S42123 (refereed): the tensor-power step; it is reused only as a technique and is redone in full
  in Proposition 1, so citing it as `related` is enough.
- S41400(1),(4): $\Psi_q$ multiplicative, $\Psi_q(T^{\otimes n})=(\frac12+2^{-q})^n$,
  $F_S^{2q}\le\Psi_q$, and $\Psi_{q_1}^{(q_2-1)/(q_1-1)}\le\Psi_{q_2}\le\Psi_{q_1}$ for $1<q_1<q_2$.
- S41480(1),(2a),(3), S42214, S42121(2): checked in the windows section below.

### Numbers

- $\cos^2\frac\pi8=\frac{2+\sqrt2}4$, so $1/\cos^2\frac\pi8=\frac4{2+\sqrt2}=2(2-\sqrt2)=4-2\sqrt2$.
- $\theta=\log_2(1.1715729)=0.1583472/0.6931472=0.2284467$; $\theta/3=0.0761489>0.07$;
  $\theta/0.07=3.263524$, so "3.2635" is correct.
- $\lambda_2=-\log_2(\frac12+\frac14)=\log_2\frac43=0.4150375$; $\lambda_2/5=0.0830075>0.07$;
  $\lambda_2/0.07=5.92911$, so "5.929" is correct.
- $\lambda_3=\log_2\frac85=0.678072$, $\lambda_4=\log_2\frac{16}9=0.830075$; $\lambda_3/0.07=9.6867$,
  $\lambda_4/0.07=11.8582$. The README's "$C_4\le11.86$" rounds up past the true threshold
  11.858 (harmless: the integer degree is 11 either way; write 11.85).

### S43107: FID_3 gives c_T >= 0.07

Step 1. $T^{\otimes n}$ is a unit vector, so FID_3 applies:
$F(T^{\otimes n})\ge A^{-1}\chi(T^{\otimes n})^{-3}$. With $F(T^{\otimes n})\le2^{-\theta n}$ (S4550 at
$\ell=n$): $\chi(T^{\otimes n})^3\ge A^{-1}2^{\theta n}$, i.e. $\chi\ge A^{-1/3}2^{\theta n/3}$. Correct.

Step 2 (removing $A$). If $\chi(T^{\otimes n_0})<2^{\theta n_0/3}$, define $\eta>0$ by
$\chi(T^{\otimes n_0})=2^{(\theta/3-\eta)n_0}$. Submultiplicativity gives
$A^{-1/3}2^{\theta mn_0/3}\le\chi(T^{\otimes mn_0})\le2^{(\theta/3-\eta)mn_0}$, i.e.
$\eta mn_0\le\frac13\log_2A$, false for $m$ large (for $A=1$ already at $m=1$). Correct.

Step 3. $\theta/3>7/100$, so $2^{\theta n/3}\ge2^{7n/100}$. The Statement (every $n\ge1$) matches
S43105 exactly, and assumes/concludes match S43106 and S43105. `uses` [S0001, S0040, S4550] is
complete for the argument as written.

Verdict: Correct.

### S43109: SRE_5 gives c_T >= 0.07

S43108 is word for word the hypothesis of S42220(1) at $q=2$, $C=5$ (unit $f$, every $n\ge1$,
$A\ge1$, $\Psi_2$ of S41400, $\chi$ of S0001). S42220(1) then gives
$\chi(T^{\otimes n})\ge2^{\lambda_2n/5}$ for every $n$, with $A$ already removed inside S42220. The
number $\lambda_2/5=0.0830075\ge0.07$ is right. Statement matches S43105.

Verdict: Correct.

### S43111: EXT_3 implies FID_3

For unit $v=\sum_ic_i\phi_i$ ($\phi_i$ unit stabilizer states):
$1=\langle v|v\rangle=\sum_ic_i\langle v|\phi_i\rangle$, so $1\le\|c\|_1\max_i|\langle v|\phi_i\rangle|\le
\|c\|_1\sqrt{F(v)}$. Taking the infimum over decompositions, $F(v)\ge1/\xi(v)$. Correct.
EXT_3 at $k=\chi(v)\ge1$ (unit $v$ is nonzero, $\|v\|=1$) gives $\xi(v)\le A\chi(v)^3$, hence
$F(v)\ge A^{-1}\chi(v)^{-3}$, with the same $A$ and every $n$. Statement follows exactly.
Cosmetic: S43110 leaves the range of $k$ implicit (meant: every $k\ge1$), the same note the
referee of S42121 made; the proof uses only $k=\chi(v)$.

Verdict: Correct.

### Thresholds and windows

- Thresholds $\theta/D$ and $\lambda_2/C$: correct (Numbers above). For extent, S42121(2) at
  $\delta=0$, $C=3$ gives $\chi(T^{\otimes n})\ge A^{-1/3}(4-2\sqrt2)^{n/3}$, the same exponent as
  S43111 followed by S43107. Correct.
- FID floor 1 (S41480(1)). $\chi(f_{k,m})\le s=2^k$ and $F_S\le\frac1s+2^{-m}\le\frac2s$ for $m\ge k$.
  A degree-$D$ bound gives $A^{-1}s^{-D}\le2/s$ for all $k$, so $D\ge1$. Correct as stated.
- SRE floor (S41480(2a)). $\chi(f_6^{-\otimes k})\le2^k$, $\Psi_2=(65/686)^k$, so
  $C\ge\log_2(686/65)=3.39970$. Correct, but the decimal "3.40" and the window "$[3.40,5.93]$"
  round the floor up past its value; write $3.3997$ (or "$\approx3.40$").
- EXT floor (S42214). $\mathcal S_{\rm opt}(k)\le Ak^C$ against $\frac5{12}k^{1.26303}$ forces
  $C\ge\log_2\frac{12}5=1.26303$. Correct.
- Relations. $\Psi_2\ge F^4$ (S41400(4) at $q=2$; also S41480(3)): FID of degree $D$ gives SRE of
  degree $4D$, so FID_3 gives 12 and degree $5/4$ gives 5. Arithmetic correct. The Renyi
  comparison $\Psi_2^{q-1}\le\Psi_q\le\Psi_2$ is S41400(4) with $q_1=2<q_2=q$; SRE_5 gives
  $\Psi_3$-degree 10 $>9.68$ and $\Psi_3$-degree 9.68 gives $\Psi_2$-degree $9.68>5.93$, so neither
  form implies the other through these inequalities. Correct as a statement about this route.

#### Overstatements

1. "FID_3 does not imply SRE_5" (README, Relations; S43106 "Not comparable with SRE_5"; S43108
   "Not comparable with FID_3"). Nothing proves a non-implication: the text shows only that the
   route $\Psi_2\ge F^4$ gives degree 12. Write "no implication is known; $\Psi_2\ge F^4$ gives
   only degree 12". Same for "not comparable to SRE_5 in general" for $\Psi_q$ (README, SRE at
   other $q$): say "not comparable through S41400(4)".
2. The FID floor is probably higher than 1, which would make the "degree $5/4$" remark vacuous.
   S42214 has $F(v_*)=\frac5{12}$ at $\chi(v_*)=2$ (normalised). If stabilizer fidelity is
   multiplicative on products of states of at most three qubits, then $u_m=v_*^{\otimes m}$ has
   $\chi\le2^m$ and $F=(5/12)^m=(2^m)^{-\log_2(12/5)}$, so every admissible FID degree is at least
   $\log_2\frac{12}5=1.263>\frac54$. To my recollection the extent-multiplicativity proof of
   Bravyi, Browne, Calpin, Campbell, Gosset, Howard (arXiv:1808.00128), which S42214 already cites,
   goes through multiplicativity of $F$ for such products; I have not rechecked the citation, and
   no ledger card I read states it. If it holds: the FID window is $[1.263,3.26]$, equal to the EXT
   window, and "a fidelity bound of degree $5/4$ would imply SRE_5" has a false hypothesis and
   should be dropped or flagged (README Relations; S43106 and S43108 Descriptions). Recommend the
   coordinator check the citation before the cards are merged; it does not affect any verdict.
3. Minor rounding: "$C_4\le11.86$" (true threshold 11.858); "3.40" for 3.3997 (above).

Not checked (outside the brief): that S43021, S42221, S42120 reach S41800 through refereed
reductions; the CAP_$D$ remark under "Pending elsewhere".

### Descriptions of S43106, S43108, S43110 and the README

- S43106: the Statement is the hypothesis used by S43107 and the conclusion of S43111. In the
  Description, fix "Not comparable with SRE_5" (Overstatement 1) and qualify the $5/4$ remark and
  the floor (Overstatement 2). The rest is correct.
- S43108: the Statement is exactly S42220(1) at $q=2$, $C=5$. In the Description, write the floor
  as $\log_2(686/65)=3.3997$, and fix "Not comparable with FID_3" and the $5/4$ sentence as above.
- S43110: the Statement is the hypothesis of S42121 at $C=3$ and the hypothesis of S43111.
  Description correct (floor 1.263, S42121(2) at $\delta=0$, threshold 3.2635).
- README "# 01-thresholds": Propositions 1 to 3 are correct. Make the same wording fixes in
  "Relations", "SRE at other $q$" and "Known floors".

None of these affects the three reductions, whose Descriptions are accurate.

Verdicts: S43107 Correct; S43109 Correct; S43111 Correct
