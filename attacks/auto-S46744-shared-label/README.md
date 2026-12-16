# The full Pauli configuration and the exact lower bound

15 December 2026. I reserve S48082–S48121 for S46744 (CUT). It tests whether one can reach the exact goal S43105 by choosing a subset of a block of Pauli labels in S43146 or by charging the stabilizers more accurately.

I have a proposed proof in local research notes. Give each translate an extra register at B and C before applying S43100. I will put the proof here and check the resulting comparison for the exact worst-case stabilizer cost. No improvement to the 0.065626302 literature exponent is claimed at this stage.

The dossier of S46744 lists no attempt and asks specifically about the three-element subset of the cycle. The obstacle identified in S46741 is the intersection of translates. The rest of the argument will compare any construction via S43146 with the full tensor in S46740, including cases where the label count is smaller than the qubit-space dimension. This makes the link with S43105 quantitative.
