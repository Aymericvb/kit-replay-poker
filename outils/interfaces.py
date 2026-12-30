"""Fabrique les interfaces de l'outil. Chaque commande écrit une page HTML autonome.

python3 outils/interfaces.py tout -o site [--export MAINS.zip]     toutes les pages et l'accueil (site/index.html)
python3 outils/interfaces.py ranges|cote|cerveau -o page.html
python3 outils/interfaces.py lecon --theme cote [--export MAINS.zip] [-n 10] -o page.html
python3 outils/interfaces.py bilan --export MAINS.zip [--texte texte.json] -o page.html
python3 outils/interfaces.py progres --export A.zip B.zip -o page.html
python3 outils/interfaces.py adversaires --export MAINS.zip -o page.html
python3 outils/interfaces.py niveau --export MAINS.zip [autres exports] -o page.html
python3 outils/interfaces.py simulateur [--cev 60 --bankroll 50 --mise 1] -o page.html
python3 outils/interfaces.py solveur --solution solution.json -o page.html

Thèmes de leçon : cote, lecture, bloqueurs, limp-bouton, bb-limp, hu-sb, tapis, mes-erreurs, mix.
texte.json (facultatif, écrit par l'IA) : {"titre": "...", "resume": "...", "forts": ["..."], "consignes": ["..."]}"""
import sys,os,re,json,argparse,random,collections
ICI=os.path.dirname(os.path.abspath(__file__));RAC=os.path.join(ICI,'..');sys.path.insert(0,ICI)
from mains import lire,MOI
RK='23456789TJQKA'
def page(nom,data,sortie):
    d=os.path.join(RAC,'interfaces');r=lambda f:open(os.path.join(d,f),encoding='utf8').read();t=r(nom+'.html')
    for a,b in(('/*BASE_CSS*/',r('_base.css')),('/*BASE_JS*/',r('_base.js')),('/*DONNEES*/null',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))):
        assert t.count(a)==1,(nom,a);t=t.replace(a,b)
    os.makedirs(os.path.dirname(os.path.abspath(sortie)),exist_ok=True);open(sortie,'w',encoding='utf8').write(t);print('Écrit :',sortie)
# ---------- charts ----------
SIT={ # clé : titre, groupe, ce que veut dire « call »
'btn_first_in_3max':('Bouton, premier à parler','3 joueurs','Limper'),'btn_vs_sb_allin_3max':('Bouton : tu ouvres, la SB fait tapis','3 joueurs','Payer'),'btn_vs_bb_allin_3max':('Bouton : tu ouvres, la BB fait tapis','3 joueurs','Payer'),
'sb_btn_fold_3max':('SB : le bouton se couche','3 joueurs','Limper'),'sb_vs_btn_limp_3max':('SB : le bouton limpe','3 joueurs','Compléter'),'sb_vs_btn_raise_3max':('SB : le bouton relance à 2x','3 joueurs','Payer'),'sb_vs_btn_allin_3max':('SB : le bouton fait tapis','3 joueurs','Payer'),'sb_vs_bb_3bet_allin_3max':('SB : tu relances, la BB fait tapis','3 joueurs','Payer'),
'bb_vs_btn_limp_3max':('BB : le bouton limpe, la SB se couche','3 joueurs','Payer'),'bb_vs_btn_limp_sb_call_3max':('BB : deux joueurs limpent','3 joueurs','Payer'),'bb_vs_btn_raise_3max':('BB : le bouton relance à 2x','3 joueurs','Payer'),'bb_vs_btn_raise_sb_call_3max':('BB : le bouton relance, la SB paie','3 joueurs','Payer'),'bb_vs_btn_allin_3max':('BB : le bouton fait tapis','3 joueurs','Payer'),'bb_vs_sb_limp_3max':('BB : la SB limpe','3 joueurs','Payer'),'bb_vs_sb_raise_3max':('BB : la SB relance à 2x','3 joueurs','Payer'),'bb_vs_sb_allin_3max':('BB : la SB fait tapis','3 joueurs','Payer'),
'hu_sb_first_in':('SB, premier à parler','Tête-à-tête','Limper'),'hu_sb_vs_bb_iso':('SB : tu limpes, la BB relance','Tête-à-tête','Payer'),'hu_sb_vs_bb_iso_allin':('SB : tu limpes, la BB fait tapis','Tête-à-tête','Payer'),'hu_sb_vs_bb_3bet_allin':('SB : tu relances, la BB fait tapis','Tête-à-tête','Payer'),'hu_bb_vs_sb_limp':('BB : la SB limpe','Tête-à-tête','Payer'),'hu_bb_vs_sb_raise':('BB : la SB relance à 2x','Tête-à-tête','Payer'),'hu_bb_vs_sb_allin':('BB : la SB fait tapis','Tête-à-tête','Payer')}
def charts():
    p=os.path.join(RAC,'donnees','charts_preflop.json');return json.load(open(p)) if os.path.exists(p) else []
