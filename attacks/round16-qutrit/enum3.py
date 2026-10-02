import time, numpy as np
from stabrank.stabilizer_extent import enumerate_stabilizer_states
t=time.time(); S=enumerate_stabilizer_states(3,3); print(S.shape, time.time()-t)
np.save(__file__.replace('enum3.py','S3.npy'), S)
