"""Transforme les décisions résolues par solveur/spots.py en questions de quiz expliquées, et tire des questions préflop dans les charts.
Banque : donnees/spots.json. Chaque page de quiz mélange l'ordre et change les couleurs des cartes : deux quiz ne se ressemblent pas.
python3 outils/generateur.py          compte la banque et vérifie chaque question
Les adversaires de ces spots sont solides (solveur). Contre un récréatif : moins de bluffs, plus de mises pour la valeur."""
import collections,json,os,random,re,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from equite import RK,D,contre,ev
from lecture import cat
BANQUE=os.path.join(ICI,'..','donnees','spots.json');BB=100
POS={'btn':('BB','BTN','3 joueurs, la SB est couchée'),'hu2':('BB','SB','Tête-à-tête'),'limp':('BB','SB','Tête-à-tête'),'sbl':('SB','BB','3 joueurs, le bouton est couché'),'sbr':('SB','BB','3 joueurs, le bouton est couché')}
PRE={('btn',0):'Il ouvre à 2 BB au bouton. Tu paies.',('btn',1):'Tu ouvres à 2 BB au bouton. Il paie.',('hu2',0):'Il relance à 2 BB en SB. Tu paies.',('hu2',1):'Tu relances à 2 BB en SB. Il paie.',('limp',0):'Il limpe en SB. Tu checkes.',('limp',1):'Tu limpes en SB. Il checke.',('sbl',0):'Tu limpes en SB. Il checke.',('sbl',1):'Il limpe en SB. Tu checkes.',('sbr',0):'Tu relances à 2 BB en SB. Il paie.',('sbr',1):'Il relance à 2 BB en SB. Tu paies.'}
MORT={'btn':450,'hu2':400,'limp':200,'sbl':200,'sbr':400}
FA=[('fort','deux paires ou mieux'),('top','top paire ou paire supérieure'),('moyen','paire plus petite'),('tirage','tirage'),('rien','rien, ou hauteur as')]
RU=['Flop','Turn','River'];f=lambda x:(f'{x/BB:.1f}'.replace('.0','') if x/BB<20 else f'{x/BB:.0f}').replace('.',',');carte=lambda t:bool(re.fullmatch('[2-9TJQKA][shdc]',t));val=lambda a:int(re.search(r'\((\d+)\)',a)[1]) if '(' in a else 0
Maj=lambda s:s[0].upper()+s[1:]
def compo(V):
    """V : {(c1,c2): (poids, famille)}"""
    c=collections.Counter()
    for w,k in V.values():c['rien' if k=='as' else k]+=w
    s=sum(c.values()) or 1;return {k:round(100*c[k]/s) for k,_ in FA}
def histoire(k,p,l,b):
    """phrases par rue, pot, mise à payer, et dernier geste adverse"""
    H=[['Préflop',PRE[k,p]]];pot=MORT[k];m=[0,0];q=0;r=0;P=[];bu=None;n=0
    def fin():H.append([RU[r],(Maj(', '.join(P))+'.') if P else ('À toi de parler.' if p==0 else '')])
    for t in l:
        if carte(t):fin();pot+=sum(m);m=[0,0];q=0;r+=1;P=[];n=0;bu=None;continue
        je=q==p;v=val(t);S='tu ' if je else 'il ';tot=pot+sum(m)
        if t=='Check':x='checkes' if je else 'checke';g='Check'
        elif t=='Call':x='paies' if je else 'paie';m[q]=m[1-q];g='Paie'
        elif t.startswith('Bet'):x=('mises ' if je else 'mise ')+f"{f(v)} BB ({100*v/tot:.0f} % du pot)";m[q]=v;g=f'Mise {f(v)} BB'
        elif t.startswith('Raise'):x=('relances' if je else 'relance')+f' à {f(v)} BB';m[q]=v;g=f'Relance {f(v)} BB'
        else:x=('fais' if je else 'fait')+f' tapis pour {f(v)} BB';m[q]=v;g='Tapis'
        P.append(S+x)
        if not je:bu=g
        q=1-q
    fin();H=[h for h in H if h[1]];d=abs(m[0]-m[1]);return H,pot+sum(m),d,bu or 'À toi'
