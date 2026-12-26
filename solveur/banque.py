"""Construit donnees/lecons_cote.json à partir des flops résolus par banque.rs. Voir lancer().
python3 solveur/banque.py DOSSIER_DES_SOLUTIONS"""
import sys,os,json,glob,random,collections,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,os.path.join(R,'outils'))
from situations import detail,classe,vs
from equite import famille,RK
BB=40
# joueurs : hors de position (BB) et en position ; la SB est au bouton en tête-à-tête
SC={'btn':dict(ip='BTN',gr='3 joueurs',eff=25,mise=2,pre=lambda m:['Le bouton relance à 2 BB : il prend le lead.','La SB se couche, tu paies en BB.'] if m=='BB' else ['Tu relances à 2 BB au bouton : tu prends le lead.','La SB se couche, la BB paie.']),
'limp':dict(ip='SB',gr='Tête-à-tête',eff=17,mise=1,pre=lambda m:['La SB limpe, tu checkes en BB.','Personne n\'a relancé : personne n\'a le lead.'] if m=='BB' else ['Tu limpes en SB, la BB checke.','Personne n\'a relancé : personne n\'a le lead.']),
'hu2':dict(ip='SB',gr='Tête-à-tête',eff=17,mise=2,pre=lambda m:['La SB relance à 2 BB : elle prend le lead.','Tu paies en BB.'] if m=='BB' else ['Tu relances à 2 BB en SB : tu prends le lead.','La BB paie.'])}
def f(x):return f'{x/BB:.1f}'.replace('.0','').replace('.',',')
def val(a):m=re.search(r'\((\d+)\)',a);return int(m[1]) if m else 0
def histoire(k,ligne,fr,moi,fl):
    """raconte la main et suit le pot"""
    s=SC[k];pot={'btn':180,'limp':80,'hu2':160}[k];lui=s['ip'] if moi=='BB' else 'BB';E=[dict(r='Préflop',l=s['pre'](moi))];b=list(fl);cur=[];mise={'oop':0,'ip':0};qui='oop';bet=0
    deb=lambda:E.append(dict(r={3:'Flop',4:'Turn',5:'River'}[len(b)],l=[],c=[b[-1]] if len(b)>3 else list(b)));deb();j=0
    lead={'btn':'ip','hu2':'ip','limp':None}[k];der=None
    for t in ligne.split(','):
        if re.fullmatch('[2-9TJQKA][shdc]',t):
            pot+=sum(mise.values());mise=dict(oop=0,ip=0);b.append(t);deb();qui='oop';der=None;continue
        a,p=fr[j];j+=1;je=(qui=='oop')==(moi=='BB');S='Tu' if je else ('La ' if lui in('BB','SB') else 'Le ')+{'BTN':'bouton'}.get(lui,lui);v=val(a);au='ip' if qui=='oop' else 'oop'
        if a=='Check':x=('checkes' if je else 'checke')
        elif a=='Call':x=('paies ' if je else 'paie ')+f(mise[au]-mise[qui])+' BB';mise[qui]=mise[au]
        elif a.startswith('Bet'):
            q=100*v/pot;x=('mises ' if je else 'mise ')+f(v)+f' BB, {q:.0f} % du pot';mise[qui]=v
            x+=' : '+('c\'est un c-bet, '+('tu continues' if je else 'il continue')+' après sa relance' if len(b)==3 and lead==qui else ('tu prends' if je else 'il prend')+' le lead' if lead is None and len(b)==3 else 'une mise sans avoir le lead' if lead!=qui and len(b)==3 else ('tu prends' if je else 'il prend')+' le lead, le flop a été checké' if len(b)==4 and not any('mise' in z for e in E[1:2] for z in e['l']) else 'deuxième mise de suite')
            x=x.replace('après sa relance','après ta relance' if je else 'après sa relance')
        else:x=('relances' if je else 'relance')+' à '+f(v)+' BB'+(' : c\'est un check-raise' if der=='x'+qui or any(z.startswith(S+' check') for z in E[-1]['l']) else '');mise[qui]=v
        E[-1]['l'].append(S+' '+(x if je or lui not in('BB','SB') else x.replace(' il ',' elle '))+'.');qui=au
    payer=abs(mise['ip']-mise['oop']);return E,b,pot+sum(mise.values()),payer,lui
def enjeu(k,ligne,moi,p):
    # « il » désigne l'adversaire
    t=ligne.split(',');r=any(re.fullmatch('[2-9TJQKA][shdc]',x) for x in t);o=[]
    o.append('Tu es hors de position : tu parleras encore avant lui sur la suite. Tes tirages rapportent un peu moins, car il choisit la taille du pot.' if moi=='BB' else 'Tu as la position : tu verras son action avant de décider sur la suite. Tes tirages et tes paires moyennes valent un peu plus.')
    if t[-2:]==['b0','b0'] or t[-2:]==['b1','b0']:o.append(f'Il a check-raisé. Le solveur ne le fait qu\'avec {p:.0f} % de ses mains ici : des mains fortes et quelques tirages.')
    elif len(t)==2:o.append((f'Il a le lead et continue de miser, comme avec {p:.0f} % de ses mains.' if k!='limp' else f'Personne n\'a relancé avant le flop, donc sa range est très large. Il mise avec {p:.0f} % de ses mains.')+(' Une petite mise se fait avec beaucoup de mains moyennes.' if t[1]=='b0' else ' Une grosse mise est plus tranchée : mains fortes ou tirages.'))
    elif 'c' in t:o.append(f'C\'est sa deuxième mise. Il a arrêté avec une partie de ses mains faibles et continue avec {p:.0f} % de celles qui restent : sa range est plus forte qu\'au flop.')
    else:o.append(f'Le flop a été checké : tu as montré de la faiblesse, il en profite. Il prend le lead avec {p:.0f} % de ses mains.')
    return o
