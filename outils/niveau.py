"""Mesure le niveau des adversaires, puis compare les horaires, les jours et les rooms.
python3 outils/niveau.py EXPORT.zip [autres exports, dossiers, ou base .duckdb de PST2] [--json niveau.json]

Pour chaque adversaire d'une partie, l'outil additionne ce que ses erreurs visibles lui coûtent, en BB :
  paie       il paie un tapis ou une mise avec une main qui n'a pas la cote, même contre une range généreuse
  couche     il se couche avant le flop plus souvent que la chart (en tête-à-tête et en blindes)
  prefloppe  il montre une main que la chart ne joue jamais comme ça
  valeur     dernier à parler à la river, il checke une très bonne main
Un limp ou une petite mise ne suffit jamais à le classer. Les pseudos ne sont ni gardés ni affichés.
Une partie dure peu : la note d'UN joueur est très incertaine, la moyenne d'un créneau l'est beaucoup moins."""
import argparse,collections,datetime,json,math,os,random,sys
from zoneinfo import ZoneInfo
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mains import lire,lab,MOI
from analyse import CH,chart,situation
from equite import contre,combos,ev,genre,mains_adverses
PARIS=ZoneInfo('Europe/Paris');NB={'flop':3,'turn':4,'river':5}
FAM=dict(paie='Il paie sans la cote',couche='Il se couche trop avant le flop',prefloppe='Mains hors chart avant le flop',valeur='Il oublie de miser ses bonnes mains')
FOLDS={'hu_sb_first_in','hu_bb_vs_sb_raise','bb_vs_btn_raise_3max','bb_vs_sb_raise_3max','sb_btn_fold_3max'}
POUSSE={'hu_bb_vs_sb_allin':'hu_sb_first_in','bb_vs_btn_allin_3max':'btn_first_in_3max','sb_vs_btn_allin_3max':'btn_first_in_3max','bb_vs_sb_allin_3max':'sb_btn_fold_3max'}
COUT_FOLD=.5   # BB perdues par un fold de trop avant le flop : ordre de grandeur de la table d'EV (5C.8)
_c={}
def base_fold(spot,eff):
    """part de folds de la chart, toutes mains confondues"""
    D=next((d for lo,hi,d in CH.get((spot,'Exploit'),[]) if lo-.01<=eff<=hi+.01),None)
    if D is None:return None
    k=(spot,id(D))
    if k not in _c:
        n=lambda h:6 if len(h)==2 else 4 if h[2]=='s' else 12;_c[k]=sum(n(h)*x.get('f',0)/100 for h,x in D.items())/sum(map(n,D))
    return _c[k]
def range_tapis(spot,eff):
    D=next((d for lo,hi,d in CH.get((POUSSE.get(spot),'Exploit'),[]) if lo-.01<=eff<=hi+.01),None)
    if D is None:return None
    k=('t',id(D))
    # la chart ne pousse presque rien quand c'est profond, les vrais joueurs si : range minimale réaliste
    if k not in _c:_c[k]=list({c for h,x in D.items() if x.get('s',0)>=50 for c in combos(h)}|combos('22+,A2s+,A7o+,K9s+,KTo+,QTs+,QJo,JTs'))
    return _c[k]
