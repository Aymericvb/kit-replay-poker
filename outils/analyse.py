"""python analyse.py mains.zip [autres fichiers] -o analyse.json
Calcule chaque décision du joueur : pot, cote, équité, écart avec les charts Expresso.
Affiche le bilan et une présélection de mains. Le JSON sert ensuite à preparer.py."""
import sys,json,argparse,collections,os,random
from mains import lire,MOI
from equite import contre,mains_adverses,famille,genre
ICI=os.path.dirname(os.path.abspath(__file__));N={'flop':3,'turn':4,'river':5}
CH=collections.defaultdict(list)
_p=os.path.join(ICI,'..','donnees','charts_preflop.json')
if os.path.exists(_p):
    for s,l,lo,hi,d in json.load(open(_p)):CH[s,l].append((lo,hi or 999,d))
NOM={'f':'fold','k':'check','c':'call','s':'tapis'}
def chart(spot,eff,main,label='Exploit'):
    """fréquences de la chart, ou None si elle ne couvre pas la situation"""
    L=[d for lo,hi,d in CH.get((spot,label),[]) if lo-.01<=eff<=hi+.01]
    if not L:return None
    if main not in L[0]:return None
    r=collections.Counter()
    for a,v in L[0][main].items():r[NOM.get(a,'relance' if a[0]=='r' else a)]+=v
    if 'allin' in spot:r['call']+=r.pop('tapis',0)
    return {k:v for k,v in r.items() if v}
def situation(h,avant,eff):
    """nom de la chart Expresso pour la décision préflop, d'après les actions déjà faites"""
    P=h['pos'];me=P[MOI];bb=h['bb'];hu=h['n']==2;f=[a for a in avant if a[2]!='F'];q=[P[a[1]] for a in f]
    def t(a):return 'limp' if a[2]=='C' else 'allin' if a[4] or a[3]/bb>=.8*eff else 'raise' if a[3]/bb<=2.5 else 'gros'
    T=[t(a) for a in f]
    if 'gros' in T:return None
    if hu:
        if me=='SB' and not f:return 'hu_sb_first_in'
        if me=='BB' and len(f)==1:return {'limp':'hu_bb_vs_sb_limp','raise':'hu_bb_vs_sb_raise','allin':'hu_bb_vs_sb_allin'}[T[0]]
        if me=='SB' and T[1:]==['allin'] :return 'hu_sb_vs_bb_iso_allin' if T[0]=='limp' else 'hu_sb_vs_bb_3bet_allin'
    elif h['n']==3:
        if me=='BTN':
            if not f:return 'btn_first_in_3max'
            if q[0]=='BTN' and T==['raise','allin']:return f'btn_vs_{q[1].lower()}_allin_3max'
        if me=='SB':
            if not f:return 'sb_btn_fold_3max'
            if q==['BTN']:return f'sb_vs_btn_{T[0]}_3max'
            if q==['SB','BB'] and T==['raise','allin']:return 'sb_vs_bb_3bet_allin_3max'
        if me=='BB':
            if q in(['BTN'],['SB']):return f'bb_vs_{q[0].lower()}_{T[0]}_3max'
            if q==['BTN','SB'] and T[1]=='limp' and T[0] in('limp','raise'):return f'bb_vs_btn_{T[0]}_sb_call_3max'
    return None
