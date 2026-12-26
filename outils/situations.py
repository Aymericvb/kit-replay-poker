"""Détail complet d'une décision après le flop : outs carte par carte, range adverse, variantes.
Utilisé par interfaces.py (leçons) et par solveur/banque.py (situations résolues)."""
import collections
from equite import D,ev,famille,genre,RK
RUE={3:'flop',4:'turn',5:'river'};NOMR=['2','3','4','5','6','7','8','9','10','valets','dames','rois','as']
SEUIL=((10,'Quinte flush'),(166,'Carré'),(322,'Full'),(1599,'Couleur'),(1609,'Quinte'),(2467,'Brelan'),(3325,'Deux paires'),(6185,'Paire'),(9999,'Hauteur'))
def rang(s):return next(i for i,(a,_) in enumerate(SEUIL) if s<=a)
def nom(x):
    """nom de la meilleure main"""
    s=ev(*x) if len(x)>=5 else None;k=rang(s);q=collections.Counter(c[0] for c in x)
    if k==7:p=max((r for r in q if q[r]>1),key=RK.index);n=NOMR[RK.index(p)];return 'Paire '+("d'as" if p=='A' else 'de '+n)
    if k==5:p=max((r for r in q if q[r]>2),key=RK.index);n=NOMR[RK.index(p)];return 'Brelan '+("d'as" if p=='A' else 'de '+n)
    return SEUIL[k][1]
def vs(c,b,V):
    """équité de c sur le board b (4 ou 5 cartes, ou 3) contre des mains pondérées {(x,y):poids}"""
    mort=set(c)|set(b);L=[(h,w) for h,w in V.items() if not mort&set(h)];z=5-len(b);g=t=0.
    if not L:return None
    dk=[x for x in D if x not in mort]
    if z==0:R=[()]
    elif z==1:R=[(x,) for x in dk]
    else:R=[(x,y) for i,x in enumerate(dk) for y in dk[i+1:]]
    for r in R:
        B=list(b)+list(r);a=ev(*c,*B)
        for h,w in L:
            if h[0] in r or h[1] in r:continue
            v=ev(*h,*B);t+=w
            if a<v:g+=w
            elif a==v:g+=w/2
    return g/t if t else None
def cause(c,B,x):
    """pourquoi la carte x est dangereuse"""
    n=sum(y[1]==x[1] for y in B)+1;r={RK.index(y[0]) for y in B};k=RK.index(x[0]);a=lambda s:s|({-1} if 12 in s else set())
    if n>=3 and sum(y[1]==x[1] for y in c+B+[x])<5:return 'elle rend une couleur possible' if n==3 else 'elle met une quatrième carte de la même couleur'
    if any(y[0]==x[0] for y in B):return 'elle double le tableau : un brelan ou un full devient possible'
    for i in range(-1,9):
        w=set(range(i,i+5))
        if len(w&a(r|{k}))>=4 and len(w&a(r))<4:return 'elle met quatre cartes proches sur le tableau : une quinte devient facile'
    if k>max(r):return 'c\'est une carte haute, qui touche souvent sa range'
    return ''
def etat(c,b):
    """nom de la main actuelle, tirages compris"""
    n=nom(c+b);h=max(c+b if len(b)<5 else c,key=lambda y:RK.index(y[0]))
    if n=='Hauteur':n='hauteur '+{'A':'as','K':'roi','Q':'dame','J':'valet','T':'10'}.get(h[0],h[0])
    if len(b)==5 or rang(ev(*c,*b))<=4:return n
    T=[];su=collections.Counter(y[1] for y in c+b)
    if any(su[s]==4 and any(y[1]==s for y in c) for s in 'shdc'):T.append('tirage couleur')
    r={RK.index(y[0]) for y in c+b};r|={-1} if 12 in r else set();br={RK.index(y[0]) for y in b};br|={-1} if 12 in br else set();q=0
    for k in range(13):
        a=lambda s:any(all(i+j in s|{k}|({-1} if k==12 else set()) for j in range(5)) for i in range(-1,9))
        q+=k not in r and a(r) and not a(br)
    if q:T.append('tirage quinte par les deux bouts' if q>1 else 'tirage quinte par le milieu')
    return ', '.join([n]+T)
