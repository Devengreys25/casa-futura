# Casa Futura

**Che casa puoi permetterti in Toscana, e quanto costa tenerla.**

Apri il sito: **[devengreys25.github.io/casa-futura](https://devengreys25.github.io/casa-futura/)**

Si parte in due modi:

- **dallo stipendio**: quanto guadagni, quanto hai da parte e dove cerchi casa, da solo o in coppia;
- **dalla spesa**: il budget iniziale e quanto vuoi pagare al mese, con o senza manutenzione e spese di casa.

Si apre sulla **Toscana**: 10 province e 273 Comuni, con quanti sono alla tua portata in ogni provincia. Dal menu si può passare a un'altra regione.

La pagina risponde con un prezzo, i metri che ci compri in quel Comune, la rata e le spese di ogni mese. Poi, se vuoi, apri il resto: le zone alla tua portata, quanto ti manca, quanto costano i lavori, cosa aiuta di più e cosa chiedere in banca.

> **Stato: prototipo.** È una stima per orientarsi, non una consulenza e non una promessa della banca.

## I tuoi numeri

Restano nella pagina: non vengono inviati né salvati da nessuna parte. La pagina scarica solo i prezzi e i tassi, che sono file di questo sito.

## Da dove vengono i dati

| Cosa | Fonte | Quando cambia |
|---|---|---|
| Prezzi delle case, 7.869 Comuni divisi in zone | Agenzia delle Entrate - OMI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.it), dalla raccolta [omi-portale](https://github.com/freidrichs-web/omi-portale), rielaborati | due volte l'anno |
| Tasso dei mutui | [Banca centrale europea](https://data.ecb.europa.eu/data/datasets/MIR/MIR.M.IT.B.A2C.P.R.A.2250.EUR.N) | ogni mese |

Ogni lunedì GitHub controlla se c'è qualcosa di nuovo e aggiorna i file da solo. Se un dato manca o sembra sbagliato, resta quello di prima e arriva un avviso.

I nomi dei Comuni vengono anche da [dati-secondlife](https://github.com/xbeat/dati-secondlife) e [comuni-json](https://github.com/matteocontrini/comuni-json). Le altre fonti, con le ipotesi del conto, sono in fondo alla pagina, sotto «Come faccio i conti».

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
- Le regole sui mutui e sui bonus sono state controllate il 30 dicembre 2026 e vanno ricontrollate a mano.

Scritto in gran parte con l'AI. Codice con licenza [MIT](LICENSE). Carattere [Gabarito](https://github.com/naipefoundry/gabarito), [OFL 1.1](docs/LICENZA-gabarito.txt).
