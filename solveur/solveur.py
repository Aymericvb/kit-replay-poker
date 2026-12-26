"""Résout une main rue par rue (deux joueurs, à partir du flop). Lancer installer.sh une fois avant.
python solveur.py --oop RANGE --ip RANGE --flop "7h9hJs" --pot 240 --tapis 283 --main QcTh --ligne "b84,a" [--tailles-oop "33%, a"] [--tailles-ip "50%, a"]
Ligne : x check, c call, f fold, a tapis, b84 mise de 84, r227 relance à 227 (taille la plus proche), ou une carte (4h) pour la turn et la river.
--tapis est ce qu'il reste au plus petit des deux APRÈS le préflop. Ranges : 99-22,AJs-A2s,KTs+,QJo:0.5"""
import argparse,subprocess,os,json,tempfile
I=os.path.dirname(os.path.abspath(__file__));B=os.path.join(I,'moteur/target/release/examples/ligne')
p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
for x in('oop','ip','flop','pot','tapis','main'):p.add_argument('--'+x,required=True)
p.add_argument('--json',help='garde le résultat pour interfaces.py solveur');p.add_argument('--bb',type=float,default=0);p.add_argument('--ligne',default='');p.add_argument('--tailles-oop',default='33%, 65%, a');p.add_argument('--tailles-ip',default='50%, a');a=p.parse_args()
if not os.path.exists(B):raise SystemExit('Solveur non installé : sh solveur/installer.sh')
o=os.path.join(tempfile.mkdtemp(),'s.json');n=lambda x:str(round(float(x)))
subprocess.run([B,a.oop,a.ip,a.flop.replace(' ',''),n(a.pot),n(a.tapis),a.tailles_oop,a.tailles_ip,a.ligne.replace(' ',''),a.main.replace(' ',''),o],check=True)
E=json.load(open(o))
if a.json:json.dump(dict(oop=a.oop,ip=a.ip,flop=a.flop.replace(' ',''),pot=float(a.pot),tapis=float(a.tapis),main=a.main.replace(' ',''),ligne=a.ligne,bb=a.bb,etapes=E),open(a.json,'w'))
for e in E:
    print(f"\nAprès [{e['apres'] or 'début'}], joueur {e['joueur']}\n  toute la range : "+', '.join(f'{x} {y:g} %' for x,y in zip(e['actions'],e['range'])))
    if 'main' in e:m=e['main'];print(f"  {a.main} : "+', '.join(f'{x} {y:g} %' for x,y in zip(e['actions'],m['frequences']))+f" | équité {m['equite']:g} % | EV {m['ev']:g}"+(' | ATTENTION : main presque absente de cette ligne, avis peu fiable' if m['poids']<1e-3 else ''))
