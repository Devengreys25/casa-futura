"""Senza rete: un dato strano non deve mai finire nella pagina."""
import copy,json,pathlib,sys,tempfile
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import aggiorna as A
def csvbce(m,v):return lambda u:f'KEY,TIME_PERIOD,OBS_VALUE\nMIR,{m},{v}\n'.encode()
def fallisce(f):
    try:f()
    except ValueError:return True
    return False
with tempfile.TemporaryDirectory() as t:
    f=pathlib.Path(t)/'tassi.json';base='{"mese": "2026-10", "fisso": 3.75, "media": 3.7}\n';f.write_text(base)
    assert 'niente' in A.tassi(lambda u:csvbce('2026-10',3.75 if '.P.' in u else 3.7)(u),f)
    for m,v in(('2026-11',0),('2026-11',37.5),('2026-11','nan'),('2026-09',3.7),('2026-11',5.6)):
        assert fallisce(lambda:A.tassi(csvbce(m,v),f)),(m,v)
        assert f.read_text()==base
    A.tassi(csvbce('2026-11',3.81),f);assert json.loads(f.read_text())=={'mese':'2026-11','fisso':3.81,'media':3.81}
    v=json.loads((A.DOCS/'prezzi.json').read_text('utf-8'));assert A.controlla(v,v)==0
    g=copy.deepcopy(v);g['comuni']=g['comuni'][:7000];assert fallisce(lambda:A.controlla(v,g))
    g=copy.deepcopy(v)
    for c in g['comuni']:
        for z in c[2]:z[3]*=2;z[4]*=2
    assert fallisce(lambda:A.controlla(v,g))
print('prove passate')