def libelle(a,payer,st):
    v=val(a)
    return 'Me coucher' if a=='Fold' else 'Checker' if a=='Check' else f'Payer {f(payer)} BB' if a=='Call' else f'Miser {f(v)} BB' if a.startswith('Bet') else f'Relancer à {f(v)} BB' if a.startswith('Raise') else f'Tapis, {f(v)} BB'
def question(k,e,fl,s,ident):
    p=s['p'];h=sorted([s['h'][:2],s['h'][2:]],key=lambda c:-RK.index(c[0]));b=list(fl)+[t for t in s['l'] if carte(t)];rue=len(b)-3;A=s['a'];F=[100*x for x in s['f']];E=s['ev']
    if any(len(x)!=len(A) for x in(F,E)):return None
    H,pot,payer,bu=histoire(k,p,s['l'],b);m=max(E);pr=[i for i in range(len(A)) if E[i]>=m-8];best=max(pr,key=lambda i:(F[i],E[i]));m=E[best];perte=[(m-x)/BB for x in E];autres=[x for i,x in enumerate(perte) if i!=best]
    if not autres or max(autres)<.3 or min(autres)<.03:return None
    mort=set(h)|set(b);tous={(x[:2],x[2:]):(w,cat((x[:2],x[2:]),b)) for x,w in s['v'].items() if not set(b)&{x[:2],x[2:]}};V={c:z for c,z in tous.items() if not mort&set(c)}
    if len(V)<12:return None
    C=compo(V);eq=100*s['eq'];need=100*payer/(pot+payer) if payer else None;typ=A[best];g=cat(h,b);face=payer>0;Q=[];ex=[];src=f'Solveur, adversaire solide, précision {s["pr"]:.1f} % du pot'.replace('.',',')
    # ce que fait l'adversaire face à ma meilleure mise
    pan=lambda i:_reponse(s,i,V,h,b)
    if typ in('Check','Fold','Call'):
        cand=[i for i in range(len(A)) if A[i] not in('Check','Fold','Call')];ib=min(cand,key=lambda i:perte[i]) if cand else None
    else:ib=best
    r=pan(ib) if ib is not None and str(ib) in s['r'] else None;blo=''
    if len(b)==5 and r:
        n=lambda T:100*sum(w*s['r'][str(ib)].get(c[0]+c[1],0) for c,(w,_) in T.items())/sum(w for w,_ in T.values());d=n(V)-n(tous)
        if abs(d)>=1.5 and (r['eq']<45):blo=(f"Tes cartes comptent : il se couche {n(V):.0f} % du temps contre {n(tous):.0f} % si tu avais des cartes neutres. **{'Elles enlèvent des mains qui paient' if d>0 else 'Elles enlèvent des mains qui se couchent'}**.")
    if len(b)==5 and face and g not in('fort',) and not blo:
        bat=lambda T:100*sum(w*((ev(*h,*b)<ev(*c,*b))+.5*(ev(*h,*b)==ev(*c,*b))) for c,(w,_) in T.items())/sum(w for w,_ in T.values());d=bat(V)-bat(tous)
        if abs(d)>=1.5:blo=f"Tes cartes comptent : tu bats {bat(V):.0f} % de sa range, contre {bat(tous):.0f} % avec des cartes neutres. **{'Tu bloques surtout ses bonnes mains' if d>0 else 'Tu bloques surtout ses bluffs'}**."
    # question 1 : lire sa range
    o=sorted(C,key=C.get,reverse=True);nom=dict(FA);seed=random.Random(ident)
    a_agi=any(not carte(t) for t in s['l'])
    if a_agi and seed.random()<.55:
        if C[o[0]]-C[o[1]]>=7:
            ch=[[Maj(nom[x]),2 if x==o[0] else 1 if C[x]>=.75*C[o[0]] else 0,f'{C[x]} % de sa range.'+(' C\'est le tas le plus gros.' if x==o[0] else ' Moins fréquent qu\'on ne croit.' if C[x]<15 else ' Présent, mais ce n\'est pas le plus gros tas.')] for x in o if C[x]>0 or x in('fort','top')][:4]
            Q.append(dict(comp='lire',d='Qu\'est-ce qu\'il a le plus souvent ?',ch=ch,ex=[f"Repars de sa range avant le flop, puis enlève les mains qui auraient joué autrement à chaque étape. Il lui reste surtout : **{nom[o[0]]}**, puis {nom[o[1]]}."],vis=[dict(t='mesure',titre='Sa range à ce moment',rows=[[Maj(nom[x]),C[x]] for x in o if C[x]],note=src+'.')],si=[],src='Section 9I du cerveau'))
        else:
            B=[(0,25,'Moins de 25 %'),(25,45,'Entre 25 et 45 %'),(45,65,'Entre 45 et 65 %'),(65,101,'Plus de 65 %')];j=next(i for i,z in enumerate(B) if z[0]<=eq<z[1])
            ch=[[z[2],2 if i==j else 1 if abs(i-j)==1 and min(abs(eq-z[0]),abs(eq-z[1]))<=5 else 0,'Tu gagnes %.0f %% du temps contre sa range.'%eq if i==j else 'Trop pessimiste.' if i<j else 'Trop optimiste.'] for i,z in enumerate(B)]
            Q.append(dict(comp='lire',d='Tu gagnes combien de fois contre sa range ?',ch=ch,ex=[f"Tu as {eq:.0f} % d'équité. Pour l'estimer, sépare sa range en tas et demande-toi lesquels tu bats."],vis=[dict(t='mesure',titre='Sa range à ce moment',rows=[[Maj(nom[x]),C[x]] for x in o if C[x]],note=src+'.')],si=[],src='Section 10 du cerveau'))
    # question 2 : décider
    bet=typ not in('Check','Fold','Call');tailles=sum(x not in('Check','Fold','Call') for x in A)
    if r:
        z=f"Face à {'cette mise' if bet else 'ta mise' if not face else 'ta relance'} de {f(val(A[ib]))} BB, il se couche **{r['fold']} %** du temps. "+(f"Quand il continue, tu gagnes {r['eq']} % du temps." if r['fold']<98 else '')
    if face:
        ex.append(f"Il te faut {need:.0f} % pour payer, tu as {eq:.0f} % contre sa range. "+('La cote y est.' if eq>need+3 else 'La cote n\'y est pas.' if eq<need-3 else 'C\'est à la limite.')+(' Mais la cote ne dit pas tout : il reste des rues à jouer, et tu ne verras pas toujours la fin du coup.' if len(b)<5 and typ=='Fold' and eq>need else ' Payer rapporte quand même : quand tu touches, tu gagnes d\'autres mises.' if len(b)<5 and typ=='Call' and eq<need else ''))
    else:ex.append(f"Tu gagnes {eq:.0f} % du temps contre sa range, avec {('une main très forte','une top paire ou mieux','une paire moyenne','un tirage','une hauteur as','une main vide')[('fort','top','moyen','tirage','as','rien').index(g)]}.")
    if r:
        val_=r['eq']>=50
        if bet:ex.append(z+(' C\'est une mise **pour la valeur** : tu veux être payé.' if val_ else ' C\'est un **bluff** : tu gagnes surtout quand il lâche.' if g in('rien','as') or r['eq']<25 else ' C\'est une mise mixte : il lâche souvent, et tu gardes des chances quand il paie.'))
        elif typ in('Check','Call'):ex.append(z+(' Attaquer fait partir les mains que tu bats et garde les meilleures.' if r['eq']<45 and eq>35 else ' Attaquer ne rapporte pas assez.' if r['eq']<50 else ' Attaquer reste possible, mais rapporte un peu moins.'))
    if blo:ex.append(blo)
    ch=[]
    for i,a in enumerate(A):
        pt=2 if i==best else 1 if perte[i]<=.25 or F[i]>=25 else 0;c=f"{perte[i]:.1f} BB".replace('.',',') if perte[i]>=.095 else 'presque rien'
        if i==best:
            w={'Fold':'Tu ne perds rien de plus. Les autres choix coûtent de l\'argent en moyenne.','Check':'Garder le pot petit rapporte le plus ici.','Call':'Payer rapporte le plus : tu gardes toutes ses mains moins bonnes.'}.get(typ,'C\'est ce qui rapporte le plus en moyenne.')
        else:
            u={'Fold':'Trop prudent','Check':'Tu laisses de l\'argent' if len(b)==5 else 'Tu laisses de l\'argent, et une carte gratuite','Call':'Payer ne suffit pas' if perte[i]<.6 or typ!='Fold' else 'Payer coûte cher'}.get(a) or (('Trop gros' if bet and val(a)>val(typ) else 'Trop petit') if bet else 'Trop agressif');w=f"{u}. Coût moyen : {c}."
        ch.append([libelle(a,payer,0),pt,w])
    vis=[dict(t='ev',rows=[[libelle(a,payer,0),round(E[i]/BB,2),round(F[i])] for i,a in enumerate(A)])]
    if face:vis.insert(0,dict(t='cote',pot=round(pot/BB,2),payer=round(payer/BB,2),eq=round(eq),lab='Contre toute sa range à ce moment.'))
    if r and r['c'] and r['fold']<98:vis.append(dict(t='mesure',titre='Ce qui continue face à '+('ta mise' if not face else 'ta relance'),rows=[[Maj(nom[x]),r['c'][x]] for x,_ in FA if r['c'][x]],note='Solveur.'))
    si=[]
    if bet and r and r['eq']<35:si.append(['Contre un joueur récréatif','Il se couche moins. Bluffe seulement si tu l\'as déjà vu lâcher une main.'])
    elif bet and r and r['eq']>=50:si.append(['Contre un joueur récréatif','Mise plus cher : il paie trop souvent.'])
    elif face and len(b)==5 and typ=='Call':si.append(['Contre un joueur récréatif','Une grosse mise à la river cache rarement un bluff. Avec une paire moyenne, couche-toi plus souvent.'])
    Q.append(dict(comp='taille' if bet and tailles>1 else 'agir',d='Que fais-tu ?',ch=ch,ex=ex,vis=vis,si=si,src=src))
    for i,q in enumerate(Q):q.update(b=len(b),pot=round(pot/BB,2),payer=round(payer/BB,2),hist=H if i==0 else [],bu=bu)
    ret={'Fold':'Pas assez d\'équité et peu d\'avenir : se coucher vaut mieux que payer « pour voir ».','Check':'Checker n\'est pas abandonner : ta main vaut plus dans un petit pot.','Call':'Payer garde ses mains moins bonnes et ses bluffs. Relancer les ferait partir.'}.get(typ) or ('Une bonne main se mise : cherche les mains moins bonnes qui paient.' if r and r['eq']>=50 else 'Un bluff marche quand il a beaucoup de mains à coucher et que tes cartes ne les enlèvent pas.' if r and r['eq']<25 else 'Quand il se couche souvent et que tu gardes des chances, attaquer vaut mieux que payer ou checker.')
    moi=POS[k][p];return dict(id=ident,g=['flop','turn','river'][rue],a='coucher' if typ=='Fold' else 'attente' if typ in('Check','Call') else 'mise',titre=f"{RU[rue]}, {moi}, {e} BB",moi=h,board=b,pos=f"Toi en {moi if moi!='BTN' else 'BTN'}, {'en position' if p else 'hors de position'}. {POS[k][2]}",eff=e,ret=ret,q=Q)
