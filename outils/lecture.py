"""Lire la main adverse rue par rue, puis choisir sa taille selon ce qui paie.
python outils/lecture.py --moi "Td 7d" --range "66+,A2s+,A7o+,K8s+" --board "Kc 5d Ks 4d 2h" \\
   --ligne "flop paie .35, turn paie .65" --pot 15.6 --tapis 4.4
--range : ses mains avant le flop. --ligne : ce que LUI a fait, dans l'ordre.
   check       il pouvait miser le premier et il a checké
   check-derriere  j'ai checké, il pouvait miser et il a checké
   mise .5     il mise la moitié du pot        paie .35   il paie une mise d'un tiers
   relance     il relance
--pot et --tapis (en BB) : compare les tailles pour ma prochaine mise.
Les poids sont des ESTIMATIONS, réglées sur les abattages de joueurs récréatifs d'Expresso à petites limites
(section 9I.5 du cerveau). --bon-joueur les rapproche d'un joueur plus régulier. Ce n'est pas un solveur."""
import argparse,collections,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equite import D,ev,genre,combos
RK='23456789TJQKA';CAT=['fort','top','moyen','tirage','as','rien']
NOM=dict(fort='Deux paires ou mieux',top='Top paire ou paire supérieure',moyen='Paire plus petite',tirage='Tirage',**{'as':'Hauteur as'},rien='Rien')
RUES=['flop','turn','river'];NB=dict(flop=3,turn=4,river=5)
def cat(k,b):
    """famille d'une main, en ne comptant que ce que SES cartes apportent"""
    k=list(k);b=list(b);g=genre(k,b);v=ev(*k,*b);r=[c[0] for c in b];x=[c[0] for c in k];n=collections.Counter(r)
    deux=len({y for y in x if y in r})==2 or(x[0]==x[1] and x[0] in r);brel=any(n[y]>=2 for y in x)
    if v<=1609 and 'V' in g or v<=2467 and 'V' in g and(deux or brel) or v<=3325 and deux:return 'fort'
    if 'V' in g:return 'top' if max(r,key=RK.index) in x or x[0]==x[1] else 'moyen'
    if 'P' in g:return 'moyen'
    if 'D' in g:return 'tirage'
    return 'as' if 'A' in x else 'rien'
def P(*v):return dict(zip(CAT,v))
PAIE={'flop':dict(petite=P(1,1,.95,.95,.75,.42),moyenne=P(1,.98,.85,.8,.35,.2),grosse=P(1,.93,.6,.6,.2,.1)),
 'river':dict(petite=P(1,1,.9,0,.4,.08),moyenne=P(1,.93,.6,0,.18,.12),grosse=P(1,.8,.33,0,.05,.04))}
PAIE['turn']=dict(petite=P(1,1,.93,.95,.5,.3),moyenne=P(1,.96,.75,.75,.25,.15),grosse=P(1,.88,.5,.5,.15,.08))
ENORME=P(1,.5,.2,.2,.05,.03)
def paie(rue,f):
    """part de chaque famille qui paie une mise de f fois le pot, en continu entre les repères"""
    Q=PAIE[rue];X=[(0,P(1,1,1,1,1,1)),(.33,Q['petite']),(.6,Q['moyenne']),(1.,Q['grosse']),(2.5,{c:min(ENORME[c],Q['grosse'][c]) for c in CAT})]
    for (a,u),(b,v) in zip(X,X[1:]):
        if f<=b:k=(f-a)/(b-a);return {c:u[c]+k*(v[c]-u[c]) for c in CAT}
    return dict(X[-1][1])
CHECK=P(.65,.6,.75,.75,.95,.92);DERRIERE=P(.45,.4,.6,.6,.9,.88)
RELANCE=P(.45,.25,.04,.12,.03,.03)
RELANCE_RIVER=P(.45,.25,.02,0,.012,.012)  # mesuré : 81 % de top paire ou mieux sur 26 abattages
def poids(rue,act,f=None,bon=False):
    if act=='check':w=dict(CHECK)
    elif act=='check-derriere':w=dict(DERRIERE)
    elif act=='mise':
        w={c:1-CHECK[c] for c in CAT}
        if f and f>.8:w['moyen']*=.4
        if rue=='river':w['tirage']=0;w['rien']*=.6;w['as']*=.8
    elif act=='relance':w=dict(RELANCE_RIVER if rue=='river' else RELANCE)
    elif act=='paie':
        w=paie(rue,f)
        # une main très forte relance parfois au lieu de payer
        w['fort']*=.6;w['top']*=.85
    else:sys.exit('Action inconnue : '+act)
    if bon:
        if act=='mise':w['rien']*=2;w['tirage']=min(1,w['tirage']*1.6)
        if act=='check':w['top']=w['fort']=.45
        if act=='paie':w['rien']*=.4;w['as']*=.7
    return w
