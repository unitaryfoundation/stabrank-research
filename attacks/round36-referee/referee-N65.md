# Referee N65

Batch: S2320, S2321, S2322, S2323, S2324. Date 2026-10-30. Read: route `attacks/round31-argon/02-diagonal-clifford-full-support.md`, `writeup/qup2.tex`, `literature/2610.06819v1.pdf` pp. 15-24, 28-31. File 47 and all History sections not opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2320 | Correct | yes | Clause 1 is Prop. B.1, clause 2 is Thm B.2; both checked against the PDF and re-derived. Route Theorem 1.3 proves both again. |
| S2321 | Correct | yes | Explicit preimages of every $e_\ell$ check; rank-nullity gives $\binom n2$; equal fibres give the probabilities; the $a=0$ cases are trivial. |
| S2322 | Correct | yes | Conjugation law $[a,b]\mapsto[a,b+Ba]$ re-derived; the count over $S_0$ gives $2-2^{t_0-n}$; checked by hand at $n=1,2$; Lemma A.1 expansions give $r\le2k-1$. |
| S2323 | Wrong | no | Clause 1 says every $\psi$. At $\psi=0$, $\chi(0)=0$ but the left side is at least $1/2$. Degenerate: the proof needs $k\ge1$. One-word fix; everything else holds. |
| S2324 | Minor | yes | Clause 1 is S-L Theorem 5.2; fibres are qup2 Step 3 and Lemma 2.2. The peak bound under $\Sigma\le1/2$ is not in Theorem 2.1(i); repaired in three lines from its Steps 1-2. |

## 2. Clauses that stand

**S2323.** Clause 1 holds for every $\psi\ne0$ (both inequalities); its right inequality holds for every $\psi$. Clause 2 holds in full, with $M_{\mathrm{fs}}=1$ done by hand (Notes). Clause 3 holds in full. Only the left inequality of clause 1 at $\psi=0$ fails. Users that take a nonzero target lose nothing.

## 3. `uses` corrections

- S2320: none.
- S2321: none.
- S2322: S2320 is listed but its Statement is never invoked. The proof invokes Lemma A.1(ii),(iii) of Sinha-Lovitz, which no card states. Remove S2320 and add the literature pointer to `proofs`, or keep S2320 as a citation of the same paper.
- S2323: add S0101 (the step $e^{\min}(W,\tilde t)\le a_{\max}(W)$ needs a lattice-maximal basis). S0001, S0100, S0420, S2322 are invoked.
- S2324: add S2303 (its clause 2 with monotone $\mathcal B$ is clause 1 here; S2302 also serves). Remove S2320 (no operator-to-state transfer) and S2323 (nothing used; $s\le2r-1$ comes from S2322).

## 4. Notes

**S2320.** Clause 1: Lemma A.2 gives $\mathbb E_F\sum_i2^{t_i(F)}=k2^{n+1}/(2^n+1)<2k$; integrality and Lemma A.1(ii) finish. Clause 2: $A_v=\sqrt N\,\mathrm{diag}(F|v\rangle)=\sum_ja_jD_j$, $2^{-n}\|A_v\|_F^2=\||v\rangle\|^2$, $A_v|+^n\rangle=F|v\rangle$, so $\Lambda_S(|v\rangle)\le\Lambda_C(A_v)$; the hypothesis at $m=2k-1$ finishes. Read for $k\ge1$ as in clause 1, since $B(2k-1)$ is undefined at $k=0$. $\xi$ and $\chi_C$ are not defined in the sealed text; they are the standard objects (S2302 defines $\chi_C$). Unsealed slip in the Description: "even smaller expectation" is false at $t_0=0$, where $2-2^{-n}>2^{n+1}/(2^n+1)$ ($n=1$: $3/2$ against $4/3$; Haar value checked on the six one-qubit states).

**S2321.** $(e_je_j^T)a=e_j$ and $(e_je_\ell^T+e_\ell e_j^T+a_\ell e_je_j^T)a=e_\ell$ when $a_j=1$. Dimensions $\binom{n+1}2-n=\binom n2$. The Statement quantifies over nonzero $a$ and then lists $a=0$ cases; they are true, so this is cosmetic.

**S2322.** Re-derived $D_BX_jD_B^\dagger=i^{B_{jj}}X_jZ^{Be_j}$ from $q_B(x\oplus e_j)-q_B(x)\equiv B_{jj}+2(Be_j)\cdot x$ mod 4. $2^{t(B)}=|D_BS_0D_B^\dagger\cap\mathcal X_n|=\#\{[a,b]\in S_0:Ba=b\}$. Checks: $n=1$, $|+\rangle$: $B=0$ gives $|0\rangle$ ($2^t=2$), $B=1$ gives full support ($2^t=1$), mean $3/2=2-2^{-1}$. $n=1$, $|0\rangle$: always $|+\rangle$ up to phase, mean $1=2-2^0$. $n=2$, $|+\rangle|0\rangle$: elements with $a\ne0$ are $[e_1,0],[e_1,e_2]$, mean $1+2/4=3/2=2-2^{-1}$. Part 2 is linearity plus integrality, then Lemma A.1(ii). Lemma A.1 checked in the PDF p. 28-29.

