"""Dai file OMI (Agenzia delle Entrate) a prezzi.json: periodo, nomi delle province e un Comune per riga.
Uso: python3 prezzi.py OMI_20261.csv.gz nomi.csv comuni.json prezzi.json
Riga: [nome, sigla, [[zona, fascia, descrizione, min, max, affittoMin, affittoMax, tipo], ...]]
tipo: 0 abitazioni civili, 1 economiche, 2 altro stato di conservazione, 3 ville"""
import csv,gzip,json,re,sys
from collections import Counter,defaultdict
src,nomi,elenco,out=sys.argv[1:5];sem=re.search(r'OMI_(\d{5})',src)[1]
E={c['codiceCatastale']:(c['nome'],c['sigla']) for c in json.load(open(elenco,encoding='utf-8'))}  # il codice catastale è quello dell'Agenzia: comanda lui
R=list(csv.DictReader(open(nomi,encoding='utf-8-sig')))
N={r['istat']:(r['comune'],r['sigla']) for r in R}  # l'OMI usa ancora le vecchie sigle
prov={r['sigla']:r['provincia'].split('/')[0] for r in R}
for c in json.load(open(elenco,encoding='utf-8')):prov.setdefault(c['sigla'],c['provincia']['nome'].split('/')[0])
nuova={'PS':'PU','FO':'FC'}
pic={'di','del','della','dei','delle','dello','degli','da','dal','e','ed','a','al','alla','ai','in','la','le','il','lo','i','con','per','su','sul','tra','fino','o','d','l'}
def bello(t):
    t=re.sub(r'\s+',' ',t).strip(" '-.")
    for a,b in(('A`','À'),('E`','È'),('I`','Ì'),('O`','Ò'),('U`','Ù')):t=t.replace(a,b)
    t=t.replace('`',"'")
    t=re.sub(r"[^\W\d_]+",lambda m:m[0] if re.fullmatch('[IVX]{2,}',m[0]) else m[0].lower() if m[0].lower() in pic else m[0].capitalize(),t)
    return t[:1].upper()+t[1:]
z=defaultdict(dict);com={}
def f(x):
    try:return float(x.replace(',','.'))
    except ValueError:return 0
for r in csv.DictReader(gzip.open(src,'rt',encoding='utf-8')):
    if r['destinazione']!='Residenziale':continue
    t=r['tipologia'].lower();n=r['stato_conservativo']=='NORMALE'
    ab='civili' in t or 'economico' in t
    if not(ab or 'ville' in t):continue
    p=(0 if 'civili' in t else 1) if ab and n else 2 if ab else 3
    a,b=f(r['compravendita_min']),f(r['compravendita_max'])
    if not(0<a<=b):continue
    c=r['codice_catastale'];com[c]=E.get(c) or N.get(r['codice_istat']) or (bello(r['comune']),nuova.get(r['sigla_provincia'],r['sigla_provincia']))
    k=r['zona'];v=[k,r['fascia'],bello(r['descrizione_zona'])[:90],round(a),round(b),f(r['locazione_min']),f(r['locazione_max']),p]
    if k not in z[c] or p<z[c][k][7]:z[c][k]=v
q=Counter(com.values());grezzo={}
for r in csv.DictReader(gzip.open(src,'rt',encoding='utf-8')):grezzo[r['codice_catastale']]=bello(r['comune'])
doppi={c for c in com if q[com[c]]>1}
for c in doppi:com[c]=(com[c][0]+' - '+grezzo[c],com[c][1]) if grezzo[c].lower()!=com[c][0].lower() else com[c]
righe=[[*com[c],sorted(z[c].values(),key=lambda v:('BCDER'.find(v[1]),v[0]))] for c in com]
righe.sort(key=lambda r:(r[0].lower(),r[1]))
open(out,'w',encoding='utf-8').write('{"semestre":"'+sem+'","periodo":"'+('primo' if sem[4]=='1' else 'secondo')+' semestre '+sem[:4]+'","province":'+json.dumps(prov,ensure_ascii=False)+',\n"comuni":[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in righe)+'\n]}\n')
print(len(righe),'comuni',sum(len(r[2]) for r in righe),'zone')
