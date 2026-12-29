"""Lit les historiques Betclic et Winamax (.txt ou .zip) et renvoie des mains au même format.
Montants en jetons. Pseudos adverses remplacés par J1, J2... Le joueur s'appelle MOI."""
import re,sys,json,zipfile,collections,datetime,os
RK='23456789TJQKA';MOI='MOI'
def lab(c):
    a,b=sorted(c.split(),key=lambda x:-RK.index(x[0]));return a[0]+b[0]+('' if a[0]==b[0] else 's' if a[1]==b[1] else 'o')
def textes(chemins):
    for c in chemins:
        if os.path.isdir(c):yield from textes([os.path.join(c,x) for x in sorted(os.listdir(c))])
        elif c.lower().endswith('.zip'):
            with zipfile.ZipFile(c) as z:
                for n in z.namelist():
                    if n.lower().endswith('.txt'):yield n,z.read(n).decode('utf8','replace')
        elif c.lower().endswith('.txt'):yield c,open(c,encoding='utf8',errors='replace').read()
def positions(sieges,btn,sb,bb):
    """sieges : noms dans l'ordre des sièges"""
    n=len(sieges)
    if n==2:o=bb and next(x for x in sieges if x!=bb);return {o or sieges[0]:'SB',bb or sieges[1]:'BB'}
    P={}
    if bb:P[bb]='BB'
    if sb:P.setdefault(sb,'SB')
    if btn:P.setdefault(btn,'BTN')
    if bb in sieges:
        i=sieges.index(bb);r=[x for x in sieges[i+1:]+sieges[:i] if x not in P];L=['CO','HJ','LJ','UTG+2','UTG+1']
        for k,x in enumerate(reversed(r)):P[x]=L[k] if k<len(L) else 'UTG'
        if len(r)>=2:P[r[0]]='UTG'
    for x in sieges:P.setdefault(x,'?')
    return P
def finir(h,gagne):
    tri=lambda c:' '.join(sorted(c.split(),key=lambda x:-RK.index(x[0])));h['cartes']=tri(h['cartes']);h['montre']={n:tri(c) for n,c in h['montre'].items()}
    inv=h['inv'];s=sorted(inv.values(),reverse=True)
    if len(s)>1 and s[0]>s[1]:
        t=max(inv,key=inv.get);h['rendu']={t:round(s[0]-s[1],2)};inv[t]=s[1]
    tot=sum(inv.values());g=sum(gagne.values())
    # certains exports comptent la mise non suivie dans le gain
    if g-tot>.011 and h.get('rendu'):
        t,v=next(iter(h['rendu'].items()));gagne[t]-=v;g-=v
    h['ok']=tot+.02>=g>=tot*.9 # rake possible en cash game
    h['net']=round(gagne.get(MOI,0)-inv.get(MOI,0),2);h['gagne']={k:v for k,v in gagne.items() if v}
    return h
def betclic(t):
    for b in t.split('*** HEADER ***')[1:]:
        g=lambda k:(re.search(rf'^{k}: (.*)$',b,re.M) or [0,None])[1]
        pl=re.findall(r'^Seat (\d+): (.+) \((\d+(?:\.\d+)?)(?:, €([\d.]+) bounty)?\)(?: \[(.*)\])?$',b,re.M)
        hero=next((x[1] for x in pl if 'Hero' in x[4]),None)
        if not hero or not g('Blinds'):continue
        bb=float(g('Blinds').split('/')[1]);nm={n:MOI if n==hero else f'J{s}' for s,n,*_ in pl};q=[nm[x[1]] for x in pl]
        f=lambda k:next((nm[x[1]] for x in pl if k in x[4]),None)
        h=dict(site='Betclic',id=g('Hand ID'),partie=g('Game ID'),nom=g('Game Name'),mode={'Spin':'Expresso','Tournament':'Tournoi'}.get(g('Game Mode'),g('Game Mode')),date=g('Date & Time')[:16],bb=bb,ante=0,n=len(pl),tapis={nm[x[1]]:float(x[2]) for x in pl},pos=positions(q,f('BTN'),f('SB'),f('BB')),montre={},posts={},antes={},A=[],buy=float(re.sub(r'[^\d.]','',g('Buy In') or '0') or 0))
        N='|'.join(re.escape(n) for n in sorted(nm,key=len,reverse=True))
        for n,c in re.findall(rf'^({N}): \[(.*?)\]$',b,re.M):h['montre'][nm[n]]=c
        h['cartes']=h['montre'].pop(MOI,None)
        if not h['cartes']:continue
        h['main']=lab(h['cartes']);bd=re.findall(r'^\*\*\* (?:FLOP|TURN|RIVER) \*\*\* \[(.*)\]',b,re.M);h['board']=bd[-1].split() if bd else []
        st='pre';put=collections.Counter();inv=collections.Counter()
        for l in b.split('\n'):
            m=re.match(r'\*\*\* (FLOP|TURN|RIVER|SHOWDOWN|SUMMARY)',l)
            if m:
                if m[1] in('SHOWDOWN','SUMMARY'):break
                st=m[1].lower();put.clear();continue
            m=re.match(rf'^[\d:]+ - ({N}): (Posts (?:SB|BB|Ante)|Raises to|Bets|Calls|Checks|Folds)(?: ([\d.]+))?(.*)$',l)
            if not m:continue
            n,k,v,x=m.groups();n=nm[n];v=float(v or 0);ai='all-in' in x
            if k=='Posts Ante':inv[n]+=v;h['ante']+=v;h['antes'][n]=v
            elif k[:5]=='Posts':put[n]+=v;inv[n]+=v;h['posts'][n]=v
            elif k=='Raises to':h['A'].append([st,n,'R',v,ai]);inv[n]+=v-put[n];put[n]=v
            elif k in('Bets','Calls'):h['A'].append([st,n,k[0],v,ai]);inv[n]+=v;put[n]+=v
            else:h['A'].append([st,n,'X' if k=='Checks' else 'F',0,ai])
        w=collections.Counter()
        for n,v in re.findall(rf'^({N}) wins (?:main pot|\d+\w+ side pot) of ([\d.]+)',b,re.M):w[nm[n]]+=float(v)
        h['inv']=dict(inv)
        z=re.search(rf'^{re.escape(hero)} finished (\d+)\w+(?: and wins ([\d.]+))?',b,re.M)
        if z:h['fin']=[int(z[1]),float(z[2] or 0)]
        yield finir(h,w)
