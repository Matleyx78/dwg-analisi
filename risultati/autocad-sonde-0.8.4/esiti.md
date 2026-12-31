# Sonde in AutoCAD per la 0.8.4 (DWG in scrittura)

Seduta del 2026-12-31 per la [tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075) (D7), voce 6 di [`docs/da-fare.md`](../../docs/da-fare.md). Qui ci sono gli esiti, senza interpretarli. Dati per file in [`esiti.json`](esiti.json).

- **Prodotto:** AutoCAD 2021 (accoreconsole R.47.0.0), postazione di casa, lingua en-US. Le sedute passate erano con AutoCAD LT 2026.
- **Utente Windows:** non quello dedicato. Dai DWG scritti da AutoCAD è tolto il nome di login (SummaryInfo e AppInfo, con i checksum di quelle pagine ricalcolati); gli oggetti non sono toccati.
- **Ricetta per ogni DWG** (`/i` sulla copia): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS _DXF _V _<versione> 16 <dxf nella versione del DWG, se non 2018> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti. SHA-256 controllato prima di aprire.
- **DXF, log e `.adt`:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati, come i DWG, con `dwgscan.py`.

## In breve

| Sonda | Esito |
|---|---|
| 1. Script su AutoCAD 2021 | fatta: i sei file della tabella danno gli stessi esiti di LT 2026 |
| 2. Oggetto grezzo con un riferimento cambiato | **fermata**: il controllo `ricompresso` non si apre in nessuna versione |
| 3a. Spline scritte da Tecnigrafo | **non fatta**: AutoCAD scarta `s3-spline.dxf` all'apertura |
| 3b. Spline modificate in AutoCAD | fatta: 3 DWG su 3 superati |
| 4. File nato da zero | **non fatta**: AutoCAD scarta i due DXF all'apertura |
| 5. Oggetti che puntano a entità cancellabili | fatta: con la `LINE` che esiste superato, con l'handle che manca 1 errore di `AUDIT` |

## Criteri

