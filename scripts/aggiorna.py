"""Aggiorna docs/tassi.json (BCE, ogni mese) e docs/prezzi.json (OMI, due volte l'anno).
Se un dato manca o sembra sbagliato resta quello vecchio, e il programma finisce con errore: GitHub avvisa il proprietario."""
import csv,io,json,pathlib,statistics,subprocess,sys,tempfile,urllib.request
RADICE=pathlib.Path(__file__).resolve().parent.parent;DOCS=RADICE/'docs'
BCE='https://data-api.ecb.europa.eu/service/data/MIR/M.IT.B.A2C.{}.R.A.2250.EUR.N?lastNObservations=1&format=csvdata'
OMI='https://raw.githubusercontent.com/freidrichs-web/omi-portale/HEAD/dati/'
NOMI='https://raw.githubusercontent.com/xbeat/dati-secondlife/HEAD/prezzi_case_comuni.csv'
COMUNI='https://raw.githubusercontent.com/matteocontrini/comuni-json/HEAD/comuni.json'

def scarica(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'casa-futura'}),timeout=90) as r:return r.read()

def tassi(scarica=scarica,file=DOCS/'tassi.json'):
    vecchio=json.loads(file.read_text('utf-8'));letti={}
    for nome,serie in(('fisso','P'),('media','A')):  # P: tasso fermo per oltre 10 anni. A: tutti i nuovi mutui casa
        r=list(csv.DictReader(io.StringIO(scarica(BCE.format(serie)).decode('utf-8-sig'))))[-1]
        letti[nome]=(r['TIME_PERIOD'],round(float(r['OBS_VALUE']),2))
    mese,fisso=letti['fisso']
    if mese<vecchio['mese']:raise ValueError(f'mese più vecchio del nostro: {mese}')
    for n,(_,v) in letti.items():
        if not .3<v<12 or abs(v-vecchio[n])>1.5:raise ValueError(f'tasso {n} poco credibile: {v}')
    nuovo={'mese':mese,'fisso':fisso,'media':letti['media'][1]}
    if nuovo==vecchio:return 'tassi: niente di nuovo'
    file.write_text(json.dumps(nuovo)+'\n','utf-8');return f'tassi: {fisso}% ({mese})'

def controlla(vecchi,nuovi):
    """Differenza mediana tra i Comuni presenti in tutti e due i semestri."""
    m=lambda d:{(c[0],c[1]):statistics.mean(z[3]+z[4] for z in c[2]) for c in d['comuni']}
    a,b=m(vecchi),m(nuovi);com=a.keys()&b.keys()
    if len(b)<7500 or len(com)<.95*len(a):raise ValueError(f'mancano dei Comuni: {len(b)}')
    d=statistics.median(b[k]/a[k]-1 for k in com)
    if abs(d)>.15:raise ValueError(f'prezzi cambiati troppo: {d:+.0%}')
    return d

def prezzi(scarica=scarica,file=DOCS/'prezzi.json'):
    vecchi=json.loads(file.read_text('utf-8'));s=max(json.loads(scarica(OMI+'stato.json'))['semestri_completi'])
    if s<=vecchi['semestre']:return 'prezzi: niente di nuovo'
    with tempfile.TemporaryDirectory() as t:
        t=pathlib.Path(t);omi=t/f'OMI_{s}.csv.gz'
        omi.write_bytes(scarica(f'{OMI}quotazioni/OMI_{s}.csv.gz'));(t/'nomi.csv').write_bytes(scarica(NOMI));(t/'comuni.json').write_bytes(scarica(COMUNI))
        subprocess.run([sys.executable,RADICE/'scripts/prezzi.py',omi,t/'nomi.csv',t/'comuni.json',t/'prezzi.json'],check=True)
        testo=(t/'prezzi.json').read_text('utf-8');d=controlla(vecchi,json.loads(testo));file.write_text(testo,'utf-8')
    return f'prezzi: semestre {s}, differenza mediana {d:+.1%}'

if __name__=='__main__':
    errori=0
    for f in(tassi,prezzi):
        try:print(f())
        except Exception as e:errori+=1;print(f'::error::{f.__name__}: {e}. Restano i dati di prima.')
    sys.exit(bool(errori))