def decisions(h,calcul=True):
    """toutes les décisions du joueur, avec les chiffres utiles"""
    pot=h['ante'];mise=collections.Counter(h['posts']);reste={n:h['tapis'][n]-h['posts'].get(n,0)-h['antes'].get(n,0) for n in h['tapis']};vivants=list(h['tapis']);st='pre';O=[]
    for i,(s,n,a,v,ai) in enumerate(h['A']):
        if s!=st:pot+=sum(mise.values());mise.clear();st=s
        if n==MOI:
            mx=max(mise.values() or [0]);payer=min(max(0,mx-mise[n]),reste[n]);adv=[x for x in vivants if x!=MOI]
            eff=min(h['tapis'][MOI],max(h['tapis'][x] for x in adv))/h['bb'] if adv else 0
            # la partie d'une mise que je ne peux pas couvrir ne compte pas
            plafond=mise[n]+reste[n];p=pot+sum(min(x,plafond) for x in mise.values())
            d=dict(i=i,rue=s,action=a,montant=v,tapis=ai,pot=round(p,2),payer=round(payer,2),adversaires=len(adv),reste=round(reste[n],2),eff_bb=round(eff,1))
            if payer>0:d['besoin']=round(100*payer/(p+payer),1)
            if s=='pre':
                spot=situation(h,h['A'][:i],eff) if h['mode']=='Expresso' else None
                if spot:
                    e=eff
                    if 'allin' in spot:e=min(h['tapis'][MOI],max(x[3] for x in h['A'][:i] if x[2]=='R'))/h['bb']
                    x=chart(spot,e,h['main'])
                    if x:
                        jeu={'F':'fold','X':'check','C':'call','B':'relance','R':'relance'}[a]
                        if a=='R' and (ai or v/h['bb']>=.8*eff):jeu='tapis'
                        if a=='C' and 'limp' in spot and h['pos'][MOI]=='BB':jeu='check'
                        if 'allin' in spot and jeu in('tapis','relance'):jeu='call'
                        fr=x.get(jeu,0);best=max(x,key=x.get);A={'relance','tapis'}
                        d['chart']=dict(situation=spot,frequences=x,joue=jeu,ecart='non' if fr>=5 else 'taille' if jeu in A and best in A else 'oui')
                        g=chart(spot,e,h['main'],'GTO')
                        if g:d['chart']['gto']=g
                    elif 'allin' in spot:pass
            else:
                b=h['board'][:N[s]];c=h['cartes'].split();d['board']=' '.join(b);d['ma_main']=famille(c,b)[2:]
                if calcul and payer>0:
                    k=len(adv)
                    for nom,w in(('eq_valeur','V'),('eq_paire_ou_tirage','VPD')):
                        q=contre(c,b,mains_adverses(c,b,w),2500)
                        if q is not None:d[nom]=round(100*q**k,1)
                    lo,hi=d.get('eq_valeur',0),d.get('eq_paire_ou_tirage',0);tot=p+payer
                    if a=='F':d['cout_bb']=round(max(0,hi/100*tot-payer)/h['bb'],2);d['net_meme_contre_valeur']=lo>d['besoin']+2
                    elif a=='C':d['cout_bb']=round(max(0,payer-hi/100*tot)/h['bb'],2)
            O.append(d)
        if a in'CB':mise[n]+=v;reste[n]-=v
        elif a=='R':reste[n]-=v-mise[n];mise[n]=v
        elif a=='F':vivants.remove(n)
    return O
def note(h):
    """score de présélection : le coût estimé d'abord, puis les écarts de chart, un peu la taille du coup"""
    s=0;R=[]
    for d in h['decisions']:
        c=d.get('cout_bb',0);q=1 if d.get('net_meme_contre_valeur') or d['action']=='C' else .5
        if c>.3:s+=min(c,8)*q;R.append(f"{d['rue']} : {'fold' if d['action']=='F' else 'call'}, il fallait {d['besoin']} %, équité {d.get('eq_valeur')} à {d.get('eq_paire_ou_tirage')} %")
        e=d.get('chart',{}).get('ecart')
        if e=='oui':s+=.8;R.append(f"préflop : {d['chart']['joue']}, la chart dit {d['chart']['frequences']}")
        elif e=='taille':s+=.25;R.append(f"préflop : {d['chart']['joue']} au lieu de {d['chart']['frequences']}")
    post=[d for d in h['decisions'] if d['rue']!='pre']
    if post:s+=min(abs(h['net'])/h['bb'],15)*.08+.15*len(post)
    return round(s,2),R
