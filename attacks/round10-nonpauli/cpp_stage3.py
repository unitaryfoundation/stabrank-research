"""C++ replacement for stage 3/3b: 4-dim stabilizer-spanned subspaces containing A_Q, written in the stage-3 pickle format."""
import sys, os, time, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC
from cpp_levels import build
L=build(); out5=pickle.load(open(SC+'t5_step1.pkl','rb'))
for arg in sys.argv[1:]:
    nm,eps=arg[:-2],int(arg[-2:]); v=out5[(nm,eps)]
    t0=time.time(); W=L.subspaces(4,v['A'],4)
    Ws={tuple(w):frozenset(w) for w in W}
    pickle.dump(({'cpp':True},Ws),open(SC+f't5_step3_{nm}_{eps}.pkl','wb'))
    print(f"{nm}{eps:+d}: 4-dim subspaces {len(Ws)} rays {sorted(set(len(w) for w in W))}  ({time.time()-t0:.0f}s)",flush=True)