- **aperto**: codice d'uscita 0, nessuna riga 'ErrorStatus=', domanda di AUDIT ('Fix any errors detected?') raggiunta, console non fermata dal tempo massimo (10 minuti)
- **non_aperto**: riga 'ErrorStatus=(-?\d+)' (con /i la console non apre il file e termina con quel codice), oppure console fermata dal tempo massimo
- **recupero**: una riga del log che corrisponde a '(?i)recover|not valid|damaged|corrupt|needs? recovery|requires? recovery'; null se il file non si apre: con /i la console non chiede e non fa il recupero, e _RECOVER in uno script perde lo script
- **audit**: riga 'Total errors found (\d+) fixed (\d+)' dopo '_.AUDIT _N'; audit_righe = le righe fra la domanda e il totale che non sono di avanzamento (^\s*Auditing , ^\s*Pass \d+ +\d+ +objects audited$, ^\s*\d+ +Blocks audited$, ^\s*Erased \d+ objects$); audit_completo = c'è 'Auditing Blocks' prima del totale (se no AUDIT si è fermato prima delle entità e il totale conta solo quello che ha visto)
- **dxf**: se il file si apre ma la console non arriva al salvataggio (script fermato dopo AUDIT), secondo giro con il solo '_.SAVEAS', senza AUDIT, scritto nelle note
- **note**: le altre righe del log che non sono quelle di ogni apertura (riferimenti esterni, font, domande inattese), il tempo massimo, l'ultima riga di una console fermata
- **superato**: aperto, nessun recupero, zero errori di AUDIT
- **adt**: rapporto di AUDIT (AUDITCTL 1 durante il giro, poi rimesso com'era); adt_solo = le sue righe che la cronologia non mostra. Non entra in 'superato'
- **dxf_versione**: DXF nella stessa versione del DWG, salvato dopo il DXF 2018; per un DWG 2018 è lo stesso file. Non entra in 'superato'

## Sonda 1. Lo script di controllo su AutoCAD 2021

| File | Aperto | Recupero | Errori AUDIT | Log | Esito | Con LT 2026 |
|---|---|---|---:|---|---|---|
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2018.dwg` | sì | no | 18 | [log](log/sonda-1/dxf-dwg/dwg/segnaposto/dwg-vuoto-2018.txt) | **non superato** | aperto, AUDIT 18 errori (fuori tabella) |
| `dxf-dwg/dwg/stili/dwg-vuoto-2010.dwg` | sì | no | 0 | [log](log/sonda-1/dxf-dwg/dwg/stili/dwg-vuoto-2010.txt) | superato | superato |
| `dxf-dwg/dwg/stili/dwg-vuoto-2013.dwg` | sì | no | 0 | [log](log/sonda-1/dxf-dwg/dwg/stili/dwg-vuoto-2013.txt) | superato | superato |
| `dxf-dwg/dwg/stili/dwg-vuoto-2018.dwg` | sì | no | 0 | [log](log/sonda-1/dxf-dwg/dwg/stili/dwg-vuoto-2018.txt) | superato | superato |
| `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2018.dwg` | sì | no | 2 | [log](log/sonda-1/scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2018.txt) | **non superato** | aperto, AUDIT 2 errori |
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2018.dwg` | no | ? | — | [log](log/sonda-1/scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2018.txt) | **non superato** | non aperto, ErrorStatus=53 |
| `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2018.dwg` | sì | no | 4 (interrotto) | [log](log/sonda-1/scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2018.txt) | **non superato** | aperto, AUDIT 4 errori, interrotto |

- `segnaposto/dwg-vuoto-2018` è in più, fuori dalla tabella delle istruzioni: LT 2026 contava 18 errori e ne mostrava 2 righe.
- **Senza anteprima:** i tre `stili/dwg-vuoto` sono superati.
- **`AUDITCTL`:** la console del 2021 scrive il rapporto `.adt`. In nessuno dei file aperti ha righe che la cronologia non mostra; per `segnaposto/dwg-vuoto-2018` sono le stesse 2 righe `AcDbTableStyle(65)`, con 18 errori nel totale. La variabile resta salvata fra una console e l'altra: era 0, è stata rimessa a 0 e riletta.
- **`_.RECOVER`** del primo file, nella console aperta sul modello: la cronologia non scrive niente del recupero. Lo script continua per una riga (`DWGNAME` è il file recuperato), poi la console si ferma al comando dopo e non scrive più niente:
  - con `_.AUDIT`: fermata dopo 600 s, 336 s di CPU ([log](log/sonda-1/recover/rotto.txt));
  - con `_.SAVEAS` al posto di `_.AUDIT`: fermata dopo 45 s, non 10 minuti ([log](log/sonda-1/recover/rotto-senza-audit.txt));
  - con un file sano (`stili/dwg-vuoto-2018`) lo stesso script arriva in fondo ([log](log/sonda-1/recover/sano.txt)).
- Lo script adattato non è stato provato con LT 2026.

## Sonda 2. Un oggetto grezzo che punta a un oggetto che non c'è

**Fermata:** il controllo `ricompresso` non è superato in 2010, 2013 e 2018 (`ErrorStatus=53`). Secondo le istruzioni gli altri casi non dicono niente; i loro esiti sono qui solo come dati. L'ultima colonna conta i byte diversi da `dwg-acis` di dxf-test-file, nella stessa versione.

| File | Aperto | Recupero | Errori AUDIT | Log | Esito | Byte diversi |
|---|---|---|---:|---|---|---|
| `s2-acis-2010-posseduto-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2010-posseduto-manca.txt) | **non superato** | 9 |
| `s2-acis-2010-proprietario-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2010-proprietario-manca.txt) | **non superato** | 7182 |
| `s2-acis-2010-puntatore-esiste.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2010-puntatore-esiste.txt) | superato | 10 |
| `s2-acis-2010-puntatore-manca.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2010-puntatore-manca.txt) | superato | 12 |
| `s2-acis-2010-ricompresso.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2010-ricompresso.txt) | **non superato** | 7187 |
| `s2-acis-2013-posseduto-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2013-posseduto-manca.txt) | **non superato** | 10 |
| `s2-acis-2013-proprietario-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2013-proprietario-manca.txt) | **non superato** | 11404 |
| `s2-acis-2013-puntatore-esiste.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2013-puntatore-esiste.txt) | superato | 9 |
| `s2-acis-2013-puntatore-manca.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2013-puntatore-manca.txt) | superato | 12 |
| `s2-acis-2013-ricompresso.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2013-ricompresso.txt) | **non superato** | 11412 |
| `s2-acis-2018-posseduto-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2018-posseduto-manca.txt) | **non superato** | 11 |
| `s2-acis-2018-proprietario-manca.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2018-proprietario-manca.txt) | **non superato** | 10586 |
| `s2-acis-2018-puntatore-esiste.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2018-puntatore-esiste.txt) | superato | 11 |
| `s2-acis-2018-puntatore-manca.dwg` | sì | no | 0 | [log](log/sonda-2/s2-acis-2018-puntatore-manca.txt) | superato | 11 |
| `s2-acis-2018-ricompresso.dwg` | no | ? | — | [log](log/sonda-2/s2-acis-2018-ricompresso.txt) | **non superato** | 10581 |

I sei file con migliaia di byte diversi (`ricompresso` e `proprietario-manca`) non si aprono. Fra quelli con 9-12 byte si aprono `puntatore-esiste` e `puntatore-manca`, non si apre `posseduto-manca`.

## Sonda 3. Le spline senza punti di passaggio

### 3a. `s3-spline.dxf`

**Non fatta.** Con `/i` AutoCAD scarta il DXF e la console esce con il codice 53 ([log](log/sonda-3/s3-spline.txt)):

```text
Unknown header variable $LWDEFAULT ignored on line 58.
Error in LAYER Table
Did not receive PlotStyleName on line 270.
Invalid or incomplete DXF input -- drawing discarded.
ERROR: Something went wrong. ErrorStatus=53.
```

La riga 270 è la fine del record del layer `0` (handle FD), che non ha il gruppo 390. Nessun DWG scritto, quindi non si sa se AutoCAD scarta o cambia qualche spline.

### 3b. `dwg-spline-2018.dwg` modificato

`SPLINEDIT` *Refine*, *Move* funziona nella console. Nella stessa sessione `AUDIT` 0 errori ([log](log/sonda-3/s3b-spline-modificata-sessione.txt)), poi DXF e DWG nelle tre versioni.

| Handle | Che cosa | Prima | Dopo | 70 | 74 |
|---|---|---|---|---|---|
| A5 (*Chord*) | vertice 3 | 23.750613, 41.827382 | 24.123, 43.456 | 1064 → 8 | 5 → 0 |
| 8C (*Square root*) | vertice 3 | 26.288557, 203.964898 | 27.321, 206.543 | 1096 → 8 | 0 |
| 91 (chiusa) | vertice 5 | 112.888313, 242.554130 | 143.21, 238.765 | 3115 → 2059 | 0 |
| 8D (*Uniform*) | `MOVE` di 3.25, −4.75 | | | 1160 | 0 |

- In `A5` spariscono anche il gruppo 44 e i punti di passaggio (11, 21, 31). Nelle altre spline del disegno non cambia niente; nessuna spline persa.
- Valori letti dai DXF della sessione, uguali nelle tre versioni: [`dxf/sonda-3/sessione/`](dxf/sonda-3/sessione/). DWG in [`dwg/sonda-3/`](dwg/sonda-3/).

| File | Aperto | Recupero | Errori AUDIT | Log | Esito |
|---|---|---|---:|---|---|
| `s3b-spline-modificata-2010.dwg` | sì | no | 0 | [log](log/sonda-3/s3b-spline-modificata-2010.txt) | superato |
| `s3b-spline-modificata-2013.dwg` | sì | no | 0 | [log](log/sonda-3/s3b-spline-modificata-2013.txt) | superato |
| `s3b-spline-modificata-2018.dwg` | sì | no | 0 | [log](log/sonda-3/s3b-spline-modificata-2018.txt) | superato |

## Sonda 4. Un file nato da zero

**Non fatta.** Con `/i` AutoCAD scarta tutti e due i DXF, `s4-nuovo-vuoto.dxf` ([log](log/sonda-4/s4-nuovo-vuoto.txt)) e `s4-nuovo-misto.dxf` ([log](log/sonda-4/s4-nuovo-misto.txt)), con gli stessi messaggi della 3a, sulla stessa riga 270. Nessun DWG scritto: non si sa che cosa AutoCAD aggiungerebbe, e non c'è niente da controllare per i percorsi del profilo.

## Sonda 5. Oggetti grezzi che puntano a entità che si possono cancellare

File di prova nuovo `dwg-vincoli`, 2010, 2013 e 2018 con i gemelli, `RESULT: PASS`: [dxf-test-file#54](https://github.com/Matleyx78/dxf-test-file/pull/54).

- **Comandi nella console:** `GEOMCONSTRAINT` *Coincident*, `DIMCONSTRAINT` *Aligned* e `ARRAYRECT` associativo funzionano. `GEOMCONSTRAINT` *Parallel* non accetta gli oggetti («Invalid selection for Parallel»); il vincolo è messo con `AUTOCONSTRAIN` su due linee disegnate parallele.
- **Chi punta a una `LINE`:** tre `ACDBASSOCGEOMDEPENDENCY`, tutti con il codice 4 (9C → 8D, 9D → 8E, AF → 90). **A un `CIRCLE`:** nessuno; l'array punta a `INSERT` e record di blocco.
- Un solo codice, quindi una sola coppia, sulla copia 2018: il riferimento di 9C mandato alla `LINE` 94 (controllo) e all'handle 92, che non esiste. Nessuna pagina ricompressa. DWG in [`dwg/sonda-5/`](dwg/sonda-5/).

| File | Aperto | Recupero | Errori AUDIT | Log | Esito |
|---|---|---|---:|---|---|
| `dwg-vincoli-2018.dwg` | sì | no | 0 | [log](log/sonda-5/dwg-vincoli-2018.txt) | superato |
| `s5-vincoli-2018-linea-esiste.dwg` | sì | no | 0 | [log](log/sonda-5/s5-vincoli-2018-linea-esiste.txt) | superato |
| `s5-vincoli-2018-linea-manca.dwg` | sì | no | 1 | [log](log/sonda-5/s5-vincoli-2018-linea-manca.txt) | **non superato** |

- **`linea-manca`:** `AUDIT` completo, «Total errors found 1 fixed 0», ma nessuna riga dice quale errore, né nella cronologia né nel rapporto [`.adt`](adt/sonda-5/s5-vincoli-2018-linea-manca.adt). Nel DXF che AutoCAD ne salva, 9C ha 330 = 0 al posto di 8D e il primo gruppo 90 diverso vale 5 invece di 0.
- **`linea-esiste`:** nel DXF che AutoCAD ne salva mancano 9C e 9D, e il gruppo dei vincoli 9B non li elenca più. Nell'originale ci sono.