def _reponse(s,i,V,h,b):
    R=s['r'].get(str(i),{});T=sum(w for w,_ in V.values());fo=sum(w*R.get(c[0]+c[1],0) for c,(w,_) in V.items());C={c:(w*(1-R.get(c[0]+c[1],0)),k) for c,(w,k) in V.items() if w*(1-R.get(c[0]+c[1],0))>.004}
    if not C:return dict(fold=100,eq=0,c=None)
    random.seed(1);L=random.choices(list(C),[w for w,_ in C.values()],k=500);q=contre(h,b,L,None if len(b)>3 else 2500);return dict(fold=round(100*fo/T),eq=round(100*q),c=compo(C))
def ajouter(L):
    """L : solutions de solveur/spots.py. Ajoute les nouvelles questions à la banque."""
    B=json.load(open(BANQUE,encoding='utf8')) if os.path.exists(BANQUE) else [];vus={s['id'] for s in B};n=0
    for d in L:
        for s in d['spots']:
            i=f"{d['k']}{d['e']}{''.join(d['fl'])}{s['h']}{len(s['l'])}{s['l'][-1]}";s['pr']=d['precision']
            if i in vus:continue
            q=question(d['k'],d['e'],d['fl'],s,i)
            if q:B.append(q);vus.add(i);n+=1
    json.dump(B,open(BANQUE,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));return n
