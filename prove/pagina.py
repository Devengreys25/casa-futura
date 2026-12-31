"""Apre la pagina in un browser vero e confronta i prezzi con un calcolo scritto a parte.
Serve: pip install playwright && playwright install chromium"""
import functools,http.server,json,pathlib,re,threading
from playwright.sync_api import sync_playwright
DOCS=pathlib.Path(__file__).resolve().parent.parent/'docs'
class Muto(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Muto,directory=DOCS));threading.Thread(target=srv.serve_forever,daemon=True).start()
TASSO=json.loads((DOCS/'tassi.json').read_text())['fisso']

def atteso(v,risparmi,rata_max,totale,spese=None):
    """Prezzo più alto con 80% di mutuo a 30 anni. rata_max: limite della rata. totale: limite di rata e spese insieme."""
    i=TASSO/1200;quanto=(1-(1+i)**-360)/i
    def costi(P):return spese if spese is not None else 1402*.52/12+P/v['metro']*10.5*1.21/12+v['condo']+v['tari']/12+v['acqua']+P*v['manu']/1200
    a,b=0,5e6
    for _ in range(80):
        P=(a+b)/2;resta=totale-costi(P);m=min(.8*P,max(0,min(rata_max,resta))*quanto)
        a,b=(P,b) if resta>=0 and P-m+P*.0366+6000+m*.0025<=risparmi-3000 else (a,P)
    return int(a//1000*1000)

with sync_playwright() as p:
    b=p.chromium.launch();errori=[];g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda e:errori.append(str(e)))
    g.goto(f'http://127.0.0.1:{srv.server_address[1]}/');g.wait_for_selector('#dove:not([hidden])',state='attached')
    prezzo=lambda:int(re.sub(r'\D','',g.inner_text('#prezzo')))
    v={k:float(g.input_value('#'+k)) for k in('metro','condo','tari','acqua','manu')};INF=float('inf')
    for netto,risparmi in((1500,30000),(1500,45000),(2300,90000),(1200,5000)):  # stipendio con tredicesima, 600 euro per vivere
        g.fill('#netto',str(netto));g.fill('#risparmi',str(risparmi))
        assert prezzo()==atteso(v,risparmi,netto*12.9/12/3,netto-600),(netto,risparmi,prezzo())
    # dalla RAL: 28.000 euro sono circa 1.727 netti per 13 mensilità
    g.select_option('#modo','ral');g.fill('#ral','28000');assert '1.727' in g.inner_text('#da-ral'),g.inner_text('#da-ral')
    # le proposte stanno nel budget e hanno i metri chiesti
    g.fill('#risparmi','40000');carte=g.locator('#tris button').all_inner_texts();assert len(carte)==3 and all('80 m' in c for c in carte[1:]),carte
    for c in carte:assert int(re.sub(r'\D','',c.split('Servono subito')[1]))<=37000,c
    g.select_option('#modo','spesa')
    for risparmi,spesa,dentro,spese in((30000,700,0,None),(80000,700,0,None),(80000,700,1,None),(80000,900,1,150),(80000,150,1,None)):
        g.fill('#risparmi',str(risparmi));g.fill('#spesa',str(spesa));g.set_checked('#incluse',bool(dentro))
        if dentro:g.fill('#spese','' if spese is None else str(spese))
        assert prezzo()==(atteso(v,risparmi,INF,spesa,spese) if dentro else atteso(v,risparmi,spesa,INF)),(risparmi,spesa,dentro,prezzo())
    for w in(360,1280):
        g.set_viewport_size({'width':w,'height':800});assert g.evaluate('document.documentElement.scrollWidth')<=w
    TOSCANA='AR FI GR LI LU MS PI PO PT SI'.split();D=json.loads((DOCS/'prezzi.json').read_text('utf-8'))
    g.reload();g.wait_for_selector('#terra:not([hidden])');assert g.input_value('#comune')=='Calenzano' and 'a Calenzano' in g.inner_text('#sotto'),g.inner_text('#sotto')
    assert g.locator('#province button').count()==10 and f"su {sum(c[1] in TOSCANA for c in D['comuni'])}" in g.inner_text('#t-terra')
    assert g.get_attribute('.ann','href').startswith('https://www.idealista.it/vendita-case/calenzano-firenze/con-prezzo_'),g.get_attribute('.ann','href')
    assert g.locator('#giro button').count()==12 and 'Campi Bisenzio' in g.inner_text('#giro')
    g.click('#misure [data-q="60"]');assert g.input_value('#mq')=='60' and '60 m' in g.locator('#tris button').nth(1).inner_text()
    g.locator('#tris button').nth(1).click();g.click('#vai');assert g.locator('#tris button').first.get_attribute('aria-pressed')=='true' and g.inner_text('#titolo').endswith('Toscana?')
    g.click('#terra>summary')
    for r in g.locator('#regione option').all_inner_texts():
        g.select_option('#regione',r);assert r in g.inner_text('#titolo'),r
    assert not errori,errori
print('pagina a posto')