def outs(c,b,V):
    """classe chacune des cartes à venir : V devant, A aide, P piège, M mieux pour lui, N raté"""
    e0=vs(c,b,V);k0=rang(ev(*c,*b));G=collections.OrderedDict();K={};X=[]
    for x in [y for y in D if y not in c+b]:
        e=vs(c,b+[x],V)
        if e is None:continue
        k=rang(ev(*c,*b,x));mien=k<k0 and not(k==7 and any(y[0]==x[0] for y in b)) and (len(b)<4 or ev(*c,*b,x)<ev(*(b+[x])))
        X.append((x,e,nom(c+b+[x]),mien))
    rate=sorted(e for _,e,_,m in X if not m);med=rate[len(rate)//2] if rate else e0;R=[]
    for x,e,n,mien in X:
        ca=cause(c,b,x);cl='V' if e>=.68 and e-e0>=.1 else 'A' if e-e0>=.07 else 'P' if mien else 'M' if e<=med-.08 and ca else 'N'
        K[x]=[cl,round(100*e)]
        if cl=='N':R.append(e);continue
        d=n if cl in 'VA' and mien else '' if cl in 'VA' else n+'|'+(ca or 'elle est trop petite pour battre sa range') if cl=='P' else ca
        G.setdefault((cl,d),[]).append((x,e))
    o='VAPM';L=[dict(k=a,d=d,c=[x for x,_ in q],e=round(100*sum(e for _,e in q)/len(q))) for (a,d),q in G.items()];L.sort(key=lambda z:(o.index(z['k']),-z['e']))
    return dict(e0=round(100*e0,1),main=etat(c,b),g=L,k=K,r=[len(R),round(100*sum(R)/len(R))] if R else [0,0])
def classe(h):
    a,b=sorted(h,key=lambda x:-RK.index(x[0]));return a[0]+b[0]+('' if a[0]==b[0] else 's' if a[1]==b[1] else 'o')
def familles(c,b,V):
    mort=set(c)|set(b);G=collections.defaultdict(dict)
    for h,w in V.items():
        if not mort&set(h):G[famille(list(h),b)][h]=w
    t=sum(sum(v.values()) for v in G.values());R=[]
    for f in sorted(G):
        s=sum(G[f].values())
        if s/t<.015:continue
        ex=collections.Counter()
        for h,w in G[f].items():ex[classe(h)]+=w
        R.append(dict(f=f[2:],p=round(100*s/t),e=round(100*vs(c,b,G[f])),x=[k for k,_ in ex.most_common(4)]))
    return R
def profils(c,b,V,need):
    """même main contre un joueur qui ne bluffe jamais, puis contre un joueur qui mise n'importe quoi"""
    mort=set(c)|set(b);val={h:1 for i,x in enumerate(D) for y in D[i+1:] for h in[(x,y)] if not mort&set(h) and 'V' in genre([x,y],b)}
    # la valeur que contient déjà sa range, sinon toute top paire ou mieux
    q={h:w for h,w in V.items() if not mort&set(h) and 'V' in genre(list(h),b)};val=q if len(q)>5 else val
    tout={(x,y):1 for i,x in enumerate(D) for y in D[i+1:] if x not in mort and y not in mort}
    return [dict(t='Il ne bluffe jamais',e=round(100*vs(c,b,val))),dict(t='Il mise avec n\'importe quoi',e=round(100*vs(c,b,tout)))]
def devant(c,b,V):
    a=ev(*c,*b);g=t=0
    for h,w in V.items():
        if set(h)&(set(c)|set(b)):continue
        t+=w;g+=w*(a<ev(*h,*b))
    return round(100*g/t)
def detail(c,b,V,need):
    o=outs(c,b,V) if len(b)<5 else dict(e0=round(100*vs(c,b,V),1),main=etat(c,b),g=[],k={},r=[0,0])
    return dict(o=o,fam=familles(c,b,V),dev=devant(c,b,V),prof=profils(c,b,V,need))
