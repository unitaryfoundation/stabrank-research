# Referee N104: S3641, S3644, S3647, S3650

Proof pointer for all four: `attacks/round35-repair/succ-0203-note.md`. Each card was judged before its History was read. No referee file and no author report was opened. Hand check only.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3641 | Correct | yes | Theorem 2.1 is the sealed text. $\mathcal R_3,\mathcal R_4\subseteq B\cup\mathcal J_4(d_3)$ checked; S3640 applies; subadditivity gives every charge. Codimension step needs S2260 (`uses` fix only). |
| S3644 | Correct | yes | Theorem 2.2 is the sealed text. Each fibre has all pairs high or lies in a low pair flat; S3640 and subadditivity finish. $d_2\ge T$ is never used, which is harmless. |
| S3647 | Correct | yes | Subcube lies in $\mathrm{dir}(W)$, so a common point $x$ gives $0=x+x\in W$. Also fine at $C=\emptyset$ and $\dim W=0$. |
| S3650 | Correct | yes | $S_1\cap C_0=\emptyset$ makes the four test vectors weight exactly $k$; $s_0\ge k$ supplies $J,J'$; $k$ odd puts $e_{J'}$ in $\mathrm{Even}(C_0)$. Every clause checked. |

## 2. Clauses that stand

Not needed: all four are Correct.

## 3. `uses` corrections

- S3641: add S2260. The step "$A_{S,a}$ has codimension $\le2$ in $A_S$" needs $\lambda_l:A_l\to\mathbb F_2$ affine, stated in S2260, not in the sealed S2940. Already reachable through S3640, so effective status is unchanged. Nothing to remove.
- S3644: none. The codimension step is absent here.
- S3647: none. S2560 is notational only, and the Statement defines $C_0$ inline. Keep or drop freely.
- S3650: none. S0041 gives $\Lambda_k$; S2560 gives $C_0,s_0,\mathrm{Even}$. Both notational.

## 4. Notes

**S3641.** Setting of S3640, so $T\ge k$ and S2240, S2940 apply at $T_*=T$. Let $B$ be the union of the $A_S$, $|S|=3$, $\dim A_S\le d_3$, and $E=U_{\le T}\cup B\cup\mathcal E(d_3)$.
- $\mathcal R_3\subseteq B$: a non-empty $\Omega^\circ_{S,a}$ has $A_{S,a}\ne\emptyset$, cut from $A_S$ by two affine equations $\lambda_{l_1}-\lambda_{l_j}=$ const, so $\dim A_S\le T+2\le d_3$.
- $\mathcal R_4\subseteq B\cup\mathcal J_4(d_3)$: all triples high gives $\mathcal J_4$; else the fibre lies in $A_Q\subseteq A_S\subseteq B$.
- $E$ also holds $U_{\le T}$ and $\mathrm{Ov}_5\setminus U_{\le T}$, so S3640 gives $\binom nk\le h_E(k)$.
- Charges: $E_k(X\cup Y)\hookrightarrow E_k(X)\oplus E_k(Y)$ gives subadditivity; $h_F(k)=D_k(\dim F)$; $D_k$ increases in $d$; at most $\binom{M_d}3$ flats in $B$.
- Only $d_3\ge T+2$ is used; $T+3$ serves the jump-cell remark in the Description.
- I re-traced S3640 Steps 3 and 4 (telescoping at $m_0=3,4$; pairing with $a\le a_N$, $e=e_{\mathrm{sh}}+4$): no defect. Degenerate check: $n\le T$ gives $H=\emptyset$ and $\binom nk\le MD_k(T)$, true.

**S3644.** Non-empty cells $C^{\mathrm{deep}}_S\setminus U_{\le T}$ are pairwise disjoint and fibres of one $S$ are disjoint, so "$\Omega^\circ_{S,a}\subseteq\mathcal R_m$" means exactly: $|S|=m$, $\dim A_{S,a}\le T$, or the empty set. The reading is unambiguous. For such a fibre, either all pairs have $\dim A_P>d_2$ (it lies in $\mathcal R_m^{\mathrm{hi}}$) or it lies in $A_S\subseteq A_P\subseteq B_2$. So $E=U_{\le T}\cup B_2\cup\mathcal E^{(2)}(d_2)$ meets the hypothesis of S3640, and the charges go as in S3641 with at most $\binom{M_d}2$ flats of dimension $\le d_2$.

**S3647.** Each $e_i$, $i\in C$, lies in $\mathrm{dir}(W)$, so the subcube does too. A common point $x$ satisfies $x\in W$ and $x\in\mathrm{dir}(W)$, so $0=x+x\in W$, a contradiction. $C=\emptyset$: the subcube is $\{0\}$, excluded by hypothesis.

**S3650.** $u\in S_1\cap C_0$ would give $0\in W$, so $S_1\cap C_0=\emptyset$.
- For distinct $i,i'\in C_0$: $J\subseteq C_0\setminus\{i,i'\}$ of size $k-2$ exists since $s_0\ge k$; $e_u+e_i+e_J$ and $e_u+e_{i'}+e_J$ lie in $W$ with weight exactly $k$. Their sum is $e_i+e_{i'}$, and such pairs span $\mathrm{Even}(C_0)$.
- For $u\ne v$ in $S_1$: $e_u+e_{J'},e_v+e_{J'}\in W\cap\Lambda_k$, $|J'|=k-1$. Their sum is $e_u+e_v$, and such pairs span $\mathrm{Even}(S_1)$; if $|S_1|=1$ this clause is empty.
- Last clause: $k-1$ is even, so $e_{J'}\in\mathrm{Even}(C_0)\subseteq\mathrm{dir}(W^{(k)})$ and $e_u=(e_u+e_{J'})+e_{J'}\in W^{(k)}$.
- Check by hand: $n=4$, $k=3$, $W=\{x_4=1\}$. Then $W\cap\Lambda_3=\{1101,1011,0111\}$ and their sum is $0001=e_4\in W^{(3)}$, as the card says.

## 5. Flags outside the batch

- `scripts/r31_48_wave4_synthesis_check.py` line 19, docstring: says $s_1(W^{(k)})=0$, which contradicts the last clause of S3650. No assert backs it, and Test 2 never tests $e_u\in W^{(k)}$. The card's Evidence cites this script for $k=3$ only.
- S2940: the sealed text never says $\lambda_l$ is affine or that $A_{T,a}$ has codimension $\le m-1$ in $A_T$. Cards using that bound should list S2260.