def norm(x,spot):
    """[fold, check, call, relance, tapis] en %"""
    r=[0]*5
    for a,v in x.items():r['fkc'.index(a) if a in'fkc' else 4 if a=='s' else 3]+=v
    if 'allin' in spot:r[2]+=r[4];r[4]=0
    return r
GR=[(RK[12-i]+RK[12-j] if i==j else RK[12-i]+RK[12-j]+'s' if i<j else RK[12-j]+RK[12-i]+'o') for i in range(13) for j in range(13)]
def d_ranges():
    U=[];ix={};O={}
    for s,l,lo,hi,d in charts():
        if s not in SIT:continue
        q=[]
        for h in GR:
            if h not in d:q.append(-1);continue
            k=tuple(norm(d[h],s))
            if k not in ix:ix[k]=len(U);U.append(k)
            q.append(ix[k])
        O.setdefault(s,{}).setdefault(l,[]).append([lo,hi or 99,q])
    for s in O:
        for l in O[s]:O[s][l].sort()
    return dict(u=U,g=GR,s=[dict(k=k,t=v[0],gr=v[1],c=v[2],d=O[k]) for k,v in SIT.items() if k in O])
# ---------- leçons ----------
THEMES={
'cote':('Face à une mise : payer, relancer ou coucher',['Raconte le coup avant de compter : qui a relancé, qui a le lead, qui a la position, quelle taille.','Compte tes cartes une par une. Certaines te mettent devant, d\'autres aident un peu, d\'autres sont des pièges.','Compare ton équité au prix : montant à payer ÷ pot final. Mise d\'un tiers du pot : 20 %. Moitié : 25 %. Pot : 33 %.'],[]),
'lecture':('Lire sa main sans rien rater',['Cherche toujours dans le même ordre : couleur, quinte, puis paires.','Ta main, ce sont les 5 meilleures cartes sur 7.','Quatre cartes qui se suivent ou quatre cartes de la même couleur : tu as un tirage.'],[]),
'limp-bouton':('En SB, le bouton limpe',['Compléter « parce que c\'est pas cher » te coûte des coups sans position.','Couche les mains dépareillées faibles.','Pousse les petites paires et les As assortis quand la chart le demande.'],['sb_vs_btn_limp_3max']),
'bb-limp':('En BB contre un limp',['Checker est gratuit : tu ne te couches jamais.','Relance pour la valeur, pas avec un Roi ou une Dame moyenne.','Un tapis court prend souvent le pot tout de suite.'],['bb_vs_sb_limp_3max','bb_vs_btn_limp_3max','hu_bb_vs_sb_limp']),
'hu-sb':('En tête-à-tête, en SB',['Tu joues la grande majorité de tes mains.','Le limp est une vraie arme, surtout avec les mains moyennes.','Plus le tapis est court, plus le tapis direct remplace la relance.'],['hu_sb_first_in']),
'tapis':('Payer un tapis avant le flop',['Regarde qui pousse, et avec combien de blindes.','Plus le tapis est court, plus tu paies large.','Après avoir relancé, une main trop juste se couche.'],['hu_bb_vs_sb_allin','bb_vs_btn_allin_3max','bb_vs_sb_allin_3max','sb_vs_btn_allin_3max']),
'bloqueurs':('Bloqueurs et débloqueurs',['Pour bluffer : bloque les mains qui paient, laisse celles qui se couchent.','Pour payer : laisse ses bluffs. C\'est plus important que de bloquer ses bonnes mains.','Un bloqueur départage deux choix proches. Il ne sauve pas une mauvaise main, et il ne fait pas coucher un joueur qui paie tout.'],[]),
'mes-erreurs':('Rejoue tes propres erreurs',['Ces situations viennent de tes parties.','Décide avant de regarder ce que tu avais fait.','Si tu te trompes deux fois au même endroit, c\'est ta prochaine leçon.'],[]),
'mix':('Entraînement complet',['Un peu de tout : avant le flop, cote et lecture.','Prends le temps de dire ta raison à voix haute.','Vise 8 bonnes réponses sur 10.'],['btn_first_in_3max','sb_btn_fold_3max','sb_vs_btn_limp_3max','bb_vs_btn_raise_3max','hu_sb_first_in','hu_bb_vs_sb_limp','hu_bb_vs_sb_allin'])}
MOTS=['Me coucher','Checker',None,'Relancer','Tapis']
def cartes(h,rd):
    a='shdc';x=rd.choice(a)
    if h.endswith('s'):return[h[0]+x,h[1]+x]
    y=rd.choice([c for c in a if c!=x]);return[h[0]+x,h[1]+y]
