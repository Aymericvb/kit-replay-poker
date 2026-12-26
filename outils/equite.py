"""Équité exacte (ou simulée) contre une range.
python equite.py "Th Qc" "7h 9h Js"                     contre chaque type de main
python equite.py "Th Qc" "7h 9h Js" --range "22+,A2s+"  contre une range
Ajouter --payer 199 --pot 607 (pot AVANT le call, mise adverse comprise) pour la cote et le gain."""
import sys,re,random,itertools,argparse
try:from phevaluator.evaluator import evaluate_cards as ev
except ImportError:sys.exit('Installer : pip install phevaluator --break-system-packages')
RK='23456789TJQKA';D=[a+b for a in RK for b in 'shdc'];V={a:i for i,a in enumerate(RK)}
def genre(h,b):
    """V top paire ou mieux, P une paire à soi, D tirage couleur ou quinte par les deux bouts"""
    r=[c[0] for c in b];top=max(r,key=V.get);k=set();s=ev(*h,*b);x=[c[0] for c in h];pr=[a for a in x if a in r];pp=x[0]==x[1]
    if len(b)==5 and s==ev(*b):return k
    if s<=2467 or top in pr or(pp and V[x[0]]>V[top]) or(s<=3325 and len(set(pr))==2):k.add('V')
    if pr or pp or s<=2467:k.add('P')
    if len(b)<5:
        al=h+b
        if any(sum(c[1]==q for c in al)>=4 and any(c[1]==q for c in h) for q in 'shdc'):k.add('D')
        S={V[c[0]] for c in al}|({-1} if any(c[0]=='A' for c in al) else set());B={V[c] for c in r}
        if any(all(i+j in S for j in range(4)) and not all(i+j in B for j in range(4)) for i in range(0,9)):k.add('D')
    return k
def famille(h,b):
    s=ev(*h,*b);k=genre(h,b);x=[c[0] for c in h]
    fd=len(b)<5 and any(sum(c[1]==q for c in h+b)==4 and any(c[1]==q for c in h) for q in 'shdc')
    if s<=1609 and k:return '1 quinte, couleur ou mieux'
    if s<=3325 and 'V' in k and s<ev(*b) if len(b)==5 else s<=3325 and 'V' in k:return '2 brelan ou deux paires'
    if 'V' in k:return '3 top paire ou paire supérieure'+(' + tirage couleur' if fd else '')
    if 'P' in k:return '4 paire plus petite'+(' + tirage couleur' if fd else '')
    if fd:return '5 tirage couleur avec As ou Roi' if set(x)&{'A','K'} else '6 petit tirage couleur'
    if 'D' in k:return '7 tirage quinte'
    return '8 rien'
def combos(t):
    """22+, 77-44, A2s+, K9o+, AJs-A8s, QJo, AKs, AhKh"""
    R=set()
    def cl(a,b,t):
        for x in 'shdc':
            for y in 'shdc':
                if a==b and x<y or a!=b and (t=='' or (t=='s')==(x==y)):R.add((a+x,b+y))
    for p in t.replace(' ','').split(','):
        if not p:continue
        if re.fullmatch(r'([2-9TJQKA][shdc]){2}',p):R.add((p[:2],p[2:]));continue
        m=re.fullmatch(r'([2-9TJQKA])([2-9TJQKA])([so]?)(\+|-([2-9TJQKA])([2-9TJQKA])\3)?',p)
        if not m:sys.exit('Range non comprise : '+p)
        a,b,t2,f=m[1],m[2],m[3],m[4]
        if a==b:
            hi=12 if f=='+' else V[a];lo=V[m[5]] if f and f!='+' else V[a]
            for i in range(min(lo,hi),max(lo,hi)+1):cl(RK[i],RK[i],'')
        else:
            if V[a]<V[b]:a,b=b,a
            hi=V[a]-1 if f=='+' else V[b];lo=V[m[6]] if f and f!='+' else V[b]
            for i in range(min(lo,hi),max(lo,hi)+1):cl(a,RK[i],t2)
    return R
def contre(me,b,L,n=None):
    """L : liste de mains adverses. Exact si possible, sinon n tirages."""
    me=list(me);b=list(b);z=5-len(b);mort=set(me+b);L=[tuple(h) for h in L if not mort&set(h)]
    if not L:return None
    w=t=0
    if z==0:
        a=ev(*me,*b);s=[ev(*h,*b) for h in L];return sum((a<x)+.5*(a==x) for x in s)/len(s)
    if n is None and (z==1 or(z==2 and len(L)<=600)):
        for x in itertools.combinations([c for c in D if c not in mort],z):
            B=b+list(x);a=ev(*me,*B)
            for h in L:
                if h[0] in x or h[1] in x:continue
                v=ev(*h,*B);w+=(a<v)+.5*(a==v);t+=1
        return w/t
    for _ in range(n or 60000):
        h=random.choice(L);x=random.sample(D,z)
        while mort&set(x) or set(h)&set(x):x=random.sample(D,z)
        a=ev(*me,*b,*x);v=ev(*h,*b,*x);w+=(a<v)+.5*(a==v)
    return w/(n or 60000)
def mains_adverses(me,b,veut):
    dk=[c for c in D if c not in list(me)+list(b)];return [h for h in itertools.combinations(dk,2) if genre(list(h),list(b))&set(veut)]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('main');p.add_argument('board',nargs='?',default='');p.add_argument('--range');p.add_argument('--payer',type=float);p.add_argument('--pot',type=float);a=p.parse_args()
    me=a.main.split();b=a.board.split();need=None
    if a.payer and a.pot:need=a.payer/(a.pot+a.payer);print(f'Il faut {100*need:.1f} % ({a.payer:g} / {a.pot+a.payer:g})')
    def out(t,L,c=''):
        q=contre(me,b,L)
        if q is None:return
        print(f'{t:<46}{c:>12}  {100*q:5.1f} %'+(f'   gain du call {q*(a.pot+a.payer)-a.payer:+.0f}' if need else ''))
    if a.range:out(a.range[:44],combos(a.range))
    elif b:
        dk=[c for c in D if c not in me+b];G={}
        for h in itertools.combinations(dk,2):G.setdefault(famille(list(h),b),[]).append(h)
        for k in sorted(G):out(k[2:],G[k],f'{len(G[k])} combos')
        print();out('ENSEMBLE top paire ou mieux',mains_adverses(me,b,'V'));out('ENSEMBLE toute paire ou tirage',mains_adverses(me,b,'VPD'))
    else:out('main au hasard',list(itertools.combinations(D,2)))
