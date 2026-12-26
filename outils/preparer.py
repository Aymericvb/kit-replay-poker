"""python preparer.py analyse.json 276 345 -o mains.json
Prépare le replay des mains choisies (numéros « no »). Les tapis, mises et pots sont déjà justes.
Il reste à remplir, pour chaque étape « decision » : avis (note, dire, texte), et si utile question, reponse, explications.
Relire aussi « dire », « onglet » et « a_retenir ». Puis lancer page.py."""
import sys,json,argparse,copy
from mains import MOI
VAL={'A':'as','K':'roi','Q':'dame','J':'valet','T':'dix','9':'neuf','8':'huit','7':'sept','6':'six','5':'cinq','4':'quatre','3':'trois','2':'deux'}
COUL={'h':'cœur','d':'carreau','c':'trèfle','s':'pique'};ART={'A':'un as','Q':'une dame'}
RUE={'pre':'Préflop','flop':'Flop','turn':'Turn','river':'River'}
def f(x):return f'{x:.2f}'.replace('.',',') if x%1 else f'{int(x)}'
def mt(x):return '{'+format(round(x,2),'.10g')+'}' # montant : la page l'affiche en BB ou en jetons
def carte(c):return ART.get(c[0],'un '+VAL[c[0]])+' de '+COUL[c[1]]
def prep(h):
    P=h['pos'];bb=h['bb'];nom=lambda n:'Tu' if n==MOI else {'BTN':'Le bouton','SB':'La petite blinde','BB':'La grosse blinde'}.get(P[n],P[n]) if h['n']>2 else 'Il'
    adv=[n for n in h['tapis'] if n!=MOI]
    ordre=['UTG','UTG+1','UTG+2','LJ','HJ','CO','BTN','SB','BB'];rg=lambda n:ordre.index(P[n]) if P[n] in ordre else 9;adv.sort(key=lambda n:(rg(n)-rg(MOI))%10) # dans le sens de la table, à partir de ma gauche
    # au-delà de 5 adversaires, ne montrer que ceux qui jouent
    if len(adv)>5:
        joue={a[1] for a in h['A'] if a[2]!='F'}|{n for n in adv if P[n] in('SB','BB')};adv=[n for n in adv if n in joue][:5]
    R=lambda x:round(x,2);t={n:v-h['antes'].get(n,0) for n,v in h['tapis'].items()};m={}
    for n,v in h['posts'].items():t[n]-=v;m[n]=v
    pot=h['ante'];b=0;couche=set();E=[]
    def etat(sur=None,tag=None,montre=None):
        return dict(moi=[R(t[MOI]),R(m.get(MOI,0))],adv=[dict(t=R(t[n]),m=R(m.get(n,0)),**({'f':1} if n in couche else {}),**({'c':montre[n].split()} if montre and n in montre else {})) for n in adv],pot=R(pot+sum(v for n,v in m.items() if n!=MOI and n not in adv)),b=b,**({'sur':'moi' if sur==MOI else adv.index(sur)} if sur==MOI or sur in adv else {}),**({'tag':tag} if tag else {}))
    a,c=h['cartes'].split()
    E.append(dict(type='recit',etat=etat(MOI),dire=f"Tu es {({'BTN':'au bouton','SB':'en petite blinde','BB':'en grosse blinde'}).get(P[MOI],'en position '+P[MOI])} avec {VAL[a[0]]} et {VAL[c[0]]}{' assortis' if a[1]==c[1] else ' dépareillés' if a[0]!=c[0] else ''}. Tu as {round(h['tapis'][MOI]/bb)} blindes."))
    st='pre';D={d['i']:d for d in h['decisions']};folds=[]
    def vide():
        if folds:E.append(dict(type='recit',etat=etat(),dire=', '.join(folds[:1])+(' se couche.' if len(folds)==1 else f' et {len(folds)-1} autre{"s" if len(folds)>2 else ""} se couchent.')));folds.clear()
    def rendre():
        q=sorted(m.values(),reverse=True)
        if len(q)>1 and q[0]>q[1]:n=max(m,key=m.get);t[n]+=q[0]-q[1];m[n]=q[1]
    def rue(s):
        nonlocal pot,b,st
        # rendre la part non suivie avant de ramasser
        rendre();pot+=sum(m.values());m.clear();st=s;b={'flop':3,'turn':4,'river':5}[s];c=h['board'][:b]
        E.append(dict(type='recit',etat=etat(),dire=(f"Le flop : {', '.join(carte(x) for x in c)}." if b==3 else f"{'La turn' if b==4 else 'La river'} : {carte(c[-1])}.")+f" Il y a {mt(pot)} au milieu."))
    for i,(s,n,k,v,ai) in enumerate(h['A']):
        if s!=st:vide();rue(s)
        avant=etat(MOI)
        if k in'CB':m[n]=m.get(n,0)+v;t[n]-=v
        elif k=='R':
            t[n]-=v-m.get(n,0);m[n]=v;x=m.get(MOI,0)+t[MOI]
            # face à moi seul, la part que je ne peux pas couvrir lui revient
            if n!=MOI and v>x and MOI not in couche and len(h['tapis'])-len(couche)==2:t[n]+=v-x;m[n]=x
        else:
            if k=='F':couche.add(n)
        mot={'F':'Fold','X':'Check','C':'Limp' if s=='pre' and max([0]+[x[3] for x in h['A'][:i] if x[0]=='pre' and x[2]=='R'])==0 else 'Paie','B':f'Mise {mt(v)}','R':f'Relance {mt(v)}'}[k]
        if ai:mot='Tapis' if k!='C' else 'Paie à tapis'
        tag=dict(q='moi' if n==MOI else adv.index(n) if n in adv else 0,m=mot)
        if n==MOI:
            vide();E.append(dict(type='decision',rue=RUE[s],action=mot.lower(),avant=avant,apres=etat(MOI,tag),faits={x:y for x,y in D[i].items() if x not in('i',)},question=None,reponse=None,explications=[],avis=None))
        elif k=='F' and s=='pre' and h['n']>3:folds.append(nom(n))
        else:
            vide();verbe={'F':'se couche','X':'checke','C':'limpe' if mot=='Limp' else 'paie','B':f'mise {mt(v)}','R':f'relance à {mt(v)}'}[k]
            if ai:verbe='fait tapis' if k!='C' else 'paie à tapis'
            E.append(dict(type='recit',etat=etat(n,tag),dire=f'{nom(n)} {verbe}.'))
    vide()
    if len(h['board'])>b:rendre();pot+=sum(m.values());m.clear();b=len(h['board']);E.append(dict(type='recit',etat=etat(),dire='Les dernières cartes tombent.'))
    if h['montre']:E.append(dict(type='recit',etat=etat(None,None,h['montre']),dire="L'abattage : "+', '.join(f"{nom(n).replace('Le ','le ').replace('La ','la ').replace('Il','il')} montre {' et '.join(VAL[x[0]] for x in c.split())}" for n,c in h['montre'].items())+'.'))
    return dict(no=h['no'],onglet=f"{h['main']} {P[MOI]}",info=f"{h['mode']}{' '+f(h['buy'])+' €' if h['buy'] else ''}, blindes {f(bb/2)}/{f(bb)}, {h['date'][8:10]}/{h['date'][5:7]}",moi=dict(nom='Toi, '+P[MOI],cartes=h['cartes'].split()),adv=[P[n] for n in adv],board=h['board'],bb=bb,net_bb=round(h['net']/bb,1),gagnants=[['moi' if n==MOI else adv.index(n),R(v)] for n,v in h['gagne'].items() if n==MOI or n in adv],etapes=E,a_retenir=None)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('analyse');p.add_argument('numeros',type=int,nargs='+');p.add_argument('-o',default='mains.json');a=p.parse_args()
    J=json.load(open(a.analyse));M={h['no']:h for h in J['mains']}
    json.dump(dict(titre='Replay commenté',bilan=None,consignes=[],mains=[prep(M[n]) for n in a.numeros]),open(a.o,'w'),ensure_ascii=False,indent=1);print('Écrit :',a.o,'| à remplir : avis, a_retenir, bilan, consignes')