def preflop(n,rd):
    """questions avant le flop, tirées au hasard dans les charts, différentes à chaque page"""
    from interfaces import q_charts,SIT
    O=[]
    for j,q in enumerate(q_charts([s for s in SIT if s not in('bb_vs_sb_limp_3max',)],n,rd)):
        x=[c for c in q['ch']];mx=q['frq'];b=max(range(len(x)),key=lambda i:mx[i]);ch=[[c[0],2 if i==b else 1 if mx[i]>=25 else 0,(f'Ta chart le fait {mx[i]:.0f} % du temps.' if mx[i] else 'Ta chart ne le fait jamais avec cette main.')] for i,c in enumerate(x)]
        v='. '.join(f"**{a}** : {m.lower()}" for a,m in q['voi'] if a!=q['main'])
        O.append(dict(id=f"pre{q['main']}{q['bb']}{q['sit'][:12]}",g='pre',a='pre',titre=f"Préflop, {q['pos']}, {q['bb']} BB",moi=q['c'],board=[],pos=f"Toi en {q['pos']}. {q['gr']}",eff=q['bb'],ret='Regarde les mains voisines : la limite entre deux actions s\'apprend mieux que main par main.',
            q=[dict(comp='agir',b=0,pot=None,payer=0,bu='À toi',hist=[['Préflop',q['sit']+'.']],d='Que fais-tu ?',ch=ch,ex=[q['ex'],f'Les mains voisines à la même profondeur. {v}.'],vis=[],si=[],src='Charts contre un joueur récréatif, section 5C.3')]))
    return O
def banque():return json.load(open(BANQUE,encoding='utf8')) if os.path.exists(BANQUE) else []
def verifier(B):
    P=[]
    for s in B:
        for q in s['q']:
            if sum(c[1]==2 for c in q['ch'])!=1 or len(q['ch'])<2 or any(not c[2] for c in q['ch']):P.append(s['id'])
        c=s['moi']+s['board']
        if len(set(c))!=len(c):P.append(s['id']+' carte en double')
    return P
if __name__=='__main__':
    B=banque();print(len(B),'spots,',sum(len(s['q']) for s in B),'questions');print(collections.Counter(s['g'] for s in B),collections.Counter(s['a'] for s in B));print('Problèmes :',verifier(B) or 'aucun')
