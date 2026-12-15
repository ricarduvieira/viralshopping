"""Resume os CSVs de metricas_artefatos.py e aponta anomalias por tempo."""
import csv, sys, statistics as st
def f(x): return float(x) if x not in ('', None) else None
def mad_flags(rows, key, k=5, side='hi'):
    v=[f(r[key]) for r in rows if f(r[key]) is not None]
    med=st.median(v); mad=st.median([abs(x-med) for x in v]) or 1e-6
    out=[]
    for r in rows:
        x=f(r[key])
        if x is None: continue
        z=(x-med)/(1.4826*mad)
        if (side=='hi' and z>k) or (side=='lo' and z<-k): out.append((float(r['t']),round(x,3),round(z,1)))
    return med,out
for p in sys.argv[1:]:
    rows=list(csv.DictReader(open(p)))
    L=[f(r['luma']) for r in rows]; N=[f(r['nitidez']) for r in rows]
    A=[f(r['prod_area']) for r in rows]; Hh=[f(r['prod_hue']) for r in rows if f(r['prod_hue']) is not None]
    S=[f(r['prod_sat']) for r in rows if f(r['prod_sat']) is not None]
    D=[f(r['diff']) for r in rows if f(r['diff']) is not None]
    jumpsA=[(float(rows[i]['t']),round(A[i-1],1),round(A[i],1)) for i in range(1,len(rows)) if A[i-1]>2 and abs(A[i]-A[i-1])/A[i-1]>0.15]
    print('=== ',p)
    print(f"luma media {st.mean(L):.1f} dp {st.pstdev(L):.2f} faixa {min(L):.1f}-{max(L):.1f}")
    print(f"movimento diff media {st.mean(D):.2f} max {max(D):.2f} | nitidez media {st.mean(N):.1f} min {min(N):.1f}")
    print(f"produto area {min(A):.1f}-{max(A):.1f}% | hue media {st.mean(Hh):.1f} dp {st.pstdev(Hh):.2f} faixa {min(Hh):.1f}..{max(Hh):.1f} | sat media {st.mean(S):.3f} dp {st.pstdev(S):.3f}")
    print('saltos diff (z>5):', mad_flags(rows,'diff')[1][:12])
    print('queda corr (z<-5):', mad_flags(rows,'corr',side='lo')[1][:12])
    print('queda nitidez (z<-3):', mad_flags(rows,'nitidez',3,'lo')[1][:12])
    print('salto area produto >15%/frame:', jumpsA[:12])
    W=[f(r['prod_w']) for r in rows if f(r['prod_w']) is not None]; Hg=[f(r['prod_h']) for r in rows if f(r['prod_h']) is not None]
    print(f"caixa produto larg {min(W):.2f}-{max(W):.2f} alt {min(Hg):.2f}-{max(Hg):.2f}")
