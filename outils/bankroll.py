"""Bankroll, CEV et limites en Expresso (Hold'em, 500 jetons, trois joueurs).

  python3 outils/bankroll.py cev 57 --mise 2                 ROI, gain moyen, bankroll conseillée
  python3 outils/bankroll.py fiable 57 462                   marge d'erreur d'un CEV mesuré sur 462 spins
  python3 outils/bankroll.py plan --bankroll 200 --cev 70 --par-jour 10 --mois 6
  python3 outils/bankroll.py tables                          les tableaux du fichier Coaching_Bankroll_CEV.md

Grilles officielles Winamax lues le 29/12/2026 (winamax.fr/expresso). Une autre room a une autre grille.
Tout est hors rakeback. Les simulations supposent un CEV constant : c'est un ordre de grandeur, pas une promesse."""
import argparse,math,random
from bisect import bisect
# mise : [(dotation en mises, chances sur 10 millions)] ; à partir de 50 fois la mise, partage 80/12/8
GRILLES={1:[(100000,4),(1000,100),(100,2000),(20,10000),(10,100000),(5,400000),(4,850000),(3,3324208),(2,5313688)],
 2:[(500000,1),(1000,100),(100,2000),(20,10000),(10,100000),(5,400000),(4,800000),(3,3324202),(2,5363697)],
 5:[(200000,1),(1000,100),(100,2000),(20,15000),(10,100000),(5,400000),(4,900000),(3,3334202),(2,5248697)],
 10:[(100000,2),(1000,100),(100,2000),(20,15000),(10,100000),(5,400000),(4,900000),(3,3334204),(2,5248694)]}
MISES=sorted(GRILLES);JETONS=500
SIGMA=460   # écart-type du CEV corrigé de la chance, par spin (mesuré : 462 spins donnent ±42)
BRUT=725    # le même sans correction (gagné ou perdu)
def victoire(cev):return (JETONS+cev)/(3*JETONS)
def issues(mise,cev,jackpots=True):
    """[(gain net en mises, probabilité)]. Sans jackpots : les dotations de 100 fois la mise et plus sont comptées comme jamais gagnées."""
    p=victoire(cev);D={}
    def aj(g,q):D[g]=D.get(g,0)+q
    for m,n in GRILLES[mise]:
        q=n/1e7
        if m>=100:
            if jackpots:aj(.8*m-1,q*p);aj(.12*m-1,q*(1-p)/2);aj(.08*m-1,q*(1-p)/2)
            else:aj(-1,q)
        else:aj(m-1,q*p);aj(-1,q*(1-p))
    return sorted(D.items())
def roi(mise,cev,jackpots=True):return sum(g*q for g,q in issues(mise,cev,jackpots))
def seuil(mise,jackpots=True):
    a,b=0,200
    for _ in range(60):
        m=(a+b)/2
        if roi(mise,m,jackpots)<0:a=m
        else:b=m
    return a
def besoin(mise,cev,risque=.05):
    """Nombre de mises pour limiter le risque de tout perdre, sans jamais descendre de limite. Prudent : sans jackpots."""
    I=issues(mise,cev,False)
    if sum(g*q for g,q in I)<=0:return None
    a,b=1e-7,2
    for _ in range(100):
        t=(a+b)/2
        if sum(q*math.exp(-t*g) for g,q in I)<1:a=t
        else:b=t
    return math.log(1/risque)/a
def marge(n,sigma=SIGMA):return 1.96*sigma/math.sqrt(n)
def chance_gagnant(cev,n,mise=1,sigma=SIGMA):
    z=(cev-seuil(mise))/(sigma/math.sqrt(n));return .5*(1+math.erf(z/2**.5))