def winamax(t):
    for x in re.split(r'\n\s*\n(?=Winamax Poker)',t):
        if 'HandId' not in x or '*** SUMMARY ***' not in x:continue
        body,summ=x.split('*** SUMMARY ***',1);m=re.search(r'Dealt to (.+?) \[(.*?)\]',body);b=re.search(r'\(([\d.€/]+)\)',x)
        if not m or not b:continue
        hero,cartes=m[1],m[2];bl=[float(z) for z in b[1].replace('€','').split('/')]
        st=[(s,n,float(v)) for s,n,v in re.findall(r'^Seat (\d+): (.+?) \(([\d.]+)€?.*\)\s*$',body,re.M)]
        nm={n:MOI if n==hero else f'J{s}' for s,n,_ in st};tete=x.split('\n')[0]
        tn=re.search(r'Tournament "(.*?)" buyIn: (.*?) level',tete);tb=re.search(r"Table: '(.*?)'",x);btn=re.search(r'Seat #(\d+) is the button',x)
        h=dict(site='Winamax',id=re.search(r'HandId: #(\S+)',x)[1],partie=re.sub(r'#\d+$','',tb[1]) if tb and tn else 'cash '+(tb[1] if tb else ''),nom=tn[1] if tn else 'Cash game',mode='Expresso' if tn and 'xpresso' in tn[1] else 'Tournoi' if tn else 'Cash',date=re.search(r'\d{4}/\d\d/\d\d \d\d:\d\d',x)[0].replace('/','-'),bb=bl[-1],ante=0,n=len(st),tapis={nm[n]:v for _,n,v in st},cartes=cartes,main=lab(cartes),montre={},posts={},antes={},A=[],buy=sum(float(z) for z in re.findall(r'([\d.]+)€',tn[2])) if tn else 0)
        s='pre';put=collections.Counter();inv=collections.Counter();w=collections.Counter();sb=bb=None;noms=sorted(nm,key=len,reverse=True)
        for l in body.split('\n'):
            l=l.strip()
            if l.startswith('*** '):
                k=l.split('***')[1].strip();z={'FLOP':'flop','TURN':'turn','RIVER':'river'}.get(k)
                if z:s=z;put.clear()
                continue
            n=next((n for n in noms if l.startswith(n+' ')),None)
            if not n:continue
            r=l[len(n)+1:].replace('€','');n=nm[n];ai='all-in' in r;v=[float(z) for z in re.findall(r'(?<![\w.])\d+(?:\.\d+)?',r)]
            if r.startswith('posts') and v:
                inv[n]+=v[0]
                if 'ante' in r:h['ante']+=v[0];h['antes'][n]=v[0]
                else:
                    put[n]+=v[0];h['posts'][n]=h['posts'].get(n,0)+v[0]
                    if 'small' in r:sb=sb or n
                    elif 'big' in r and 'out of' not in r:bb=n
            elif r.startswith('folds'):h['A'].append([s,n,'F',0,ai])
            elif r.startswith('checks'):h['A'].append([s,n,'X',0,ai])
            elif r.startswith(('calls','bets')) and v:put[n]+=v[0];inv[n]+=v[0];h['A'].append([s,n,r[0].upper(),v[0],ai])
            elif r.startswith('raises') and len(v)>1:inv[n]+=v[1]-put[n];put[n]=v[1];h['A'].append([s,n,'R',v[1],ai])
            elif r.startswith('collected') and v:w[n]+=v[0]
            elif r.startswith('shows') and n!=MOI:h['montre'][n]=re.search(r'\[(.*?)\]',r)[1]
        z=re.search(r'Board: \[(.*?)\]',summ);h['board']=z[1].split() if z else []
        h['pos']=positions([nm[n] for _,n,_ in st],next((nm[n] for k,n,_ in st if btn and k==btn[1]),None),sb,bb);h['inv']=dict(inv)
        yield finir(h,w)
