# Sonde in AutoCAD per la 0.8.4, secondo giro

Seduta del 2026-12-31 per la [tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075) (D7), voce 7 di [`docs/da-fare.md`](../../docs/da-fare.md). Segue [`autocad-sonde-0.8.4`](../autocad-sonde-0.8.4/esiti.md). Qui ci sono gli esiti, senza interpretarli. Dati per prova in [`esiti.json`](esiti.json).

- **Prodotto:** AutoCAD 2021 (accoreconsole R.47.0.0), postazione di casa, lingua en-US. Niente è stato provato con LT 2026.
- **File:** gli 11 di partenza hanno lo SHA-256 dell'elenco. AutoCAD apre solo copie, `AUDIT` senza correggere.
- **DWG scritti da AutoCAD:** tolto il nome di login (SummaryInfo e AppInfo, checksum di quelle pagine ricalcolati), oggetti non toccati. DXF, log e `.adt` ripuliti e controllati come nel primo giro.

## In breve

| Parte | Esito |
|---|---|
| A. Il minimo per un DXF di Tecnigrafo | fatta: due cose per ogni disegno, altre tre se c'è un `HATCH` |
| B. I DWG che ne nascono | fatta: 0 errori di `AUDIT` sui tre DXF, 9 DWG su 9 superati |
| C. Un layer nuovo in un disegno di AutoCAD | fatta: senza 390 scartato, con 390 aperto con 0 errori |
| D. Riferimento a una linea azzerato | fatta: si aprono tutti e tre, 1 errore di `AUDIT` ciascuno |
| E. `dwg-spline-modificate` | fatta: `RESULT: PASS`, [dxf-test-file#55](https://github.com/Matleyx78/dxf-test-file/pull/55) |

## A. Che cosa manca ai DXF di Tecnigrafo

### Il minimo, gruppo per gruppo

Nell'ordine in cui AutoCAD lo chiede. `$LWDEFAULT` manca già dai file di partenza.

| | Dove | Gruppi | Quando | Messaggio se manca |
|---|---|---|---|---|
| 1 | `LAYER`, ogni record, dopo il 370 | `390` = `0` | sempre | «Did not receive PlotStyleName» |
| 2 | `TABLE` `DIMSTYLE`, intestazione | `100` = `AcDbDimStyleTable`, al posto di `AcDbDimStyleTableRecord` | sempre | «Class separator for class AcDbDimStyleTable expected» |
| 3 | `HATCH`, dopo 10 e 20 | `210` = `0.0`, `220` = `0.0`, `230` = `1.0` | se c'è un `HATCH` | «expected group code 210» |
| 4 | `HATCH`, dopo il 70 | `71` = `0` | se c'è un `HATCH` | «expected group code 71» |
| 5 | `HATCH`, in fondo al contorno, prima del 75 | `97` = `0` | se c'è un `HATCH` | «expected group code 97» |

- La riga 1 viene dal primo giro: i file di questo giro hanno già il 390.
- Tolta una qualsiasi delle cinque, AutoCAD scarta di nuovo il file (`ErrorStatus=53`).
- **Non servono:** il dizionario `ACAD_PLOTSTYLENAME` e il suo `ACDBPLACEHOLDER` (con `390 0`), il 71 nell'intestazione di `DIMSTYLE`, il 30 di `HATCH`.
- **Un 390 che punta a un oggetto che manca** si apre ma con errori di `AUDIT`: 2 senza dizionario e segnaposto, 4 con il dizionario senza il segnaposto.
- **Con `$LWDEFAULT`** il file si apre lo stesso, con la riga «Unknown header variable $LWDEFAULT ignored».
- Quote, blocchi e spline di questi file non chiedono altro. L'`HATCH` provato è uno solo, con un contorno a polilinea.

### Punto 1. `s4-nuovo-vuoto-complete`

| Prova | File | Cambiato | Messaggio di AutoCAD | Aperto | Errori `AUDIT` |
|---|---|---|---|---|---:|
| [t00-vuoto-complete](log/parte-a/t00-vuoto-complete.txt) | `vuoto-complete` | niente | Class separator for class AcDbDimStyleTable expected on line 380. | **no** | — |
| [t01](log/parte-a/t01.txt) | `vuoto-complete` | DIMSTYLE: classe corretta |  | sì | 0 |

### Punto 2. `s4-nuovo-vuoto-zero`

| Prova | File | Cambiato | Messaggio di AutoCAD | Aperto | Errori `AUDIT` |
|---|---|---|---|---|---:|
| [z00](log/parte-a/z00.txt) | `vuoto-zero` | niente | Class separator for class AcDbDimStyleTable expected on line 380. | **no** | — |
| [z01](log/parte-a/z01.txt) | `vuoto-zero` | DIMSTYLE: classe corretta |  | sì | 0 |

`390 0` basta.

### Punto 3. Una cosa tolta alla volta

La correzione del punto 1 è una sola: senza, il file è quello della prova `t00-vuoto-complete`. In più sono stati tolti o cambiati i pezzi delle due varianti.

| Prova | File | Cambiato | Messaggio di AutoCAD | Aperto | Errori `AUDIT` |
|---|---|---|---|---|---:|
| [m-senza390](log/parte-a/m-senza390.txt) | `vuoto-complete` | DIMSTYLE: classe corretta; tolto il 390 dal layer 0 | Error in LAYER Table<br>Did not receive PlotStyleName on line 266. | **no** | — |
| [m-zero390](log/parte-a/m-zero390.txt) | `vuoto-complete` | DIMSTYLE: classe corretta; 390 messo a 0, dizionario presente |  | sì | 0 |
| [m-senzadizionario](log/parte-a/m-senzadizionario.txt) | `vuoto-complete` | DIMSTYLE: classe corretta; tolti dizionario e segnaposto, 390 ancora 102 |  | sì | 2 |
| [m-senzaplaceholder](log/parte-a/m-senzaplaceholder.txt) | `vuoto-complete` | DIMSTYLE: classe corretta; tolto solo il segnaposto |  | sì | 4 |
| [m-lwdefault](log/parte-a/m-lwdefault.txt) | `vuoto-complete` | DIMSTYLE: classe corretta; rimesso $LWDEFAULT | Unknown header variable $LWDEFAULT ignored on line 54. | sì | 0 |
| [m-senza71](log/parte-a/m-senza71.txt) | `vuoto-zero` | DIMSTYLE: classe corretta; DIMSTYLE: tolto il 71 dell'intestazione |  | sì | 0 |
| [m-senzaclasse](log/parte-a/m-senzaclasse.txt) | `vuoto-zero` | DIMSTYLE: tolti classe e 71 dell'intestazione | Class separator for class AcDbDimStyleTable expected on line 380. | **no** | — |

### Punto 4. `s4-nuovo-misto` e `s3-spline`

| Prova | File | Cambiato | Messaggio di AutoCAD | Aperto | Errori `AUDIT` |
|---|---|---|---|---|---:|
| [misto-zero-1](log/parte-a/misto-zero-1.txt) | `misto-zero` | DIMSTYLE: classe corretta | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 210 | **no** | — |
| [misto-zero-2](log/parte-a/misto-zero-2.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230 | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 71 | **no** | — |
| [misto-zero-3](log/parte-a/misto-zero-3.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 71 | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 97 | **no** | — |
| [misto-zero-4](log/parte-a/misto-zero-4.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 71; HATCH: 97 |  | sì | 0 |
| [misto-complete-1](log/parte-a/misto-complete-1.txt) | `misto-complete` | DIMSTYLE: classe corretta | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 210 | **no** | — |
| [misto-complete-4](log/parte-a/misto-complete-4.txt) | `misto-complete` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 71; HATCH: 97 |  | sì | 0 |
| [misto-m-senzadimstyle](log/parte-a/misto-m-senzadimstyle.txt) | `misto-zero` | HATCH: 210/220/230; HATCH: 71; HATCH: 97 | Class separator for class AcDbDimStyleTable expected on line 380. | **no** | — |
| [misto-m-senza210](log/parte-a/misto-m-senza210.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 71; HATCH: 97 | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 210 | **no** | — |
| [misto-m-senza71](log/parte-a/misto-m-senza71.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 97 | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 71 | **no** | — |
| [misto-m-senza97](log/parte-a/misto-m-senza97.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 71 | The following error was encountered while reading<br>in HATCH starting at line 1060:<br>Error: expected group code 97 | **no** | — |
| [misto-m-senza390](log/parte-a/misto-m-senza390.txt) | `misto-zero` | DIMSTYLE: classe corretta; HATCH: 210/220/230; HATCH: 71; HATCH: 97; tolto il 390 dal layer 0 | Error in LAYER Table<br>Did not receive PlotStyleName on line 266. | **no** | — |
| [s3-zero-0](log/parte-a/s3-zero-0.txt) | `spline-zero` | niente | Class separator for class AcDbDimStyleTable expected on line 380. | **no** | — |
| [s3-zero-1](log/parte-a/s3-zero-1.txt) | `spline-zero` | DIMSTYLE: classe corretta |  | sì | 0 |
| [s3-complete-1](log/parte-a/s3-complete-1.txt) | `spline-complete` | DIMSTYLE: classe corretta |  | sì | 0 |
| [s3-m-senza390](log/parte-a/s3-m-senza390.txt) | `spline-zero` | DIMSTYLE: classe corretta; tolto il 390 dal layer 0 | Error in LAYER Table<br>Did not receive PlotStyleName on line 266. | **no** | — |

`misto-complete-1` si è fermato sull'`HATCH` come `misto-zero-1`: le correzioni una alla volta sono state fatte sulla `zero`, poi portate tutte sulla `complete`.

## B. I DWG che ne nascono

Dalle varianti `-zero` con il minimo: [`dxf/parte-a/`](dxf/parte-a/). `AUDIT` sul DXF appena aperto: **0 errori in tutti e tre**. Nella stessa sessione DWG e DXF 2010, 2013 e 2018: [`dwg/parte-b/`](dwg/parte-b/), [`dxf/parte-b/sessione/`](dxf/parte-b/sessione/).

| File | Aperto | Recupero | Errori `AUDIT` | Log | Esito |
|---|---|---|---:|---|---|
| `s3-spline-minimo-2010.dwg` | sì | no | 0 | [log](log/parte-b/s3-spline-minimo-2010.txt) | superato |
| `s3-spline-minimo-2013.dwg` | sì | no | 0 | [log](log/parte-b/s3-spline-minimo-2013.txt) | superato |
| `s3-spline-minimo-2018.dwg` | sì | no | 0 | [log](log/parte-b/s3-spline-minimo-2018.txt) | superato |
| `s4-nuovo-misto-minimo-2010.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-misto-minimo-2010.txt) | superato |
| `s4-nuovo-misto-minimo-2013.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-misto-minimo-2013.txt) | superato |
| `s4-nuovo-misto-minimo-2018.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-misto-minimo-2018.txt) | superato |
| `s4-nuovo-vuoto-minimo-2010.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-vuoto-minimo-2010.txt) | superato |
| `s4-nuovo-vuoto-minimo-2013.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-vuoto-minimo-2013.txt) | superato |
| `s4-nuovo-vuoto-minimo-2018.dwg` | sì | no | 0 | [log](log/parte-b/s4-nuovo-vuoto-minimo-2018.txt) | superato |

- **`s3-spline`:** nessuna spline scartata. Tipo (70), nodi, vertici e punti di passaggio sono uguali in nove su dieci, nelle tre versioni e dopo la riapertura dei DWG.
- **La decima, `107`** (chiusa, un vertice spostato in Tecnigrafo): il 70 passa da **2059 a 9**, cioè perde 2 e 2048; nodi e vertici non cambiano. Il vertice spostato è il secondo, accanto alla chiusura. Le altre due chiuse, `104` (3115) e `10A` (2059), restano com'erano.
- A tutte AutoCAD aggiunge la normale 210/220/230 = 0, 0, 1.
- **`s4-nuovo-misto`:** nessun oggetto perso o di tipo diverso, stessi handle.
- **Layer `0`:** nei DXF di AutoCAD il 390 non è più `0`: punta a un `ACDBPLACEHOLDER` creato da AutoCAD insieme al dizionario.
- **`dwgscan.py`** sui 9 DWG: nessun nome, percorso del profilo o indirizzo.

## C. Un layer creato da Tecnigrafo in un disegno di AutoCAD

| File | Aperto | Messaggio | Errori `AUDIT` | Log |
|---|---|---|---:|---|
| `s6-layer-nuovo-senza-390.dxf` | **no**, `ErrorStatus=53` | Error in LAYER Table<br>Did not receive PlotStyleName on line 1800. | — | [log](log/parte-c/s6-senza.txt) |
| `s6-layer-nuovo-con-390.dxf` | sì | | 0 | [log](log/parte-c/s6-con.txt) |

La riga 1800 è la fine del record del layer `NUOVO-T`.

## D. Un oggetto grezzo con il riferimento a una linea azzerato

| File | Aperto | Recupero | Errori `AUDIT` | Log | Esito |
|---|---|---|---:|---|---|
| `s5-vincoli-2010-linea-nulla.dwg` | sì | no | 1 | [log](log/parte-d/s5-vincoli-2010-linea-nulla.txt) | **non superato** |
| `s5-vincoli-2013-linea-nulla.dwg` | sì | no | 1 | [log](log/parte-d/s5-vincoli-2013-linea-nulla.txt) | **non superato** |
| `s5-vincoli-2018-linea-nulla.dwg` | sì | no | 1 | [log](log/parte-d/s5-vincoli-2018-linea-nulla.txt) | **non superato** |

- `AUDIT` completo, «Total errors found 1 fixed 0», senza una riga che dica quale errore, né nella cronologia né nell'[`.adt`](adt/parte-d/). È lo stesso esito di `linea-manca` nel primo giro.
- Nei DXF che AutoCAD ne salva, 9C ha 330 = 0 e il primo gruppo 90 diverso da `dwg-vincoli` vale 5 invece di 0, come nel primo giro. Nessun oggetto dei vincoli manca.

## E. Un file di prova nuovo: le spline modificate

`dwg-spline-modificate`, 2010, 2013 e 2018 con i gemelli, `RESULT: PASS`: [dxf-test-file#55](https://github.com/Matleyx78/dxf-test-file/pull/55).

- La `SPLINE` degli script non ha la parametrizzazione: la ricetta parte da una copia di `dwg-spline-2018.dwg`, come previsto dalle istruzioni.
- Spostato un vertice, il 70 passa a 8 per *Chord* (era 1064), *Square root* (1096) e *Uniform* (1160), e a 2059 per la chiusa (3115). La chiusa per vertici resta 2059.
- Fra modificata e non modificata cambia un solo vertice; i nodi sono gli stessi. Nella *Chord* spariscono anche i punti di passaggio.