def bilan(L):
    B=dict(mains=len(L),expressos={},folds={},prefl={});G=collections.OrderedDict()
    for h in L:G.setdefault((h['site'],h['partie']),[]).append(h)
    ex=[g for g in G.values() if g[0]['mode']=='Expresso'];R=[]
    for g in ex:
        f=next((h['fin'] for h in g if 'fin' in h),None);r=g[0].get('resultat')
        if r:R.append((r[0],r[1],r[2]))
        elif f:R.append((g[0]['buy'],f[0],f[1]))
    B['expressos']=dict(joues=len(ex),resultat_connu=len(R),gagnes=sum(x[1]==1 for x in R),mises=round(sum(x[0] for x in R),2),gains=round(sum(x[2] for x in R),2))
    for s in('flop','turn','river'):
        q=[d['action'] for h in L for d in h['decisions'] if d['rue']==s and d['payer']>0 and d['adversaires']==1]
        if q:B['folds'][s]=f"{q.count('F')} sur {len(q)}, {100*q.count('F')/len(q):.0f} %"
    c=[d['chart'] for h in L for d in h['decisions'] if 'chart' in d]
    if c:
        o=[x for x in c if x['ecart']=='oui'];t=[x for x in c if x['ecart']=='taille']
        B['prefl']=dict(comparees=len(c),ecarts=len(o),taille_seulement=len(t),top=collections.Counter(f"{x['situation']} : {max(x['frequences'],key=x['frequences'].get)} > {x['joue']}" for x in o).most_common(6))
    f=[d for h in L for d in h['decisions'] if d['action']=='F' and d['rue']!='pre' and d['adversaires']==1]
    B['folds_nets_a_corriger']=sum(bool(d.get('net_meme_contre_valeur')) for d in f);B['folds_postflop_en_duel']=len(f)
    return B
def ligne(h):
    P=h['pos'];o='';s0=''
    for s,n,a,v,ai in h['A']:
        if s!=s0:o+=f" | {s}"+(' '+' '.join(h['board'][:N[s]]) if s in N else '');s0=s
        o+=f" {'MOI' if n==MOI else P[n]}:{a}"+(f'{v:g}' if v else '')+('!' if ai else '')
    return o[3:]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('fichiers',nargs='+');p.add_argument('-o',default='analyse.json');p.add_argument('--depuis',help='AAAA-MM-JJ');p.add_argument('--mode',help='Expresso, Tournoi ou Cash');p.add_argument('--top',type=int,default=15);a=p.parse_args()
    random.seed(1);L=lire(a.fichiers)
    if a.depuis:L=[h for h in L if h['date']>=a.depuis]
    if a.mode:L=[h for h in L if h['mode'].lower().startswith(a.mode.lower()[:4])]
    if not L:sys.exit('Aucune main lue. Vérifier le format des fichiers.')
    ko=[h['id'] for h in L if not h['ok']]
    for h in L:h['decisions']=decisions(h);h['score'],h['raisons']=note(h)
    B=bilan(L);json.dump(dict(bilan=B,mains=L),open(a.o,'w'),ensure_ascii=False)
    print('MAINS LUES',len(L),'| pots incohérents',len(ko),'|',dict(collections.Counter(h['mode'] for h in L)),'|',L[0]['date'],'au',L[-1]['date'])
    print('BILAN',json.dumps(B,ensure_ascii=False,indent=1))
    print('\nPRÉSÉLECTION (à vérifier main par main ; les coûts supposent une paire ou un tirage en face)')
    for h in sorted(L,key=lambda h:-h['score'])[:a.top]:
        print(f"\nno {h['no']} | score {h['score']} | {h['date']} | {h['mode']} {h['n']}j | {h['pos'][MOI]} {h['cartes']} | {h['tapis'][MOI]/h['bb']:.0f} BB | net {h['net']/h['bb']:+.1f} BB\n   {ligne(h)}"+(f"\n   montré : {h['montre']}" if h['montre'] else ''))
        for r in h['raisons']:print('   -',r)
    print('\nÉcrit :',a.o)