def bilan_winamax(t):
    """fichiers _summary : (nom de partie, buy-in, place, gain)"""
    m=re.search(r'Tournament summary : (.*)',t)
    if not m:return
    f=lambda p:(re.search(p,t) or [0,None])[1]
    b=f(r'Buy-In : (.*)');p=f(r'You finished in (\d+)');g=f(r'You won ([\d.]+)€')
    if p:return m[1].strip(),sum(float(z) for z in re.findall(r'([\d.]+)€',b or '')),int(p),float(g or 0)
def base_pst(chemin):
    """base .duckdb de Poker Spin Tracker 2 : seulement les tables des mains, en lecture seule"""
    try:import duckdb
    except ImportError:sys.exit('Installer : pip install duckdb --break-system-packages')
    c=duckdb.connect(chemin,read_only=True);pl=collections.defaultdict(list);ac=collections.defaultdict(list)
    for r in c.execute('select hand_id,seat,is_hero,position,starting_stack_bb,hole_cards from hand_players order by hand_id,seat').fetchall():pl[r[0]].append(r[1:])
    for r in c.execute('select hand_id,street,seat,action_type,amount_bb,is_all_in from hand_actions order by hand_id,order_no').fetchall():ac[r[0]].append(r[1:])
    for i,src,bd,t,tid,room,buy,cev in c.execute('select h.hand_id,h.source_hand_id,h.board,h.played_at_utc,h.tournament_id,t.room,t.total_buy_in_cents,t.cev_chips from hands h join tournaments t on t.id=h.tournament_id').fetchall():
        nm={s:MOI if m else f'J{s}' for s,m,*_ in pl[i]};h=dict(site=room,id=str(src).lstrip('#'),partie=f'pst {tid}',nom='Expresso',mode='Expresso',date=t.strftime('%Y-%m-%d %H:%M'),bb=1.,ante=0,n=len(nm),tapis={},pos={},montre={},posts={},antes={},A=[],buy=(buy or 0)/100,board=list(bd or []),cev=cev)
        for s,m,p,st,hc in pl[i]:
            n=nm[s];h['tapis'][n]=st;h['pos'][n]='BTN' if p=='BTN' else 'SB' if p.startswith(('SB','HU_SB')) else 'BB'
            if hc and hc[0]:h['montre'][n]=' '.join(hc)
        h['cartes']=h['montre'].pop(MOI,None)
        if not h['cartes']:continue
        h['main']=lab(h['cartes']);r0='pre';put=collections.Counter();inv=collections.Counter()
        for r,s,a,v,ai in ac[i]:
            if r!=r0:put.clear();r0=r
            n=nm[s];put[n]+=v;inv[n]+=v
            if a=='post_ante':h['ante']+=v;h['antes'][n]=v;put[n]-=v
            elif a[:4]=='post':h['posts'][n]=v
            else:h['A'].append([{'preflop':'pre'}.get(r,r),n,dict(fold='F',check='X',call='C',bet='B',**{'raise':'R'})[a],v if a in('call','bet') else put[n] if a=='raise' else 0,bool(ai)])
        h['inv']=dict(inv);h['net']=0;h['ok']=True;yield h
def lire(chemins):
    M={};R={};B=[c for c in chemins if c.endswith('.duckdb')];chemins=[c for c in chemins if c not in B]
    for c in B:
        for h in base_pst(c):M[h['site'],h['id']]=h
    for n,t in textes(chemins):
        if '*** HEADER ***' in t:L=betclic(t)
        elif 'HandId' in t:L=winamax(t)
        else:
            z=bilan_winamax(t)
            if z:R[z[0]]=z[1:]
            continue
        for h in L:M.setdefault((h['site'],h['id']),h)
    L=sorted(M.values(),key=lambda h:(h['date'],h['id']))
    for i,h in enumerate(L):
        h['no']=i+1
        if h['site']=='Winamax' and h['partie'] in R:h['resultat']=R[h['partie']]
    return L
