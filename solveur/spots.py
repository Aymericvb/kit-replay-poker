"""Fabrique de nouveaux spots de quiz : flops, profondeurs, positions et mains tirés au hasard, corrigés au solveur.
python3 solveur/spots.py -n 5 --graine 42      résout 5 flops de plus et ajoute environ 60 décisions à donnees/spots.json
Une à trois minutes par flop. Lancer solveur/installer.sh une fois avant. Sans solveur, le quiz pioche dans la banque existante."""
import argparse,json,os,random,subprocess,sys,time
I=os.path.dirname(os.path.abspath(__file__));R=os.path.join(I,'..');sys.path.insert(0,os.path.join(R,'outils'))
from interfaces import charts,norm
from equite import D
B=os.path.join(I,'moteur/target/release/examples/spots');C=charts();BB=100
def chart(s,e):return next(d for a,b,lo,hi,d in C if a==s and b=='Exploit' and lo-.01<=e<(hi or 999))
def rg(s,e,k):
    d=chart(s,e);return ','.join(f"{h}:{norm(d[h],s)[k]/100:g}" for h in d if norm(d[h],s)[k]>0)
# clé : part du tirage, profondeurs, (range hors de position), (range en position), mise préflop, argent mort
SC={'btn':(4,(12,12,14,15,15,18,18,25),('bb_vs_btn_raise_3max',2),('btn_first_in_3max',3),2,.5),
'hu2':(3,(10,12,12,14,16,20),('hu_bb_vs_sb_raise',2),('hu_sb_first_in',3),2,0),
'limp':(4,(7,8,8,10,10,12,15),('hu_bb_vs_sb_limp',1),('hu_sb_first_in',2),1,0),
'sbl':(1,(8,10,14),('sb_btn_fold_3max',2),('bb_vs_sb_limp_3max',1),1,0),
'sbr':(1,(12,14,14,18),('sb_btn_fold_3max',3),('bb_vs_sb_raise_3max',2),2,0)}
def un(rd,n,sortie):
    k=rd.choices(list(SC),[v[0] for v in SC.values()])[0];_,E,o,i,m,mort=SC[k];e=rd.choice(E);fl=''.join(rd.sample(D,3));t=rd.choice(['33%','50%','75%']+(['33%, 75%'] if e<16 else []));O,P=rg(*[o[0],e,o[1]]),rg(*[i[0],e,i[1]])
    if not O or not P:return None
    r=subprocess.run([B,O,P,fl,str(round((2*m+mort)*BB)),str((e-m)*BB),t,str(rd.randrange(1,10**9)),str(n),sortie],capture_output=True,text=True)
    if r.returncode:print(k,e,fl,'échec',r.stderr[-80:]);return None
    d=json.load(open(sortie));d.update(k=k,e=e,fl=[fl[j:j+2] for j in(0,2,4)]);return d
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('-n',type=int,default=5);p.add_argument('--graine',type=int);p.add_argument('--mains',type=int,default=12);p.add_argument('--brut',help='dossier où garder les solutions');a=p.parse_args()
    if not os.path.exists(B):sys.exit('Solveur non installé : sh solveur/installer.sh')
    import tempfile;br=a.brut or tempfile.mkdtemp();os.makedirs(br,exist_ok=True);g=a.graine if a.graine is not None else random.randrange(10**6);rd=random.Random(g);L=[]
    for j in range(a.n):
        t=time.time();d=un(rd,a.mains,os.path.join(br,'t.json'))
        if d:json.dump(d,open(os.path.join(br,f'{g}_{j}.json'),'w'));L.append(d);print(d['k'],d['e'],''.join(d['fl']),len(d['spots']),'spots',round(time.time()-t),'s',flush=True)
    from generateur import ajouter;print(ajouter(L),'décisions ajoutées à donnees/spots.json')