def question(k,fl,ligne,N,h):
    n=N[ligne];moi='BB' if n['p']==0 else SC[k]['ip'];E,b,pot,payer,lui=histoire(k,ligne,n['fr'],moi,fl);m=n['m'][h];c=sorted([h[:2],h[2:]],key=lambda x:-RK.index(x[0]));A=n['a'];need=100*payer/(pot+payer)
    A3={'fold':[0,-1e9],'call':[0,-1e9],'raise':[0,-1e9]};rl='Relancer'
    for i,a in enumerate(A):
        z='fold' if a=='Fold' else 'call' if a=='Call' else 'raise';q=A3[z];q[0]+=100*m[2+2*i]
        if m[3+2*i]>q[1]:q[1]=m[3+2*i];rl=('Tapis' if a.startswith('AllIn') else f'Relancer à {f(val(a))} BB') if z=='raise' else rl
    V={(x[:2],x[2:]):w for x,w in n['v'].items()};mx=max(z[1] for z in A3.values());bon=lambda z:int(z[0]>=25 or z[1]>=mx-.12*BB)
    ch=[['Me coucher',bon(A3['fold'])],[f'Payer {f(payer)} BB',bon(A3['call'])]]+([[rl,bon(A3['raise'])]] if A3['raise'][1]>-1e8 else [])
    d=detail(c,b,V,need);p=100*n['fr'][-1][1]
    # variantes : même main, autre action adverse ou autre turn
    va=[]
    for l2,n2 in N.items():
        if l2==ligne or n2['p']!=n['p'] or h not in n2['m']:continue
        t1,t2=ligne.split(','),l2.split(',')
        if len(t1)!=len(t2):continue
        df=[i for i in range(len(t1)) if t1[i]!=t2[i]]
        if len(df)!=1:continue
        _,b2,pot2,pay2,_=histoire(k,l2,n2['fr'],moi,fl);m2=n2['m'][h];e2=[(m2[3+2*i],a) for i,a in enumerate(n2['a'])];be=max(e2)[1]
        va.append(dict(t=(f'S\'il mise {f(pay2)} BB au lieu de {f(payer)}' if df[0]==len(t1)-1 else f'Si ta mise avait été {"plus grosse" if t2[df[0]]=="b1" else "plus petite"}') if t1[df[0]][0]=='b' else 'Si la turn était',c=[t2[df[0]]] if t1[df[0]][0]!='b' else None,need=round(100*pay2/(pot2+pay2)),e=round(100*vs(c,b2,{(x[:2],x[2:]):w for x,w in n2['v'].items()})),a='Se coucher' if be=='Fold' else 'Payer' if be=='Call' else 'Relancer'))
    return dict(t='sit',gr=SC[k]['gr'],eff=SC[k]['eff'],moi=moi,lui=lui,c=c,b=b,hist=E,pot=round(pot/BB,1),payer=round(payer/BB,1),need=round(need,1),ch=ch,
      sol=dict(fr=[round(A3[z][0]) for z in('fold','call','raise')],ev=[round(A3[z][1]/BB,1) if A3[z][1]>-1e8 else None for z in('fold','call','raise')],rl=rl),enj=enjeu(k,ligne,moi,p),va=va[:3],**d)
def construire(dossier,graine=4):
    rd=random.Random(graine);O=[];T=collections.Counter();AC=collections.Counter()
    for p in sorted(glob.glob(os.path.join(dossier,'*_*.json'))):
        k,fl=os.path.basename(p)[:-5].split('_');fl=re.findall('..',fl);N=json.load(open(p))
        for l,n in N.items():
            if n['fr'][-1][1]<.04:continue
            b=fl+[t for t in l.split(',') if re.fullmatch('[2-9TJQKA][shdc]',t)];mw=max(x[0] for x in n['m'].values());C=[]
            for h,m in n['m'].items():
                if m[0]<.12*mw:continue
                fa=famille([h[:2],h[2:]],b)[0];e=[m[3+2*i]/BB for i in range(len(n['a']))];fr=[m[2+2*i] for i in range(len(n['a']))];be=max(range(len(e)),key=lambda i:e[i]);ty='F' if n['a'][be]=='Fold' else 'C' if n['a'][be]=='Call' else 'R'
                s=sorted(e,reverse=True);ma=s[0]-s[1]
                if fa in'12' or fa=='8' and m[1]<.2 or ty=='F' and ma>1.2 or ma<.12 or ty!='F' and ma>4:continue
                C.append((h,fa,ty))
            if not C:continue
            # varier les types de main et les réponses
            rd.shuffle(C);C.sort(key=lambda z:(T[z[1]]+1.6*AC[z[2]]));h,fa,ty=C[0];T[fa]+=1;AC[ty]+=1;O.append(question(k,fl,l,N,h))
    print(len(O),'situations',dict(T),dict(AC));return O
if __name__=='__main__':
    O=construire(sys.argv[1]);json.dump(O,open(os.path.join(R,'donnees','lecons_cote.json'),'w'),ensure_ascii=False,separators=(',',':'))