def juger(h,qui):
    """erreurs visibles d'un joueur dans une main : [(famille, coût en BB, phrase)], et le compte des folds"""
    random.seed(f"{h['site']}{h['id']}{qui}")   # même export, même résultat
    ren=lambda n:MOI if n==qui else '~' if n==MOI else n;h2=dict(n=h['n'],bb=h['bb'],pos={ren(n):p for n,p in h['pos'].items()});A2=[[s,ren(n),a,v,ai] for s,n,a,v,ai in h['A']]
    bb=h['bb'];pot=h['ante'];mise=collections.Counter(h['posts']);reste={n:h['tapis'][n]-h['posts'].get(n,0)-h['antes'].get(n,0) for n in h['tapis']};viv=list(h['tapis']);st='pre';O=[];F=0.;nd=0
    c=h['cartes'].split() if qui==MOI else (h['montre'].get(qui) or '').split();c=c if len(c)==2 else None;main=lab(' '.join(c)) if c else None
    for i,(s,n,a,v,ai) in enumerate(h['A']):
        if s!=st:pot+=sum(mise.values());mise.clear();st=s
        if n==qui:
            nd+=1;adv=[x for x in viv if x!=n]
            if not adv:break
            mx=max(mise.values() or [0]);payer=min(max(0,mx-mise[n]),reste[n]);pl=mise[n]+reste[n];p=pot+sum(min(x,pl) for x in mise.values());eff=min(h['tapis'][n],max(h['tapis'][x] for x in adv))/bb
            if s=='pre':
                spot=situation(h2,A2[:i],eff)
                if spot:
                    e=min(h['tapis'][n],max([x[3] for x in h['A'][:i] if x[2]=='R'] or [0]))/bb if 'allin' in spot else eff
                    if spot in FOLDS:
                        b=base_fold(spot,e)
                        if b is not None:F+=(a=='F')-b
                    x=chart(spot,e,main) if main else None
                    if x and x.get('fold',0)>=95 and a in'CR':
                        if 'allin' in spot:
                            R=range_tapis(spot,e);q=contre(c,[],R,1500) if R else None
                            if q is not None:
                                k=(payer-q*(p+payer))/bb
                                if k>.15:O.append(('paie',min(k,6),f'paie un tapis de {e:.0f} BB avec {main}'))
                            elif not R:O.append(('paie',.5,f'paie un tapis de {e:.0f} BB avec {main}'))
                        else:
                            t=a=='R' and(ai or v/bb>=.8*eff);O.append(('prefloppe',.8 if t else .3,f"{'fait tapis' if t else 'relance' if a=='R' else 'entre dans le coup'} avec {main} à {eff:.0f} BB"))
            elif c and len(h['board'])>=NB[s]:
                b=h['board'][:NB[s]]
                if a=='C' and payer>=.5*bb:
                    q=contre(c,b,mains_adverses(c,b,'VPD' if s!='river' else 'VP') if s!='river' else [x for x in mains_adverses(c,b,'VP')]+random.Random(1).sample(L0:=[y for y in combos('22+,A2s+,A2o+,K2s+,K2o+,Q2s+,Q2o+,J2s+,J2o+,T2s+,T2o+,92s+,92o+,82s+,82o+,72s+,72o+,62s+,62o+,52s+,52o+,42s+,42o+,32s,32o') if not set(y)&set(c+b) and not genre(list(y),b)],len(L0)//3),700)
                    if q is not None:
                        k=(payer-q**len(adv)*(p+payer))/bb
                        if k>.2:O.append(('paie',min(k,6),f"paie {payer/bb:.1f} BB {dict(flop='au flop',turn='à la turn',river='à la river')[s]} avec {main} ({'-'.join(z[0] for z in b)})".replace('.',',')))
                if s=='river' and a=='X' and payer==0 and any(z[0]=='river' and z[2]=='X' for z in h['A'][:i]) and len(adv)==1 and ev(*c,*b)<=3325 and 'V' in genre(c,b) and ev(*c,*b)<ev(*b) and min(reste[n],max(reste[x] for x in adv))>=bb:
                    O.append(('valeur',min(.25*p/bb,2),f"checke {main} à la river ({'-'.join(z[0] for z in b)})"))
        if a in'CB':mise[n]+=v;reste[n]-=v
        elif a=='R':reste[n]-=v-mise[n];mise[n]=v
        elif a=='F' and n in viv:viv.remove(n)
    return O,F,nd,bool(c)
def heure(h):return datetime.datetime.strptime(h['date'],'%Y-%m-%d %H:%M').replace(tzinfo=datetime.timezone.utc).astimezone(PARIS)
def joueurs(L,moi=False):
    """un enregistrement par adversaire et par partie, sans pseudo"""
    P={}
    for h in L:
        if h['mode']!='Expresso' or h['n'] not in(2,3):continue
        for n in ([MOI] if moi else [x for x in h['tapis'] if x!=MOI]):
            k=(h['site'],h['partie'],n);r=P.setdefault(k,dict(site=h['site'],buy=h.get('buy') or 0,partie=k[:2],t=heure(h),n=0,vues=0,err=[],F=0.,par=[[0,0.],[0,0.]]))
            if moi:
                if not h['montre']:h=dict(h,cartes='')   # même règle que pour eux : cartes connues seulement à l'abattage
            O,F,nd,vu=juger(h,n);r['n']+=1;r['vues']+=vu;r['err']+=O;r['F']+=F;z=r['par'][r['n']%2];z[0]+=1;z[1]+=sum(x[1] for x in O)+F*COUT_FOLD
    for r in P.values():
        f=max(0,r['F'])*COUT_FOLD
        if f>0:r['err'].append(('couche',f,f"{r['F']:.1f} fold(s) de trop avant le flop".replace('.',',')))
        r['cout']=sum(x[1] for x in r['err'])
    return list(P.values())
# ---------- synthèse ----------
BANDES=[(0,7,'Nuit, 0 h à 7 h'),(7,12,'Matin, 7 h à 12 h'),(12,17,'Après-midi, 12 h à 17 h'),(17,20,'Début de soirée, 17 h à 20 h'),(20,22,'Soirée, 20 h à 22 h'),(22,24,'Tard, 22 h à minuit')]
JOURS=['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche']
K=45   # mains fictives au niveau moyen : une petite série ne suffit pas à classer un joueur
def bande(t):return next(b for a,z,b in BANDES if a<=t.hour<z)
def jour(t):return 'week-end' if t.weekday()>=5 else 'semaine'
def net(r):return sum(e[1] for e in r['err'] if e[0]!='couche')+r['F']*COUT_FOLD
def taux(X):
    n=sum(r['n'] for r in X);return 100*sum(net(r) for r in X)/n if n else None
def niveau(v):return 'Très faible' if v>=11 else 'Faible' if v>=7 else 'Moyen' if v>=4 else 'Solide'
def comparer(J,cle,mini=8,tours=1500):
    """écart de chaque groupe avec les autres, à room et limite égales ; tirages par partie entière"""
    ref={};G=collections.defaultdict(list)
    for r in J:G[r['site'],r['buy']].append(r)
    for k,X in G.items():
        n=sum(r['n'] for r in X);m=taux(J);ref[k]=(taux(X)*n+m*300)/(n+300)
    A=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0.]))
    egal=cle(J[0]) is not None and all(cle(r)[:7] in('Winamax','Betclic') for r in J[:50])
    for r in J:
        z=A[cle(r)][r['partie']];z[0]+=r['n'];z[1]+=net(r)-(0 if egal else ref[r['site'],r['buy']]*r['n']/100)
    rd=random.Random(3);O=[]
    for g,P in A.items():
        L=list(P.values());R=[x for h,Q in A.items() if h!=g for x in Q.values()];n=sum(x[0] for x in L)
        if len(L)<mini or len(R)<mini:O.append(dict(g=g,parties=len(L),mains=n,taux=taux([r for r in J if cle(r)==g]),ecart=None,verdict='trop peu de parties'));continue
        m=lambda S:100*sum(x[1] for x in S)/sum(x[0] for x in S);e=m(L)-m(R);T=sorted(m(rd.choices(L,k=len(L)))-m(rd.choices(R,k=len(R))) for _ in range(tours));q=lambda p:T[int(p*len(T))]
        v='net' if q(.005)>0 or q(.995)<0 else 'tendance' if q(.05)>0 or q(.95)<0 else 'pas de différence prouvée'
        O.append(dict(g=g,parties=len(L),mains=n,taux=taux([r for r in J if cle(r)==g]),ecart=e,lo=q(.025),hi=q(.975),verdict=v,manque=round(max(0,(q(.975)-q(.025))**2/4/max(e*e,.05)-1)*len(L)) if v!='net' and abs(e)>.4 else None))
    return sorted(O,key=lambda o:-(o['ecart'] if o['ecart'] is not None else -99))
