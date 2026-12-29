"""Mesure exacte de l'effet de tes cartes sur la range adverse.
python3 outils/bloqueurs.py preflop K8o K9o A5s --eff 25 --pos BB [--gto]
     il ouvre à 2x au bouton, tu fais tapis : combien de fois il se couche avec chaque main, et ce que ça rapporte
python3 outils/bloqueurs.py pousser K2o 87o A2o --eff 8
     tête-à-tête : tu fais tapis en SB, il paie selon la chart
python3 outils/bloqueurs.py groupes --moi "Ah Ts" --board "Kh 8h 3c 5s 2d" --paie "KQ,KJ,K9s,88" --couche "QJs,JTs,T9s"
     river : combos qui paient et qui se couchent, avant et après tes cartes (ou --valeur et --bluffs face à une mise)
Un bloqueur ne compte que s'il touche des mains que l'adversaire a VRAIMENT dans cette situation. Voir 9K du cerveau."""
import argparse,os,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equite import combos,contre
def cb(h):return sorted(combos(h))
def pc(x):return f'{100*x:.1f} %'.replace('.',',')
def _chart(s,e,l):
    from interfaces import charts
    return next((d for a,b,lo,hi,d in charts() if a==s and b==l and lo-.01<=e<(hi or 999)),None)
def ranges(quoi,eff,pos='BB',l='Exploit'):
    """liste (main, part jouée, part qui continue)"""
    from interfaces import norm
    if quoi=='preflop':
        o,r=_chart('btn_first_in_3max',eff,l),_chart(f'btn_vs_{pos.lower()}_allin_3max',eff,l)
        if not o or not r:sys.exit('Pas de chart à cette profondeur')
        return [(h,norm(o[h],'x')[3]/100,norm(r[h],'allin')[2]/100 if h in r else 0) for h in o if norm(o[h],'x')[3]>0]
    r=_chart('hu_bb_vs_sb_allin',eff,l);return [(h,1,norm(r[h],'allin')[2]/100) for h in r]
def effet(R,moi):
    """(combos, folds, liste de ceux qui continuent) une fois mes cartes retirées ; moi=None : sans bloqueur"""
    m=set(moi or ());T=F=0;K=[]
    for h,w,c in R:
        L=[x for x in cb(h) if not m&set(x)];T+=w*len(L);F+=w*(1-c)*len(L);K+=[(x,w*c) for x in L if w*c>0]
    return T,F,K
def tapis(R,main,eff,quoi='preflop',pos='BB',n=30000):
    """gain du tapis en BB par rapport à un fold"""
    moi=cb(main)[0];T,F,K=effet(R,moi);f=F/T;random.seed(1);L=random.choices([x for x,_ in K],[w for _,w in K],k=4000);q=contre(moi,[],L,n)
    if quoi=='preflop':mort,moi_=(3+.5,1) if pos=='BB' else (3+.5,.5)     # 2 du bouton + blindes ; je risque le reste
    else:mort,moi_=1.5,.5
    # pot si payé : les deux tapis + l'argent mort des autres
    autre=(mort-2-moi_) if quoi=='preflop' else 0;ev=f*mort+(1-f)*(q*(2*eff+autre)-(eff-moi_));return dict(main=main,fold=f,combos=sum(w for _,w in K),eq=q,ev=ev)
def groupes(moi,board,G):
    m,b=set(moi),set(board);S=[]
    for n,r in G:
        a=[x for x in combos(r) if not b&set(x)];z=[x for x in a if not m&set(x)];S.append((n,len(a),len(z)))
    return S
