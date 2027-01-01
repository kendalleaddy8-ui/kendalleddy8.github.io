import sys; ds=sys.argv[1].split(','); import numpy as np, re
SD='/tmp/claude-0/s/635137505604/scratchpad/sat17/out/'; K=re.findall(r"(?m)(?:^L=\{|^|,)'([^']+)':",open('fin2.py').read()); print(len(K))
for q in ds:
    Z=[np.load(SD+f'F{q}_{i}.npz') for i in range(4)]; p=np.concatenate([z['p'] for z in Z]); t=np.concatenate([z['t'] for z in Z]); print('set',q,'singles',{K[i]:(round(t[:,i].mean()*1e3,2),round((p[:,:,i]>0).mean()*100,1)) for i in (0,1,2,9)}); a=1
    for b in (0,2,5,9,12,13,14,15,16): print(f"  Strange swap + {K[b]:32s} cash {((p[:,:,a]>0)|(p[:,:,b]>0)).mean()*100:4.1f}% $100+ {((p[:,:,a]>=100)|(p[:,:,b]>=100)).mean()*100:4.2f}% $1k+ {((p[:,:,a]>=1000)|(p[:,:,b]>=1000)).mean()*1e4:4.1f}/10k")