def autour(spot,eff,main):
    """la même main à d'autres profondeurs, et les mains voisines à la même"""
    c=SIT[spot][2];L=sorted((z[2],z[3] or 999,z[4]) for z in charts() if z[0]==spot and z[1]=='Exploit');f=lambda d,m:(lambda x:(MOTS[x.index(max(x))] or c))(norm(d[m],spot)) if m in d else None
    ici=next((k for k,(lo,hi,_) in enumerate(L) if lo-.01<=eff<=hi+.01),0);P=[];pr=None
    for k,(lo,hi,d) in enumerate(L):
        a=f(d,main)
        if a is None:continue
        if a==pr:P[-1][0]=P[-1][0].split(' à ')[0]+(f' à {hi} BB' if hi<999 else ' BB et +');P[-1][2]|=k==ici
        else:P.append([f'{lo} à {hi} BB' if hi<999 else f'{lo} BB et +',a,k==ici])
        pr=a
    d=L[ici][2];g=RK.index(main[1]);V=[main[0]+RK[j]+main[2:] if len(main)==3 else RK[j]*2 for j in range(g+2,g-3,-1) if 0<=j<13 and (len(main)==2 or RK[j]!=main[0] and j<RK.index(main[0]))]
    return dict(prf=P,voi=[[m,f(d,m)] for m in V if f(d,m)])
def q_pref(spot,eff,main,D,moi=None,rd=random):
    x=norm(D[main],spot);pr=[any(norm(v,spot)[k]>0 for v in D.values()) for k in range(5)];c=SIT[spot][2]
    ch=[[MOTS[k] or c,x[k]] for k in range(5) if pr[k]]
    m=max(ch,key=lambda z:z[1]);n=[z for z in ch if z[1]>=5]
    ex=f"Ta chart joue {main} ainsi : "+', '.join(f"{z[0].lower()} {z[1]:.0f} %" for z in sorted(n,key=lambda z:-z[1]))+'.'
    return dict(t='pre',sit=SIT[spot][0],gr=SIT[spot][1],bb=eff,main=main,c=cartes(main,rd),ch=[[z[0],1 if z[1]>=25 or z is m else 0] for z in ch],ex=ex,enp=moi,frq=[z[1] for z in ch],**autour(spot,eff,main),pos='BTN' if spot.startswith('btn') else 'SB' if 'sb_' in spot[:6] else 'BB')
def voisins(h):
    i=RK.index(h[1]);return[h[0]+RK[j]+h[2:] for j in(i-1,i+1) if 0<=j<13 and RK[j]!=h[0]] if len(h)==3 else[]
def q_charts(spots,n,rd):
    L=[(s,lo,hi or 25,d) for s,l,lo,hi,d in charts() if l=='Exploit' and s in spots];O=[];vu=set()
    if not L:return O
    for _ in range(4000):
        if len(O)>=n:break
        s,lo,hi,d=rd.choice(L);h=rd.choice(list(d));b=max(range(5),key=lambda k:norm(d[h],s)[k])
        lim=any(v in d and max(range(5),key=lambda k:norm(d[v],s)[k])!=b for v in voisins(h))
        if (s,h) in vu or not lim and rd.random()<.85:continue
        # équilibre : pas plus de la moitié des questions avec la même bonne réponse
        if sum(q['_b']==b for q in O)>=(n+1)//2:continue
        vu.add((s,h));q=q_pref(s,round((lo+min(hi,25))/2),h,d,rd=rd);q['_b']=b;O.append(q)
    for q in O:q.pop('_b')
    return O
