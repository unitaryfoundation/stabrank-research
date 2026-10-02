# stage 3b: 4-dim stabilizer-spanned subspaces containing the five rank-3 projected targets (needed for k=1 lifts at rank 5)
import pickle, time, multiprocessing as mp
from t5_step3 import W4_containing, SC
def work(key):
    out=pickle.load(open(SC+'t5_step1.pkl','rb')); v=out[key]
    t0=time.time(); hist,Ws=W4_containing(v['A'])
    pickle.dump((hist,Ws),open(SC+f't5_step3_{key[0]}_{key[1]}.pkl','wb'))
    return key,hist,len(Ws),sorted(set(len(w) for w in Ws.values())),time.time()-t0
if __name__=='__main__':
    import sys
    out=pickle.load(open(SC+'t5_step1.pkl','rb'))
    todo=[k for k,v in out.items() if v['W3']]
    if len(sys.argv)>1:
        todo=[k for k in todo if k[0]==sys.argv[1] and k[1]==int(sys.argv[2])]
        for k in todo:
            r=work(k); print(f"Q={r[0][0]} eps={r[0][1]:+d}: projected-rank hist {r[1]}; 4-dim W's: {r[2]} (rays per W {r[3]})  ({r[4]:.0f}s)",flush=True)
        print("done",flush=True); sys.exit(0)
    print("cheap-4 classes:",todo,flush=True)
    with mp.get_context('fork').Pool(5) as pool:
        for key,hist,nW,rc,dt in pool.imap_unordered(work,todo):
            print(f"Q={key[0]} eps={key[1]:+d}: projected-rank hist {hist}; 4-dim W's: {nW} (rays per W {rc})  ({dt:.0f}s)",flush=True)
    print("done",flush=True)