def simuler(bankroll,cev,spins,depart=2,monter={1:120,2:350},descendre={2:80,5:250},stop=22,baisse=10,essais=4000,etapes=(),graine=1,maxi=5):
    """cev : au départ, à la mise « depart ». Chaque limite au-dessus enlève « baisse » points, en dessous elle les rend."""
    r=random.Random(graine);k0=MISES.index(depart);T={}
    for i,m in enumerate(MISES):
        I=issues(m,cev-baisse*(i-k0));c=0;C=[]
        for g,q in I:c+=q;C.append(c)
        T[m]=([g*m for g,_ in I],C)
    etapes=sorted(set(etapes)|{spins});out={e:[] for e in etapes};stops={e:0 for e in etapes};haut={e:0 for e in etapes}
    for _ in range(essais):
        B=bankroll;m=depart;fini=False;vu=False
        for i in range(1,spins+1):
            if not fini:
                G,C=T[m];B+=G[min(bisect(C,r.random()),len(G)-1)]
                if B<max(stop,m):fini=True
                else:
                    while m in descendre and B<descendre[m]:m=MISES[MISES.index(m)-1]
                    while m in monter and B>=monter[m] and m<maxi:m=MISES[MISES.index(m)+1]
                    vu|=m>=5 or B>=monter.get(2,9e9)
            if i in out:out[i].append(B);stops[i]+=fini;haut[i]+=vu
    R=[]
    for e in etapes:
        X=sorted(out[e]);n=len(X)
        R.append(dict(spins=e,bas=round(X[n//10]),median=round(X[n//2]),haut=round(X[9*n//10]),perte=round(100*sum(x<bankroll for x in X)/n),stop=round(100*stops[e]/n),atteint=round(100*haut[e]/n)))
    return R
def fr(x,d=1):return f'{x:.{d}f}'.replace('.',',')
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);s=p.add_subparsers(dest='q',required=True)
    a=s.add_parser('cev');a.add_argument('cev',type=float);a.add_argument('--mise',type=int,default=1,choices=MISES)
    a=s.add_parser('fiable');a.add_argument('cev',type=float);a.add_argument('spins',type=int);a.add_argument('--mise',type=int,default=1,choices=MISES);a.add_argument('--brut',action='store_true',help="CEV non corrigé de la chance aux tapis")
    a=s.add_parser('plan');a.add_argument('--bankroll',type=float,required=True);a.add_argument('--cev',type=float,required=True);a.add_argument('--mise',type=int,default=2,choices=MISES);a.add_argument('--par-jour',type=int,default=10);a.add_argument('--mois',type=int,default=6);a.add_argument('--rester',action='store_true',help='ne monte jamais');a.add_argument('--baisse',type=float,default=10);a.add_argument('--essais',type=int,default=4000)
    s.add_parser('tables');a=p.parse_args()
    if a.q=='cev':
        g=roi(a.mise,a.cev);b=besoin(a.mise,a.cev)
        print(f"CEV {fr(a.cev,0)} en {a.mise} € : {fr(100*victoire(a.cev))} % de victoires, ROI {fr(100*g)} % ({fr(100*roi(a.mise,a.cev,False))} % si aucun gros jackpot), {fr(g*a.mise,2)} € par spin en moyenne")
        print(f"Seuil de rentabilité : {fr(seuil(a.mise),0)} (ou {fr(seuil(a.mise,False),0)} sans les dotations x100 et plus)")
        print(f"Bankroll pour 5 % de risque, sans jamais descendre : {round(b)} mises, soit {round(b*a.mise)} €" if b else "À ce CEV, aucune bankroll ne suffit : tu perds à long terme.")
    elif a.q=='fiable':
        sg=BRUT if a.brut else SIGMA;m=marge(a.spins,sg);print(f"CEV {fr(a.cev,0)} sur {a.spins} spins : vrai niveau entre {fr(a.cev-m,0)} et {fr(a.cev+m,0)} (95 %). Chance d'être gagnant en {a.mise} € : environ {round(100*chance_gagnant(a.cev,a.spins,a.mise,sg))} %, si l'échantillon n'a pas été choisi parce qu'il est bon.")
    elif a.q=='plan':
        N=a.par_jour*30*a.mois
        for x in simuler(a.bankroll,a.cev,N,a.mise,baisse=a.baisse,etapes=[e for e in(300*a.par_jour//10,900*a.par_jour//10) if e<N],monter={} if a.rester else {1:120,2:350},essais=a.essais):print(f"après {x['spins']} spins : médiane {x['median']} €, 1 fois sur 10 sous {x['bas']} €, 1 fois sur 10 au-dessus de {x['haut']} € | en perte {x['perte']} % | stop {x['stop']} %"+('' if a.rester else f" | 350 € atteints {x['atteint']} %"))
    else:
        for m in MISES:print(f"{m} € seuil {fr(seuil(m))} / sans jackpots {fr(seuil(m,False))} |",' '.join(f"{c}:{fr(100*roi(m,c))}%({fr(100*roi(m,c,False))})" for c in(40,50,60,70,80,100)))
        print('bankroll 5 % (mises)',{(m,c):besoin(m,c) and round(besoin(m,c)) for m in(1,2,5) for c in(50,60,70,80,100)})
        print('marge',{n:round(marge(n)) for n in(50,100,300,500,1000,2500,5000)})
if __name__=='__main__':main()
