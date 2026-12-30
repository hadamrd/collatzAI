import numpy as np, scipy.sparse.linalg as sla
from gap import S_sp
for q in (5261,6421):
    S=S_sp(q).toarray(); w=np.sort(np.linalg.eigvalsh(S))[::-1]
    print(q,"dense top 5:",np.round(w[:5],7))
    ws=np.sort(sla.eigsh(S_sp(q),k=3,which='LA',tol=1e-10,ncv=40)[0])[::-1]; print("   eigsh k=3:",np.round(ws,7))
    ws=np.sort(sla.eigsh(S_sp(q),k=8,which='LA',tol=1e-12,ncv=60)[0])[::-1]; print("   eigsh k=8:",np.round(ws[:5],7))
