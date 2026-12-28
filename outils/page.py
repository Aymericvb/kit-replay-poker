"""python page.py mains.json -o replay.html
Contrôle le contenu, puis fabrique la page à partir de modele.html."""
import sys,json,argparse,os,re
ICI=os.path.dirname(os.path.abspath(__file__))
def verifier(J):
    P=[]
    def montants(o,w):
        """un montant s'écrit entre accolades, en jetons : {199}. La page le convertit en BB."""
        if isinstance(o,str):
            n=re.findall(r'(?<![\d,.{])\d[\d\u202f\u00a0 ]*\d\d(?![\d}]|[,.]\d| ?%)',re.sub(r'\{[\d.]+\}','',o))
            if n:P.append(f"{w} : montant à écrire entre accolades, par exemple {{{re.sub(chr(92)+'D','',n[0])}}} (« {o[:50]} »)")
        elif isinstance(o,dict):
            for k,v in o.items():
                if k in('dire','texte','reponse','note','formule','choix','question','avis','explications','visuel'):montants(v,w)
        elif isinstance(o,list):
            for v in o:montants(v,w)
    for h in J['mains']:
        t=f"main {h.get('no','?')} ({h['onglet']})"
        if not h.get('a_retenir'):P.append(t+' : a_retenir manquant')
        if not any(e['type']=='decision' and e.get('question') for e in h['etapes']):P.append(t+' : aucune question posée au joueur')
        for k,e in enumerate(h['etapes']):
            w=f'{t}, étape {k}';montants(e,w)
            if e['type']=='recit':
                if not e.get('dire'):P.append(w+' : dire manquant')
                continue
            a=e.get('avis') or {}
            if a.get('note') not in('B','O','K'):P.append(w+f" : avis à remplir pour {e['rue']}, {e['action']} (note B, O ou K)")
            if not a.get('dire') or not a.get('texte'):P.append(w+' : avis.dire et avis.texte obligatoires')
            q=e.get('question')
            if q and (sum(bool(c[1]) for c in q['choix'])!=1 or not e.get('reponse')):P.append(w+' : une seule bonne réponse, et « reponse » remplie')
            for x in e.get('explications',[]):
                v=x.get('visuel')
                if not x.get('dire'):P.append(w+' : explication sans dire')
                if v and v.get('type') not in('calcul','cartes','barres','lecture'):P.append(w+' : visuel inconnu')
    return P
def aplatir(J):
    """transforme le contenu en étapes simples pour la page"""
    O=[]
    for h in J['mains']:
        S=[]
        for e in h['etapes']:
            if e['type']=='recit':S.append(dict(s=e['etat'],d=e['dire']));continue
            q=e.get('question');rep=e.get('reponse') if q else None;X=e.get('explications') or []
            if q:S.append(dict(s=e['avant'],d=q['dire'],q=[[c[0],1 if c[1] else 0] for c in q['choix']]))
            for x in X:
                S.append(dict(s=e['avant'],d=x['dire'],v=x.get('visuel'),**({'rep':rep} if rep else {})));rep=None
            S.append(dict(s=e['apres'],d=e['avis']['dire'],a=[e['avis']['note'],e['rue'],e['action'],e['avis']['texte']],**({'rep':rep} if rep else {})))
        S.append(dict(s=S[-1]['s'],d='À retenir : '+h['a_retenir'],fin=1,**({'g':h['gagnants']} if h.get('gagnants') else {})))
        O.append(dict(o=h['onglet'],i=h['info'],m=h['moi'],adv=h['adv'],b=h['board'],bb=h.get('bb'),n=h.get('net_bb'),e=S))
    return dict(t=J['titre'],bilan=J.get('bilan'),c=J.get('consignes') or [],h=O)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('mains');p.add_argument('-o',default='replay.html');a=p.parse_args()
    J=json.load(open(a.mains));P=verifier(J)
    if P:print('À CORRIGER\n - '+'\n - '.join(P));sys.exit(1)
    t=open(os.path.join(ICI,'modele.html'),encoding='utf8').read();assert t.count('/*DONNEES*/null')==1
    open(a.o,'w',encoding='utf8').write(t.replace('/*DONNEES*/null',json.dumps(aplatir(J),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')));print('Écrit :',a.o,len(J['mains']),'main(s)')
