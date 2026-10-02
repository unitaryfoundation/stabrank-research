import numpy as np
from stabdict import StabDict
from rank3 import Rank3
D = StabDict(2); R = Rank3(2, D)
v = np.array([1, 1, 0, 0], complex)   # |00> + |01> (bit 0 varies): stabilizer state
decs = R.enumerate_rank2(v)
print(len(decs), "two-term decompositions of a stabilizer state |0>+|1> (x) |0>")
want = False
for r, t in decs:
    for x, y in ((r, t), (t, r)):
        if np.allclose(x, [1, -1, 0, 0]) and np.allclose(y, [0, 2, 0, 0]):
            want = True
print("special decomposition (|0>-|1>) + 2|1> found:", want)