def euros(b):return f'{b:.2f} €'.replace('.00','').replace('.',',') if b else 'ticket'
def analyser(L,liste=60):
    J=joueurs(L);M=joueurs(L,True)
    if not J:sys.exit('Aucune main d\'Expresso à deux ou trois joueurs dans ces fichiers.')
    moy=taux(J);tm=taux(M);V={}
    for nom,cle in(('moment',lambda r:'Soir et nuit, de 17 h à 7 h' if r['t'].hour>=17 or r['t'].hour<7 else 'Journée, de 7 h à 17 h'),('heure',lambda r:bande(r['t'])),('jour',lambda r:jour(r['t'])),('creneau',lambda r:bande(r['t']).split(',')[0]+', '+jour(r['t'])),('room',lambda r:r['site']+' '+euros(r['buy']))):
        V[nom]=comparer(J,cle)
        for o in V[nom]:X=[r for r in M if cle(r)==o['g']];o['toi']=taux(X)
    # niveau moyen de référence : 6,4 BB, mesuré sur 948 adversaires de 0,20 à 2 €. Il compte surtout quand l'export est petit
    N=sum(r['n'] for r in J);base=(moy*N+6.4*1500)/(N+1500);F=[]
    for r in J:
        v=(100*net(r)+base*K)/(r['n']+K);r['note']=v;F.append(r)
    D=collections.Counter(niveau(r['note']) for r in F if r['n']>=8);n=sum(r['n'] for r in J)
    pire=sorted([r for r in F if r['n']>=5],key=lambda r:-r['note']);sel=pire[:liste//2]+pire[-liste//2:] if len(pire)>liste else pire
    a=[(x[0],x[1]) for r in J for x in [r['par']] if min(x[0][0],x[1][0])>=6];fi=None
    if len(a)>=40:
        x=[p[1]/p[0] for p,_ in a];y=[q[1]/q[0] for _,q in a];mx,my=sum(x)/len(x),sum(y)/len(y);c=sum((i-mx)*(j-my) for i,j in zip(x,y));fi=c/math.sqrt(sum((i-mx)**2 for i in x)*sum((j-my)**2 for j in y) or 1)
    return dict(p=[min(r['t'] for r in J).strftime('%d/%m/%Y'),max(r['t'] for r in J).strftime('%d/%m/%Y')],adv=len(J),parties=len({r['partie'] for r in J}),mains=len({(h['site'],h['id']) for h in L if h['mode']=='Expresso' and h['n'] in(2,3)}),moy=moy,toi=tm,fiab=fi,
        fam=[[FAM[f],100*(sum(e[1] for r in J for e in r['err'] if e[0]==f) if f!='couche' else sum(r['F'] for r in J)*COUT_FOLD)/n] for f in FAM],vues=V,dist=[[k,D[k]] for k in('Très faible','Faible','Moyen','Solide')],
        joueurs=[dict(q=f"{JOURS[r['t'].weekday()]} {r['t'].strftime('%d/%m, %H h %M')}",s=f"{r['site']} {euros(r['buy'])}",n=r['n'],note=r['note'],niv=niveau(r['note']),err=[[FAM[f],c,t] for f,c,t in sorted(r['err'],key=lambda e:-e[1])[:3]]) for r in sel])
def donnees(L):R=arrondir(analyser(L));v,o=reponse(R);return dict(R,rep=[v,o and o['g'],o])
def arrondir(x):return {k:arrondir(v) for k,v in x.items()} if isinstance(x,dict) else [arrondir(v) for v in x] if isinstance(x,list) else round(x,2) if isinstance(x,float) else x
def reponse(R):
    """la conclusion, en clair et sans exagérer"""
    # le moment d'abord (une seule comparaison), puis les créneaux : en tester dix fait apparaître des écarts par hasard
    f=lambda v:[o for o in R['vues'][v] if o['ecart'] is not None and o['ecart']>0];C=f('creneau')
    for v,w in(('moment','net'),('creneau','net'),('moment','tendance'),('creneau','tendance')):
        t=[o for o in f(v) if o['verdict']==w]
        if t:return w,t[0]
    return 'rien',C[0] if C else None
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('exports',nargs='+');p.add_argument('--json');a=p.parse_args();R=donnees(lire(a.exports));f=lambda v:'-' if v is None else f'{v:.1f}'
    print(f"{R['adv']} adversaires, {R['parties']} parties, du {R['p'][0]} au {R['p'][1]} (heure de Paris)\nErreurs visibles : eux {f(R['moy'])} BB pour 100 mains, toi {f(R['toi'])}");print('  '+', '.join(f'{k} {f(v)}' for k,v in R['fam']))
    for v in R['vues']:
        print('\n'+v.upper())
        for o in R['vues'][v]:print(f"  {o['g']:<34}{o['parties']:>4} parties {o['mains']:>5} mains  eux {f(o['taux']):>5}  toi {f(o['toi']):>5}  écart {f(o['ecart']):>5}"+(f" [{f(o['lo'])} ; {f(o['hi'])}]" if o['ecart'] is not None else '')+'  '+o['verdict'])
    v,o=R['rep'][0],R['rep'][2];print('\nMeilleur créneau :',o and o['g'],'|',v);print('Répartition :',R['dist'],'| fiabilité d\'une note individuelle :',R['fiab'])
    if a.json:json.dump(R,open(a.json,'w'),ensure_ascii=False,indent=1)