def nom_main(s):
    for a,b in((10,'Quinte flush'),(166,'Carré'),(322,'Full'),(1599,'Couleur'),(1609,'Quinte'),(2467,'Brelan'),(3325,'Deux paires'),(6185,'Une paire')):
        if s<=a:return b
    return 'Rien (hauteur)'
def q_lecture(n,rd):
    from equite import D,ev
    O=[];C=collections.Counter();T=['Couleur','Quinte','Full','Brelan','Deux paires','Une paire','Rien (hauteur)']
    for _ in range(60000):
        if len(O)>=n:break
        k=rd.choice([4,5,5]);x=rd.sample(D,2+k);s=ev(*x) if k==5 else ev(*x);m=nom_main(s)
        if m not in T or C[m]>=max(1,(n+2)//4):continue
        # garder les tableaux piégeux
        r=sorted({RK.index(c[0]) for c in x});su=max(sum(c[1]==q for c in x) for q in'shdc');suite=max(sum(j in r for j in range(i,i+5)) for i in range(9))
        if not(su>=4 or suite>=4) and rd.random()<.9:continue
        C[m]+=1;au=rd.sample([z for z in T if z!=m],3);pre=[z for z in('Couleur','Quinte') if z!=m];au=(pre+[z for z in au if z not in pre])[:3];ch=[[z,int(z==m)] for z in T if z==m or z in au]
        best=min(__import__('itertools').combinations(x,5),key=lambda y:ev(*y));O.append(dict(t='lec',five=list(best),sit='Quelle est ta meilleure main ?',c=sorted(x[:2],key=lambda c:-RK.index(c[0])),b=x[2:],ch=ch,ex=f"{m} : les 5 meilleures cartes parmi les {k+2}."+(' Il manque une carte pour la quinte.' if suite==4 and m!='Quinte' else '')+(' Il manque une carte pour la couleur.' if su==4 else '')))
    return O
def banque():
    """situations complètes résolues au solveur (solveur/banque.py)"""
    p=os.path.join(RAC,'donnees','lecons_cote.json');return json.load(open(p)) if os.path.exists(p) else []
def fb(x):return f'{x:.1f}'.replace('.0','').replace('.',',')
def sit_reelle(h,d):
    """une vraie décision, avec son histoire ; range adverse estimée : toute paire ou tout tirage"""
    from situations import detail
    from equite import mains_adverses
    P=h['pos'];bb=h['bb'];A=h['A'];NM={'BTN':'Le bouton','SB':'La SB','BB':'La BB'};n_=lambda n:'Tu' if n==MOI else NM.get(P[n],P[n]);E=[];st=None;lead=None;mise=collections.Counter(h['posts']);pot=h['ante'];viv=set(h['tapis']);R={'pre':'Préflop','flop':'Flop','turn':'Turn','river':'River'};der=None;chk=set()
    for s,n,a,v,ai in A[:d['i']]:
        if s!=st:
            if st:pot+=sum(mise.values());mise.clear()
            E.append(dict(r=R[s],l=[]));st=s;chk=set()
        je=n==MOI;w=lambda x,y:x if je else y;mx=max(mise.values() or [0])
        if a=='F':viv.discard(n);x=w('te couches','se couche')
        elif a=='X':chk.add(n);x=w('checkes','checke')
        elif a=='C':x=(w('complètes','complète') if s=='pre' and mx<=bb and P[n]=='SB' and h['n']>2 and any(z[2]=='C' for z in A[:d['i']] if z[0]=='pre' and P[z[1]]!='SB') else w('limpes','limpe') if s=='pre' and mx<=bb else w('paies ','paie ')+fb(v/bb)+' BB');mise[n]+=v
        elif a=='B':
            q=100*v/(pot+sum(mise.values()));x=w('mises ','mise ')+fb(v/bb)+f' BB, {q:.0f} % du pot'+(' : c\'est un c-bet' if s=='flop' and lead==n else ' sans avoir le lead' if s=='flop' and lead else '');mise[n]+=v
            if s!='flop' or lead!=n:lead=n
        else:x=(w('fais tapis','fait tapis') if ai else w('relances','relance'))+' à '*(not ai)+(' pour ' if ai else '')+fb(v/bb)+' BB'+(' : c\'est un check-raise' if s!='pre' and n in chk else ' : '+w('tu prends','il prend')+' le lead' if s=='pre' else '');mise[n]=v;lead=n
        E[-1]['l'].append(n_(n)+' '+x+'.');der=(s,n,a)
    if E[-1]['r']!=R[d['rue']]:E.append(dict(r=R[d['rue']],l=[]))
    lui=next((n for n in viv if n!=MOI),None);O=['SB','BB','UTG','UTG+1','UTG+2','LJ','HJ','CO','BTN'];oop=(P[MOI]=='BB') if h['n']==2 else O.index(P[MOI])<O.index(P[lui]) if P[lui] in O and P[MOI] in O else False
    c,b=h['cartes'].split(),d['board'].split();V={tuple(x):1 for x in mains_adverses(c,b,'VPD')};need=d['besoin'];z=detail(c,b,V,need);e=z['o']['e0'];pt,py=d['pot']/bb,d['payer']/bb;cr='check-raise' in ' '.join(E[-1]['l'][-1:])
    j=['Tu es hors de position : tu parleras encore avant lui sur la suite, tes tirages rapportent un peu moins.' if oop else 'Tu as la position : tu verras son action avant de décider sur la suite.']
    j.append('Il a check-raisé : attends-toi à une range plus forte que l\'estimation ci-dessous.' if cr else 'Il avait le lead et il continue de miser : sa range reste large.' if lead==lui else 'Regarde qui avait le lead et la taille de sa mise : plus elle est grosse, plus sa range est tranchée.')
    if len(b)>3:j.append('À la turn et à la river, une nouvelle mise écarte une partie de ses mains faibles.')
    net=abs(e-need)>4;return dict(t='sit',gr='Tête-à-tête' if h['n']==2 else f"{h['n']} joueurs",eff=round(d['eff_bb']),moi=P[MOI],lui=P.get(lui,'?'),oop=oop,c=c,b=b,hist=E,pot=round(pt,1),payer=round(py,1),need=round(need,1),ch=[['Me coucher',int(e<need+4)],[f'Payer {fb(py)} BB',int(e>need-4)]],sol=None,enj=j,va=[],
        ex=f"Tu as environ {e:.0f} % contre toute paire ou tout tirage, il faut {need:.0f} %."+('' if net else ' C\'est serré : les deux se défendent.'),enp='tu t\'étais couché' if d['action']=='F' else 'tu avais payé' if d['action']=='C' else 'tu avais relancé',**z)
def analyser(E):
    from analyse import decisions,note,bilan
    L=lire(E)
    for h in L:h['decisions']=decisions(h);h['score'],h['raisons']=note(h)
    return L
def q_erreurs(L,n,rd):
    O=[];C=charts()
    for h in sorted(L,key=lambda h:-h['score']):
        for d in h['decisions']:
            if d['rue']!='pre' and d['adversaires']==1 and d['payer']>0 and d['action']in'FC' and 'eq_valeur' in d:
                lo,hi,ne=d['eq_valeur'],d['eq_paire_ou_tirage'],d['besoin']
                if d['action']=='F' and lo>ne+2 or d['action']=='C' and hi<ne-5:O.append(sit_reelle(h,d))
            c=d.get('chart')
            if c and c['ecart']=='oui':
                x=next((z for z in C if z[0]==c['situation'] and z[1]=='Exploit' and z[2]-.01<=d['eff_bb']<=(z[3] or 999)+.01 and h['main'] in z[4]),None)
                if x:O.append(q_pref(x[0],round(d['eff_bb'],1),h['main'],x[4],{'fold':"tu t'étais couché",'check':'tu avais checké','call':'tu avais payé ou limpé','relance':'tu avais relancé','tapis':'tu avais fait tapis'}[c['joue']],rd))
    vu=collections.Counter();R=[]
    for q in O:
        k=q.get('sit','sit');vu[k]+=1
        if vu[k]<=max(2,n//3):R.append(q)
    return R[:n]
def d_lecon(theme,n=10,L=None,graine=None):
    rd=random.Random(graine);random.seed(graine);t,r,s=THEMES[theme]
    if theme=='cote':Q=banque()
    elif theme=='lecture':Q=q_lecture(n,rd)
    elif theme=='bloqueurs':
        from bloqueurs import lecon;Q=lecon(n,rd)
    elif theme=='mes-erreurs':
        if not L:sys.exit('mes-erreurs demande --export')
        Q=q_erreurs(L,n,rd)
    elif theme=='mix':
        Q=q_charts(s,n-2*(n//3),rd)+rd.sample(banque(),min(n//3,len(banque())))+q_lecture(n//3,rd)
    else:Q=q_charts(s,n,rd)
    rd.shuffle(Q);return dict(titre=t,regles=r,q=Q,**({'tir':min(n,8,len(Q))} if theme=='cote' else {}))
# ---------- bilan, progrès, adversaires ----------
def pc(a,b):return round(100*a/b) if b else None
def mesures(L):
    from analyse import bilan
    D=[d for h in L for d in h['decisions']];c=[d['chart'] for d in D if 'chart' in d];o=dict(n=len(L))
    for s in('flop','turn','river'):
        q=[d['action'] for d in D if d['rue']==s and d['payer']>0 and d['adversaires']==1];o[s]=[q.count('F'),len(q)]
    o['pre']=[sum(x['ecart']=='oui' for x in c),len(c)];e=bilan(L)['expressos'];o['exp']=[e['gagnes'],e['resultat_connu'],e['mises'],e['gains']]
    f=[d for d in D if d['rue']!='pre' and d['action']=='F' and d['adversaires']==1];o['nets']=[sum(bool(d.get('net_meme_contre_valeur')) for d in f),len(f)];return o
def raison(h):
    RU={'flop':'Flop','turn':'Turn','river':'River'};v=lambda x:f'{x:.0f}'
    for d in sorted(h['decisions'],key=lambda d:-d.get('cout_bb',0)):
        if d.get('cout_bb',0)>.3:return f"{RU[d['rue']]} : tu {'te couches' if d['action']=='F' else 'paies'}. Il fallait {v(d['besoin'])} %, "+(f"tu avais {v(d.get('eq_valeur',0))} à {v(d['eq_paire_ou_tirage'])} %." if d.get('eq_paire_ou_tirage',0)>=1 else 'et tu ne battais que des bluffs.')
    for d in h['decisions']:
        c=d.get('chart')
        if c and c['ecart']!='non':
            n=lambda k:SIT[c['situation']][2].lower() if k=='call' else {'fold':'se coucher','check':'checker','relance':'relancer','tapis':'faire tapis'}[k]
            return f"Avant le flop : ta chart dit {n(max(c['frequences'],key=c['frequences'].get))}, tu as choisi {n(c['joue'])}."
    return ''
def d_bilan(L,txt=None):
    S=collections.defaultdict(lambda:[0,0,collections.Counter()])
    for h in L:
        for d in h['decisions']:
            c=d.get('chart')
            if c:
                x=S[c['situation']];x[0]+=1
                if c['ecart']=='oui':x[1]+=1;b=max(c['frequences'],key=c['frequences'].get);x[2][(b,c['joue'],h['main'])]+=1
    F=[]
    for k,(n,e,m) in S.items():
        if e>=2:
            p=collections.Counter()
            for(b,j,_),v in m.items():p[b,j]+=v
            (b,j),v=p.most_common(1)[0];ex=[a[2] for a in m if a[:2]==(b,j)][:6];F.append(dict(t=SIT[k][0],c=SIT[k][2],gr=SIT[k][1],n=n,e=e,b=b,j=j,v=v,ex=ex))
    F.sort(key=lambda x:(-x['e'],-x['e']/x['n']))
    M=[dict(no=h['no'],d=h['date'][8:10]+'/'+h['date'][5:7],c=h['cartes'].split(),b=h['board'],p=h['pos'][MOI],net=round(h['net']/h['bb'],1),r=raison(h)) for h in sorted(L,key=lambda h:-h['score']) if h['raisons']][:6]
    return dict(p=[L[0]['date'][:10],L[-1]['date'][:10]],m=mesures(L),f=F[:6],mains=M,x=txt or {},modes=dict(collections.Counter(h['mode'] for h in L)))
def d_progres(L):
    G=collections.OrderedDict()
    mois={h['date'][:7] for h in L}
    import datetime
    for h in L:
        d=datetime.date.fromisoformat(h['date'][:10]);k=h['date'][:7] if len(mois)>3 else (d-datetime.timedelta(d.weekday())).isoformat()
        G.setdefault(k,[]).append(h)
    return dict(par='mois' if len(mois)>3 else 'semaine',g=[dict(k=k,**mesures(v)) for k,v in G.items()],tot=mesures(L))
def d_adv(L):
    """tendances du groupe, jamais d'un joueur précis"""
    T=collections.defaultdict(lambda:[0,0])
    for h in L:
        P=h['pos'];put=collections.Counter(h['posts']);pot=h['ante'];st='pre';viv=set(h['tapis']);act=[]
        for s,n,a,v,ai in h['A']:
            if s!=st:pot+=sum(put.values());put.clear();st=s;act=[]
            mx=max(put.values() or [0]);face=mx-put[n]
            if n!=MOI:
                def add(k,ok):T[k][0]+=ok;T[k][1]+=1
                if s=='pre' and h['mode']=='Expresso':
                    vol=[x for x in act if x[1]!='F'];hu=h['n']==2
                    if not vol and P[n]!='BB':
                        k='limp|'+('Tête-à-tête, SB' if hu else 'Bouton' if P[n]=='BTN' else 'SB, 3 joueurs');add(k,a=='C');add(k.replace('limp','fold1'),a=='F')
                    if vol and vol[-1][2] and vol[-1][1]=='R' and len(viv)>1:
                        bb=min(h['tapis'][n],vol[-1][3])/h['bb'];add('jam|'+('Moins de 8 BB' if bb<8 else '8 à 15 BB' if bb<15 else 'Plus de 15 BB'),a=='F')
                    elif len(vol)==1 and vol[0][1]=='R' and P[n]=='BB':add('bbr|BB contre une relance',a=='F')
                    if len(vol)==1 and vol[0][1]=='C' and P[n]=='BB':add('bbl|BB contre un limp',a=='X')
                elif s!='pre' and len(viv)==2:
                    tot=pot+sum(put.values())
                    if face>0:
                        q=face/max(tot-face,.01);add(f"fold|{s}|"+('petite' if q<=.4 else 'moyenne' if q<=.8 else 'grosse'),a=='F')
                    else:add('mise|'+s,a in'BR')
            act.append((n,a,ai,v))
            if a in'CB':put[n]+=v
            elif a=='R':put[n]=v
            elif a=='F':viv.discard(n)
    return dict(n=len(L),p=[L[0]['date'][:10],L[-1]['date'][:10]],t={k:v for k,v in T.items()})
def d_cerveau(autre=False):
    t=open(os.path.join(RAC,'Cerveau_Poker_Aymeric.md'),encoding='utf8').read().split('\n');R=[];sec=sub='';S=[]
    for l in t:
        m=re.match(r'^(##|###) (.+)',l)
        if m:
            if m[1]=='##':
                sec=re.sub(r'^[\dA-F]+[A-Z]?\. ','',m[2]);S.append(sec) if sec not in S else 0
            else:sub=re.sub(r'^[\dA-F.]+ ','',m[2])
            continue
        m=re.match(r'^\| ([A-Z0-9]{3}-\d\d) \| (.+) \|$',l)
        if m and not(autre and m[1][:3]=='MOI'):
            c=[x.strip() for x in m[2].split(' | ')];src=c.pop() if len(c)>1 else '';g=re.search(r'\b([ABC])$',src)
            R.append([m[1],S.index(sec),c[0].replace('**',''),' · '.join(x.replace('**','') for x in c[1:]),g[1] if g else ''])
    n=collections.Counter(r[1] for r in R);garde=[i for i in range(len(S)) if n[i]]
    return dict(s=[[S[i],n[i]] for i in garde],r=[[r[0],garde.index(r[1])]+r[2:] for r in R])
def d_quiz(graine=None):
    """coups racontés à la main, plus des spots au hasard : banque du solveur et charts tirées à chaque fois"""
    import quiz,generateur as g;rd=random.Random(graine);random.seed(graine);return dict(fixe=quiz.preparer(),hasard=g.banque()+g.preflop(120,rd))
OUTILS=[('replay','Revoir mes mains'),('lecon','Prendre une leçon'),('quiz','Faire le quiz'),('bilan','Trouver mes fuites'),('progres','Suivre mes progrès'),('ranges','Vérifier une range'),('cote','Calculer une cote'),('solveur','Demander au solveur'),('adversaires','Étudier les adversaires'),('niveau','Trouver les joueurs faibles'),('simulateur','Simuler ma bankroll'),('cerveau','Consulter le cerveau')]
def d_simulateur(a=None):
    from bankroll import GRILLES
    return dict(g=GRILLES,**{'def':{k:v for k,v in dict(cev=a and a.cev,br=a and a.bankroll,mi=a and a.mise).items() if v is not None}})
def d_accueil(dispo,ex=True):return dict(dispo=dispo,ex=ex,n=len(d_cerveau()['r']))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('quoi',choices=['tout','accueil']+[k for k,_ in OUTILS if k!='replay']);p.add_argument('-o',required=True);p.add_argument('--export',nargs='+');p.add_argument('--theme',default='mix',choices=list(THEMES));p.add_argument('-n',type=int,default=10);p.add_argument('--autre',action='store_true',help="joueur autre qu'Aymeric : retire ses fuites du cerveau");p.add_argument('--texte');p.add_argument('--solution');p.add_argument('--graine',type=int);p.add_argument('--cev',type=float);p.add_argument('--bankroll',type=float);p.add_argument('--mise',type=float,choices=[.5,1,2,5,10]);a=p.parse_args()
    L=analyser(a.export) if a.export and a.quoi!='niveau' else None
    if a.export and not L and a.quoi!='niveau':sys.exit('Aucune main lue dans cet export.')
    txt=json.load(open(a.texte)) if a.texte else None;q=a.quoi
    def besoin():
        if not L:sys.exit(q+' demande --export avec un historique de mains')
    if q=='ranges':page(q,d_ranges(),a.o)
    elif q=='cote':page(q,{},a.o)
    elif q=='simulateur':page(q,d_simulateur(a),a.o)
    elif q=='cerveau':page(q,d_cerveau(a.autre),a.o)
    elif q=='lecon':page(q,[d_lecon(a.theme,a.n,L,a.graine)],a.o)
    elif q=='quiz':page(q,d_quiz(a.graine),a.o)
    elif q=='bilan':besoin();page(q,d_bilan(L,txt),a.o)
    elif q=='progres':besoin();page(q,d_progres(L),a.o)
    elif q=='niveau':
        if not a.export:besoin()
        import niveau;page(q,niveau.donnees(lire(a.export)),a.o)
    elif q=='adversaires':besoin();page(q,d_adv(L),a.o)
    elif q=='solveur':page(q,json.load(open(a.solution or os.path.join(RAC,'exemple','solution.json'))),a.o)
    elif q=='accueil':page(q,d_accueil([]),a.o)
    else:
        f=lambda k:os.path.join(a.o,k+'.html');import shutil;E=os.path.join(RAC,'exemple')
        page('ranges',d_ranges(),f('ranges'));page('cote',{},f('cote'));page('simulateur',d_simulateur(a),f('simulateur'));page('cerveau',d_cerveau(a.autre),f('cerveau'))
        page('lecon',[d_lecon(k,a.n,L,a.graine) for k in THEMES if k!='mes-erreurs' or L],f('lecon'))
        page('quiz',d_quiz(a.graine),f('quiz'))
        page('solveur',json.load(open(a.solution or os.path.join(E,'solution.json'))),f('solveur'))
        shutil.copy(os.path.join(E,'replay.html'),f('replay'));print('Écrit :',f('replay'),'(exemple)')
        if L:page('bilan',d_bilan(L,txt),f('bilan'));page('progres',d_progres(L),f('progres'));page('adversaires',d_adv(L),f('adversaires'));import niveau;page('niveau',niveau.donnees(L),f('niveau'))
        page('accueil',d_accueil([k for k,_ in OUTILS if os.path.exists(f(k))],not L),f('index'))
