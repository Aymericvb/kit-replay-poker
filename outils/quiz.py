"""Prépare le quiz de mises en situation : donnees/quiz.json -> données de interfaces/quiz.html.
Les textes sont écrits à la main ; ranges, folds et gains viennent de lecture.py (estimations)."""
import json,os,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from lecture import filtre,lire,tailles
NOM=dict(fort='Deux paires ou mieux',top='Top paire',moyen='Paire plus petite',tirage='Tirage',**{'as':'Hauteur as'},rien='Rien')
COMP=('lire','agir','taille')
def visuel(v,s):
    moi=s['moi'].split()
    if v['t']=='lecture':
        _,E=filtre(moi,s['rg'],s['board'].split()[:v['b']],lire(v['ligne']));e=E[-1]
        return dict(t='lecture',titre=v['titre'],rows=[[NOM[k],e['avant'].get(k,0),e['r'].get(k,0)] for k in NOM if e['avant'].get(k,0) or e['r'].get(k,0)])
    if v['t']=='tailles':
        b=s['board'].split()[:v['b']];V,_=filtre(moi,s['rg'],b,lire(v['ligne']));p,t=v['pot'],v['tapis'];R=[]
        for x in v['s']:
            r=tailles(moi,b,V,p,t,F=() if not x or x>=t*.95 else (x/p,))[0 if not x else -1 if x>=t*.95 else 1]
            R.append(dict(s=x,tapis=bool(x and x>=t*.95),paie=r['paie'],e=r['e'],ev=r['ev']))
        z=R[0]['ev'];return dict(t='tailles',rows=[dict(r,d=round(r['ev']-z,2)) for r in R],note=v.get('note',''))
    return v
def preparer():
    S=json.load(open(os.path.join(ICI,'..','donnees','quiz.json'),encoding='utf8'));P=[]
    for s in S:
        for i,q in enumerate(s['q'],1):
            w=f"{s['id']} {i}"
            if q['comp'] not in COMP:P.append(w+' : compétence inconnue')
            if sum(c[1]==2 for c in q['ch'])!=1 or any(c[1] not in(0,1,2) or not c[2] for c in q['ch']):P.append(w+' : une seule meilleure réponse, et une explication par choix')
            q['vis']=[visuel(v,s) for v in q['vis']]
        s['moi']=s['moi'].split();s['board']=s['board'].split();s.pop('rg')
    if P:sys.exit('À CORRIGER\n - '+'\n - '.join(P))
    return S
if __name__=='__main__':
    for s in preparer():
        print('##',s['titre'])
        for q in s['q']:
            print('  ',q['d'],'->',[c[0] for c in q['ch'] if c[1]==2][0])
            for v in q['vis']:print('     ',v.get('rows') or v)