def lecon(n=10,rd=random):
    """questions de la leçon « bloqueurs » : cas résolus au solveur, et comptes refaits à chaque fois"""
    Q=[];q=lambda sit,c,ch,ex,b=(),info=(),tb=None:Q.append(dict(t='blo',sit=sit,c=c,b=list(b),ch=ch,ex=ex,info=[list(x) for x in info],tb=tb))
    R=['Kh','8h','3c','5s','2d'];A=['Ks','9s','4d','2c','7s'];inf=[('Toi','BTN'),('Pot','16,5 BB'),('Tapis','17 BB')];ib=[('Toi','BB'),('Pot','16,5 BB'),('Il fait','tapis 17 BB')]
    tr=['Part de tapis, main vide du bouton',[['Aucun cœur',94],['Un cœur',53],['Deux cœurs',41]]];ta=['Part de tapis, main vide du bouton',[['Un pique',94],['Aucun pique',7]]]
    q('Tu as misé flop et turn, il a payé. La couleur a raté. Il checke. Tapis en bluff ?',['Jh','Th'],[['Tapis',0],['Checker',1]],"Tes deux cœurs sont ceux de ses tirages ratés, donc des mains qui se seraient couchées. Il lui reste plus de rois. Le solveur ne pousse jamais J♥T♥ ici.",R,inf,tr)
    q('Tu as misé flop et turn, il a payé. La couleur a raté. Il checke. Tapis en bluff ?',['Jc','Tc'],[['Tapis',1],['Checker',0]],"Aucun cœur dans ta main : tous ses tirages ratés sont encore là, et ils se couchent. Le solveur pousse 98 % du temps.",R,inf,tr)
    q('Un pique tombe à la river et complète la couleur. Il checke. Tapis en bluff ?',['As','5d'],[['Tapis',1],['Checker',0]],"Tu n'as rien, mais ton as de pique lui enlève la meilleure couleur et plusieurs autres. Le solveur pousse à chaque fois.",A,inf,ta)
    q('Un pique tombe à la river et complète la couleur. Il checke. Tapis en bluff ?',['Ah','5d'],[['Tapis',0],['Checker',1]],"Même main, mais sans pique : il peut avoir toutes ses couleurs. Le solveur checke à chaque fois. L'as seul ne suffit pas, c'est l'as de pique qui compte.",A,inf,ta)
    q('Un pique complète la couleur, il fait tapis. Quelle paire de 9 est le meilleur call ?',['9c','8s'],[['9♣8♠',1],['9♣8♥',0],['Les deux pareil',0]],"Le 8♠ lui enlève des couleurs. Le solveur paie 83 % du temps avec, 5 % sans. La force de la main est pourtant la même.",A,ib,['Part de call de la BB avec une paire de 9',[['Avec un pique',57],['Sans pique',2]]])
    q('La couleur a raté, il fait tapis. Un cœur dans ta main, avec une paire de rois : tu changes quoi ?',['Kd','Jh'],[['Je me couche',0],['Je paie quand même',1]],"Une paire de rois paie toujours ici. Le cœur t'enlève quelques-uns de ses bluffs et te coûte environ 1,3 BB en moyenne, mais la main reste bien assez forte. Un bloqueur départage les mains limites, pas les bonnes.",R,ib)
    q("Tu ouvres au bouton, il paie en BB. Ton as bloque-t-il vraiment AA chez lui ?",['Ad','7d'],[['Oui, 3 combos en moins',0],['Presque pas : il aurait relancé AA',1]],"Un bloqueur ne compte que sur des mains qu'il peut avoir. AA aurait relancé avant le flop. Ton as bloque plutôt ses petits as.")
    q("La couleur est arrivée et tu as l'as de cette couleur, sans rien d'autre. En face, un joueur qui paie tout. Bluff ?",['As','5d'],[['Oui, j\'ai le bloqueur parfait',0],['Non, il ne se couche pas',1]],"Le bloqueur réduit ses bonnes mains, il ne le rend pas capable de se coucher. La tendance du joueur passe avant : contre lui, garde tes tapis pour tes bonnes mains.",A,inf)
    S=groupes(['Kc','Kd'],['Kh','8s','3c'],[('paie','KJ,KT,K9,K8s,K7,K6,K5,K4s,K3s,K2s,88,33')])[0]
    q('Brelan de rois au flop. Quel est le défaut de ta main ?',['Kc','Kd'],[['Elle bloque les mains qui paient',1],['Elle bloque ses bluffs',0],['Aucun, je mise toujours gros',0]],f"Il ne reste qu'un roi. Sur {S[1]} combos de rois et de brelans qui paieraient, il en reste {S[2]}. Une petite mise ou un check de temps en temps lui laisse le temps de toucher quelque chose.",['Kh','8s','3c'],[('Pot','4,5 BB')])
    q("Le coup est checké jusqu'à la river, la couleur a raté. Ton tirage raté est-il un mauvais bluff ?",['Js','Ts'],[['Oui, comme toujours',0],['Non, ici il convient',1]],"L'exception à connaître. S'il avait eu un tirage, il aurait souvent misé avant. Il en a donc peu, et tu ne bloques presque aucun fold.",['Qs','8s','3d','4c','2h'],[('Actions','tout checké')])
    # comptes refaits à chaque leçon
    for quoi,eff,pos,l in rd.sample([('preflop',25,'BB','GTO'),('preflop',25,'SB','Exploit'),('preflop',17,'BB','Exploit'),('preflop',13,'BB','Exploit'),('pousser',8,'BB','Exploit'),('pousser',10,'BB','Exploit')],3):
        G=ranges(quoi,eff,pos,l);T,F,_=effet(G,None);z={}
        for h in rd.sample(['A8o','A5s','A2o','A9o'],1)+rd.sample(['K9o','Q9o','J9o','K8o','Q8o'],2)+rd.sample(['87s','76s','T9s','65s'],1):t,f,_=effet(G,cb(h)[0]);z[h]=100*f/t
        o=sorted(z,key=z.get,reverse=True);c=cb(o[0])[0]
        if z[o[0]]-z[o[1]]<.7:continue
        m=[[h,int(h==o[0])] for h in z];rd.shuffle(m)
        q('Tapis au bouton, en tête-à-tête. Avec quelle main se couche-t-il le plus ?' if quoi=='pousser' else 'Le bouton ouvre à 2 BB, tu fais tapis. Avec quelle main se couche-t-il le plus ?',[],m,f"{o[0]} : son as enlève des paires d'as et des gros as, qui paient presque toujours. Entre les autres, l'écart est faible : là, c'est l'équité qui décide.",(),[('Toi','SB' if quoi=='pousser' else pos),('Tapis',f'{eff} BB')],['Il se couche',[[h,round(z[h],1)] for h in o]])
    a,b=rd.choice(['AK','AQ','KQ','QJ']);M={1:16,2:12,3:9};k=rd.choice([2,3]);c=[a+'s',b+'d'] if k==3 else [a+'s','4d'];n_=M[k];r=sorted({16,12,9,8});
    q(f'Combien de combos de {a}{b} lui reste-t-il ?',c,[[str(x),int(x==n_)] for x in r],f"{a}{b} fait 16 combos au départ : 4 cartes fois 4. "+("Tu tiens une carte de chaque : 3 fois 3 = 9." if k==3 else f"Tu tiens un {a} : 3 fois 4 = 12."))
    p=rd.choice('AKQ');q(f'Combien de combos de {p}{p} lui reste-t-il ?',[p+'h','5h'],[['6',0],['3',1],['1',0]],f"Une paire fait 6 combos. Dès que tu tiens un {p}, il en reste 3. Moitié moins.")
    q("Bouton à 25 BB, il ouvre à 2 BB. Tu es en SB avec K8. Le roi bloque, le 8 laisse ses folds. 3-bet ?",['Kd','8c'],[['3-bet',0],['Payer',0],['Me coucher',1]],"Ton raisonnement sur K8 est juste, mais il vaut un demi-point de folds. Tu seras hors de position, avec une main qui gagne 31 % du temps une fois payée, et la BB peut encore se réveiller. Les deux charts se couchent.",(),[('Toi','SB'),('Tapis','25 BB')],['Il se couche si tu fais tapis',[['A8o',77.5],['K8o',76.1],['Sans bloqueur',75.8],['K9o',75.5]]])
    q("Bouton à 25 BB, contre un bon joueur, tu es en BB. Une de ces mains se pousse, l'autre se paie. Laquelle pousser ?",[],[['K8s',1],['K9s',0]],"K9s est assez bon pour payer, ce serait dommage de le transformer en bluff. K8s l'est moins, il bloque aussi AK et KK, et son 8 gêne moins de folds que le 9. C'est l'ordre à retenir : d'abord « est-ce un bon call ? », ensuite le bloqueur.",(),[('Toi','BB'),('Tapis','25 BB')],['Il se couche si tu fais tapis',[['K8s',68.7],['K9s',67.9]]])
    fixe=Q[:10];autre=Q[10:];rd.shuffle(fixe);rd.shuffle(autre);k=max(1,round(n*.6));return (fixe[:k]+autre+fixe[k:])[:n]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('quoi',choices=['preflop','pousser','groupes']);p.add_argument('mains',nargs='*');p.add_argument('--eff',type=float,default=25);p.add_argument('--pos',default='BB',choices=['BB','SB']);p.add_argument('--gto',action='store_true')
    for x in('moi','board','paie','couche','valeur','bluffs'):p.add_argument('--'+x)
    a=p.parse_args()
    if a.quoi=='groupes':
        G=[(n,getattr(a,n)) for n in('paie','couche','valeur','bluffs') if getattr(a,n)]
        if not a.moi or not a.board or len(G)!=2:sys.exit('Donne --moi, --board et deux groupes : --paie et --couche, ou --valeur et --bluffs')
        S=groupes(a.moi.split(),a.board.split(),G)
        for n,x,y in S:print(f'{n:<8} {x} combos -> {y}'+(f'  ({x-y} bloqués)' if x>y else '  (rien de bloqué)'))
        (_,x1,y1),(n,x2,y2)=S;print(f'Part « {n} » : {pc(x2/(x1+x2))} -> {pc(y2/(y1+y2))}')
    else:
        R=ranges(a.quoi,a.eff,a.pos,'GTO' if a.gto else 'Exploit');T,F,_=effet(R,None);print(f'Sans aucun bloqueur : il se couche {pc(F/T)} du temps')
        for h in a.mains:
            x=tapis(R,h,a.eff,a.quoi,a.pos);print(f"{h:<4} il se couche {pc(x['fold'])} ({100*(x['fold']-F/T):+.1f})  {x['combos']:.0f} combos continuent  équité payé {pc(x['eq'])}  tapis {x['ev']:+.2f} BB")
        print('Le bloqueur ne change que la première colonne. Compare avec la chart avant de conclure : un call ou un fold peut rapporter plus.')