**S2323, the counterexample.** Take $n=1$, $\psi=0$. Then $H_u^{\otimes n}D_B\psi=0$ for all $B$. S0001: $\chi(\psi)$ is the least $r$ with $\psi=\sum_{i\le r}c_i\phi_i$; the empty sum gives $\chi(0)=0$. S1160 writes "$\chi(0)=0$", and S2323's own clause 2 guards "$r\ge1$". Whatever $\chi_{\mathrm{fs}}(0)\ge0$ is, the left side is $\ge1/2>0=\chi(0)$. Attack: the only escape is to read $r\ge1$ in both definitions, giving $\chi(0)=\chi_{\mathrm{fs}}(0)=1$ and $1\le1\le1$. But route line 136 defines $\chi_{\mathrm{fs}}$ with "$r\ge0$", and then $\chi(0)=1$ breaks the right inequality instead. So the counterexample survives under the ledger's convention. The proof is sound for $k=\chi(\psi)\ge1$; it cites Theorem 1.3(2), which needs $k\ge1$, and the card drops that hypothesis (S2324 keeps it). Treatment: the statement is at fault, not the proof, so README's Rounds section points to `deprecated` with `superseded_by`, the successor being the same text with "every nonzero $\psi$". If the coordinator rules that $\chi$ is undefined at $0$, this row becomes Minor.

**S2323, the rest.** Clause 1 for $\psi\ne0$: as in the route; $\chi_{\mathrm{fs}}$ is finite since characters are full-support states. Clause 2: $\tilde t$ is $\mathbb Q(i)$-rational and in the $\mathbb C$-span of $\mu_4$-valued $\hat s_j$, hence in their $\mathbb Q(i)$-span. $M_{\mathrm{fs}}$ is the dimension. Step $e^{\min}\le a_{\max}$: S0101, since $\varpi^{a_{\max}}\tilde t\in L_S(W)$. S0420 needs $M\ge2$; at $M_{\mathrm{fs}}=1$, $L_W=R\hat s_1$ (unit entries), so $a_{\max}=0\le1$. $g(M)=M\log_2M-M+2$ is increasing on $M\ge1$ and $g(2r-1)$ is the last bound. Clause 3: expand $(-1)^{y\cdot x}=\prod_\ell(1-2x_\ell y_\ell)$; uniqueness of multilinear form; $v(-2)=2$; checked at $n=1$, $B=0$.

**S2324.** $f_B\ne0$ since $H_u^{\otimes n}D_B$ is invertible, and $\sum_y|f_B|^2=2^n\|\psi\|^2$. Clause 1: S-L Theorem 5.2 on $\mathrm{diag}(f_B)$ with $k=2r-1$. Corollary 5.4 covers real phases only, so Theorem 5.2 is the citation that works; $\mathbb Z_4$ phases are diagonal Cliffords. Clause 2: fibres from Step 3, Lemma 2.2 (Warning, checked), Lemma 1.2 for $2d+\ell'\le3(s-1)$. Zero coefficients are harmless in the proofs. $\Lambda,D_a,\ell',B_j$ are undefined in the sealed text; they are defined in qup2 Section 1. Repair of the peak bound: for $x_0$ put $\alpha_0=R(x_0)\in C$. Step 2 gives $|\Gamma(\alpha_0)|^2\le s\,\mathbb E_{\nu_0}|\Gamma|^2$. Step 1 gives $\nu_0\le2\nu$ on $C$, so $\mathbb E_{\nu_0}|\Gamma|^2\le2\,\mathbb E|g|^2$. Hence $|g(x_0)|^2\le2s\,\mathbb E|g|^2=2s\|\psi\|^2$ with $g=f_B$. The route only cites; qup2 asserts it in its closing paragraph without proof.

## 5. Flags outside the batch

- Route `02-diagonal-clifford-full-support.md` line 18: the chain $2-2^{-n}<2^{n+1}/(2^n+1)$ is false. At $t_0=0$, $H^{\otimes n}D_B$ is worse than a Haar Clifford. Not sealed anywhere in this batch.
- S2306 restates S2320 clause for clause; candidates to merge by `related`.
- All five cards list the referee file 47 under `proofs`; a referee file is not a proof pointer.
- $\chi(0)$ is not fixed in sealed S0001; only S1160 states $\chi(0)=0$. Other cards with "every $\psi$" may have the same edge.
- S2323's users were not checked for an appeal to clause 1 at $\psi=0$.