def compo(V,b):
    c=collections.Counter()
    for h,w in V.items():c[cat(h,b)]+=w
    s=sum(c.values()) or 1;return {k:round(100*c[k]/s) for k in CAT if c[k]/s>=.005}
def filtre(moi,rg,board,ligne,bon=False):
    mort=set(moi)|set(board[:3]);V={h:1. for h in (combos(rg) if isinstance(rg,str) else rg) if not mort&set(h)};E=[dict(rue='flop',act='arrive',r=compo(V,board[:3]))]
    for rue,act,f in ligne:
        b=board[:NB[rue]]
        if len(b)<NB[rue]:sys.exit('Il manque des cartes pour '+rue)
        V={h:w for h,w in V.items() if not set(b)&set(h)};av=compo(V,b);w=poids(rue,act,f,bon);V={h:x*w[cat(h,b)] for h,x in V.items() if w[cat(h,b)]>0};E.append(dict(rue=rue,act=act,f=f,avant=av,r=compo(V,b)))
    V={h:w for h,w in V.items() if not set(board)&set(h)};return V,E
def eq(moi,b,V):
    mort=set(moi)|set(b);L=[(h,w) for h,w in V.items() if not mort&set(h) and w>0];z=5-len(b);g=s=0
    if not L:return None
    dk=[x for x in D if x not in mort];R=[()] if z==0 else [(x,) for x in dk] if z==1 else [(x,y) for i,x in enumerate(dk) for y in dk[i+1:]]
    if z==2:R=R[::3]
    for r in R:
        B=list(b)+list(r);a=ev(*moi,*B)
        for h,w in L:
            if r and set(r)&set(h):continue
            v=ev(*h,*B);s+=w;g+=w*(a<v)+w*.5*(a==v)
    return g/s
def tailles(moi,board,V,pot,tapis,bon=False,F=(.25,.33,.5,.66,1.)):
    """gain moyen de chaque taille, sans compter les relances ni les mises suivantes"""
    rue=RUES[len(board)-3];tot=sum(V.values());e0=eq(moi,board,V);R=[dict(t='check',s=0,paie=None,e=round(100*e0),ev=round(e0*pot,2),qui={})]
    S=[(f'{round(100*f)} % du pot',f*pot) for f in F if f*pot<tapis*.95]+[('tapis',tapis)]
    for n,s in S:
        w=paie(rue,s/pot)
        if bon:w['rien']*=.4;w['as']*=.7
        C={h:x*w[cat(h,board)] for h,x in V.items() if w[cat(h,board)]>0};p=sum(C.values())/tot;e=eq(moi,board,C) or 0
        R.append(dict(t=n,s=round(s,2),paie=round(100*p),e=round(100*e),ev=round((1-p)*pot+p*(e*(pot+2*s)-s),2),qui=compo(C,board)))
    return R
def lire(l):
    R=[]
    for x in l.split(','):
        m=x.split()
        if not m:continue
        if m[0] not in RUES:sys.exit('Rue attendue (flop, turn, river) : '+x)
        f=float(m[2]) if len(m)>2 else None
        if m[1]=='paie' and f is None:sys.exit('Donne la part du pot : '+x)
        R.append((m[0],m[1],f))
    return R
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--moi',required=True);p.add_argument('--range',required=True);p.add_argument('--board',required=True);p.add_argument('--ligne',default='');p.add_argument('--pot',type=float);p.add_argument('--tapis',type=float);p.add_argument('--bon-joueur',action='store_true');p.add_argument('--json');a=p.parse_args()
    moi=a.moi.split();b=a.board.split();V,E=filtre(moi,a.range,b,lire(a.ligne),a.bon_joueur);f=lambda r:', '.join(f'{NOM[k]} {v} %' for k,v in r.items())
    print('Estimation, pas un solveur.')
    for e in E:print(f"{e['rue']:<6}{e['act']+(' %g'%e['f'] if e.get('f') else ''):<16}{f(e['r'])}")
    c=compo(V,b);print('Maintenant      '+f(c));q=eq(moi,b,V);print(f'Mon équité : {100*q:.0f} %');S=None
    if a.pot and a.tapis:
        S=tailles(moi,b,V,a.pot,a.tapis,a.bon_joueur);m=max(S,key=lambda x:x['ev'])
        for x in S:print(f"{x['t']:<14}{x['s']:>6} BB  "+(f"il paie {x['paie']:>3} %, je gagne alors {x['e']:>3} %" if x['paie'] is not None else ' '*37)+f"  gain {x['ev']:+.2f} BB"+('  <- meilleure estimation' if x is m else '  (équivalent)' if m['ev']-x['ev']<.04*(a.pot+x['s']) else ''))
    if a.json:json.dump(dict(etapes=E,maintenant=c,equite=round(100*q),tailles=S),open(a.json,'w'),ensure_ascii=False,indent=1)
