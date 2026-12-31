# Casa Futura

**Che casa puoi permetterti in Toscana, e quanto costa tenerla.**

Apri il sito: **[devengreys25.github.io/casa-futura](https://devengreys25.github.io/casa-futura/)**

Scrivi quanto guadagni (netto al mese oppure RAL), il budget iniziale, i metri che vorresti e dove cerchi casa. Se preferisci, invece dello stipendio scrivi quanto vuoi spendere al mese, con o senza manutenzione.

La pagina ti propone **tre case**: dove cerchi tu, la più vicina in cui ci stanno i tuoi metri e la più economica entro 40 km. Per ognuna vedi il prezzo, i soldi che servono subito, la spesa di ogni mese e quanto ti resta. Non sono annunci: sono metri per prezzo medio ufficiale del Comune. Un pulsante apre su idealista gli annunci veri di quel Comune, già filtrati per prezzo e metri.

Si apre sulla **Toscana**: 10 province e 273 Comuni, con quanti sono alla tua portata in ogni provincia. Dal menu si può passare a un'altra regione.

Più sotto, se vuoi, ci sono le zone, i lavori, cosa aiuta di più e cosa chiedere in banca.

> **Stato: prototipo.** È una stima per orientarsi, non una consulenza e non una promessa della banca.

## I tuoi numeri

Restano nella pagina: non vengono inviati né salvati da nessuna parte. La pagina scarica solo i prezzi e i tassi, che sono file di questo sito.

## Da dove vengono i dati

| Cosa | Fonte | Quando cambia |
|---|---|---|
| Prezzi delle case, 7.869 Comuni divisi in zone | Agenzia delle Entrate - OMI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.it), dalla raccolta [omi-portale](https://github.com/freidrichs-web/omi-portale), rielaborati | due volte l'anno |
| Tasso dei mutui | [Banca centrale europea](https://data.ecb.europa.eu/data/datasets/MIR/MIR.M.IT.B.A2C.P.R.A.2250.EUR.N) | ogni mese |

Ogni lunedì GitHub controlla se c'è qualcosa di nuovo e aggiorna i file da solo. Se un dato manca o sembra sbagliato, resta quello di prima e arriva un avviso.

La posizione dei Comuni viene da [GeoNames](https://www.geonames.org/), CC BY 4.0. I nomi dei Comuni vengono anche da [dati-secondlife](https://github.com/xbeat/dati-secondlife) e [comuni-json](https://github.com/matteocontrini/comuni-json). Le altre fonti, con le ipotesi del conto, sono in fondo alla pagina, sotto «Come faccio i conti».

## Per chi ci lavora

```
python3 -m http.server -d docs      # la pagina, su http://localhost:8000
python3 prove/prova_aggiorna.py     # un dato strano non deve entrare
python3 prove/pagina.py             # i conti, in un browser vero
python3 scripts/aggiorna.py         # aggiorna tassi e prezzi adesso
```

`docs/index.html` è tutta la pagina, in un solo file. Aperta con un doppio clic non trova i prezzi dei Comuni: serve il sito o il comando qui sopra.

## Limiti

- Prima casa, comprata da un privato, con mutuo a tasso fisso.
- I prezzi sono valori di massima per zona, non la stima di una casa precisa.
- Bollette, notaio e lavori sono medie: ogni voce si può correggere.
- Dalla RAL al netto è una stima con le regole Irpef 2027, senza figli, premi o altri bonus.
- Le regole sui mutui e sui bonus sono state controllate il 30 dicembre 2026 e vanno ricontrollate a mano.

Scritto in gran parte con l'AI. Codice con licenza [MIT](LICENSE). Carattere [Gabarito](https://github.com/naipefoundry/gabarito), [OFL 1.1](docs/LICENZA-gabarito.txt).
