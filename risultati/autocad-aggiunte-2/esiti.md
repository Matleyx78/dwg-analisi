# Seduta con AutoCAD: DWG riscritti del secondo lotto delle aggiunte

Seduta con AutoCAD del 2026-12-13 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), voce 5 di [`docs/da-fare.md`](../../docs/da-fare.md). Stessa postazione, stesso script e stessi criteri delle voci 1 e 3 ([`autocad-dxf-dwg/`](../autocad-dxf-dwg/esiti.md), [`autocad-dxf-dwg-stili/`](../autocad-dxf-dwg-stili/esiti.md)). Dati per file in [`esiti.json`](esiti.json).

- **Riscritti** (92 DWG, variante `riscritti`): [`aggiunte-2/scrittura/elenco.json`](../aggiunte-2/scrittura/elenco.json), secondo lotto delle aggiunte (`dwg-ellissi`, `dwg-spline`, `dwg-polilinee-reti`, `dwg-stile-tabella-*`), ACadSharp e LibreDWG, da DWG e da DXF. SHA-256 controllato prima di aprire ogni file.
- **Originali** (23 DWG, variante `originale`, per controllo): `dwg/<gruppo>-<versione>.dwg` di dxf-test-file al commit `7cd064d`, gli stessi gruppi e versioni dell'elenco, SHA-256 controllato contro il report `.txt` del pacchetto.

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. La lettura degli esiti è della chat, nel documento di analisi.
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`.

## In breve

Gli esiti, senza interpretarli: la lettura la fa la chat in [`docs/analisi.md`](../../docs/analisi.md).

- **Originali** (controllo): **23 su 23 superati**, `AUDIT` completo con 0 errori, in 1,5-2,8 s.
- **Riscritti da DWG:** **46 su 46 superati**, ACadSharp 23 su 23 e LibreDWG 23 su 23, in tutte le versioni e in tutti i gruppi, `AUDIT` completo con 0 errori.
- **ACadSharp da DXF:** **0 su 23 aperti**. Tutti danno `ErrorStatus=53` prima di «Regenerating model.».
- **LibreDWG da DXF:** **14 su 23 aperti, nessuno superato**.
  - Non aperti (`ErrorStatus=53`): tutti i 2010 e i 2013 (`dwg-ellissi`, `dwg-polilinee-reti`, `dwg-spline`, `dwg-stile-tabella-base`) e `dwg-spline-2018`. Tutti prima di «Regenerating model.», tranne `dwg-spline-2018`, che dà `ErrorStatus=53` dopo.
  - `dwg-ellissi-2018`, `dwg-polilinee-reti-2018`, `dwg-stile-tabella-base-2018`: aperti. `AUDIT` si ferma dopo *Auditing Tables*, con 4 errori nelle variabili d'intestazione `UXAREA`, `UXDWG`, `UXLENI` e `UXLENO`. Il DXF è scritto in un secondo giro, senza `AUDIT`.
  - Le 11 varianti `dwg-stile-tabella-*` 2018: aperte, `AUDIT` completo con **8 errori, 0 corretti**, gli stessi in tutte e 11: le 4 variabili `UX*` dell'intestazione e, due volte, `DIMTXT` e `DIMALTF` a 0 nello stile di quota `Annotative` («was not repaired»).
- **In tutto:** **69 su 115 superati**.
- **Recupero dei 32 file che la console non apre** (23 ACadSharp e 9 LibreDWG, da DXF; AutoCAD LT con l'interfaccia, senza mani, con la sorveglianza della voce 3; sezione in fondo): **32 su 32 recuperati**, in 12-21 s, nessun blocco e nessuna finestra di dialogo. `RECOVER` trova e corregge da 7 a 23 errori, poi `AUDIT _N` dà 0 errori su tutti i 32, e il DXF 2018 è scritto. Nei file recuperati mancano però alcune entità:
  - ACadSharp: in tutti e 23 il recupero scarta il dizionario `AcDbDictionaryWithDefault` (handle E, `eUnknownHandle`) e crea un `ACAD_PLOTSTYLENAME` nuovo; nei 2010 scarta anche un `AcDbVisualStyle` (handle 34, `eDwgObjectImproperlyRead`). Le 13 voci `dwg-stile-tabella-*` hanno 22-23 errori corretti, gli altri gruppi 13-14. In `dwg-polilinee-reti` (2010, 2013, 2018) scarta in più due `AcDbPolyFaceMesh` (handle 93 e 9F, `eWrongObjectType`);
  - LibreDWG: in `dwg-polilinee-reti` 2010 e 2013 scarta gli stessi due `AcDbPolyFaceMesh` e cancella tre `AcDbPolygonMesh` («could not be repaired. It will be Erased.», handle B6, 114, 162); in `dwg-spline` scarta `AcDbSpline` 91 (`eWrongObjectType`) e altre spline per `eGeneralModelingFailure`: 2 nel 2010 (178, 1A8), 6 nel 2013 e nel 2018 (A5, A6, A7, A8, 178, 1A8); `dwg-ellissi` 2010 e 2013 e `dwg-stile-tabella-base` 2010 e 2013 non perdono entità: correzioni delle 4 variabili `UX*`, di `DIMTXT`/`DIMALTF` e dello stile di quota `ISO-25` («Not in Table, Added»), e nei 2013 anche un'applicazione registrata della tabella `VPORT` (`$AUDIT_BAD_APPID1`, «Replaced Record»).
- **Variabili:** `PROXYNOTICE` e `CMDDIA` erano 1 e 1, messe a 0 durante ogni recupero e rimesse a 1 alla fine (lette di nuovo con un avvio a parte).

## Criteri

- **aperto**: codice d'uscita 0, nessuna riga 'ErrorStatus=', domanda di AUDIT ('Fix any errors detected?') raggiunta, console non fermata dal tempo massimo (10 minuti)
- **non_aperto**: riga 'ErrorStatus=(-?\d+)' (con /i la console non apre il file e termina con quel codice), oppure console fermata dal tempo massimo
- **recupero**: una riga del log che corrisponde a '(?i)recover|not valid|damaged|corrupt|needs? recovery|requires? recovery'; null se il file non si apre: con /i la console non chiede e non fa il recupero, e _RECOVER in uno script perde lo script
- **audit**: riga 'Total errors found (\d+) fixed (\d+)' dopo '_.AUDIT _N'; audit_righe = le righe fra la domanda e il totale che non sono di avanzamento (^\s*Auditing , ^\s*Pass \d+ +\d+ +objects audited$, ^\s*\d+ +Blocks audited$, ^\s*Erased \d+ objects$); audit_completo = c'è 'Auditing Blocks' prima del totale (se no AUDIT si è fermato prima delle entità e il totale conta solo quello che ha visto)
- **dxf**: se il file si apre ma la console non arriva al salvataggio (script fermato dopo AUDIT), secondo giro con il solo '_.SAVEAS', senza AUDIT, scritto nelle note
- **note**: le altre righe del log che non sono quelle di ogni apertura (riferimenti esterni, font, domande inattese), il tempo massimo, l'ultima riga di una console fermata
- **superato**: aperto, nessun recupero, zero errori di AUDIT

## Riepilogo per variante e versione

| Variante | Versione | File | Aperti | Errori AUDIT (per disegno) |
|---|---|---:|---:|---|
| `originale` | 2010 | 4 | 4 | dwg-ellissi: 0; dwg-polilinee-reti: 0; dwg-spline: 0; dwg-stile-tabella-base: 0 |
| `originale` | 2013 | 4 | 4 | dwg-ellissi: 0; dwg-polilinee-reti: 0; dwg-spline: 0; dwg-stile-tabella-base: 0 |
| `originale` | 2018 | 15 | 15 | dwg-ellissi: 0; dwg-polilinee-reti: 0; dwg-spline: 0; dwg-stile-tabella-allineamento: 0; dwg-stile-tabella-base: 0; dwg-stile-tabella-bordi-esterni: 0; dwg-stile-tabella-bordi-interni: 0; dwg-stile-tabella-cella: 0; dwg-stile-tabella-direzione-su: 0; dwg-stile-tabella-formato: 0; dwg-stile-tabella-margini: 0; dwg-stile-tabella-riempimento: 0; dwg-stile-tabella-senza-intestazione: 0; dwg-stile-tabella-senza-titolo: 0; dwg-stile-tabella-testo-dati: 0 |
| `riscritti` | 2010 | 16 | 8 | dwg-ellissi: 0; dwg-ellissi: non aperto; dwg-ellissi: 0; dwg-ellissi: non aperto; dwg-polilinee-reti: 0; dwg-polilinee-reti: non aperto; dwg-polilinee-reti: 0; dwg-polilinee-reti: non aperto; dwg-spline: 0; dwg-spline: non aperto; dwg-spline: 0; dwg-spline: non aperto; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: non aperto; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: non aperto |
| `riscritti` | 2013 | 16 | 8 | dwg-ellissi: 0; dwg-ellissi: non aperto; dwg-ellissi: 0; dwg-ellissi: non aperto; dwg-polilinee-reti: 0; dwg-polilinee-reti: non aperto; dwg-polilinee-reti: 0; dwg-polilinee-reti: non aperto; dwg-spline: 0; dwg-spline: non aperto; dwg-spline: 0; dwg-spline: non aperto; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: non aperto; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: non aperto |
| `riscritti` | 2018 | 60 | 44 | dwg-ellissi: 0; dwg-ellissi: non aperto; dwg-ellissi: 0; dwg-ellissi: 4 (AUDIT interrotto); dwg-polilinee-reti: 0; dwg-polilinee-reti: non aperto; dwg-polilinee-reti: 0; dwg-polilinee-reti: 4 (AUDIT interrotto); dwg-spline: 0; dwg-spline: non aperto; dwg-spline: 0; dwg-spline: non aperto; dwg-stile-tabella-allineamento: 0; dwg-stile-tabella-allineamento: non aperto; dwg-stile-tabella-allineamento: 0; dwg-stile-tabella-allineamento: 8; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: non aperto; dwg-stile-tabella-base: 0; dwg-stile-tabella-base: 4 (AUDIT interrotto); dwg-stile-tabella-bordi-esterni: 0; dwg-stile-tabella-bordi-esterni: non aperto; dwg-stile-tabella-bordi-esterni: 0; dwg-stile-tabella-bordi-esterni: 8; dwg-stile-tabella-bordi-interni: 0; dwg-stile-tabella-bordi-interni: non aperto; dwg-stile-tabella-bordi-interni: 0; dwg-stile-tabella-bordi-interni: 8; dwg-stile-tabella-cella: 0; dwg-stile-tabella-cella: non aperto; dwg-stile-tabella-cella: 0; dwg-stile-tabella-cella: 8; dwg-stile-tabella-direzione-su: 0; dwg-stile-tabella-direzione-su: non aperto; dwg-stile-tabella-direzione-su: 0; dwg-stile-tabella-direzione-su: 8; dwg-stile-tabella-formato: 0; dwg-stile-tabella-formato: non aperto; dwg-stile-tabella-formato: 0; dwg-stile-tabella-formato: 8; dwg-stile-tabella-margini: 0; dwg-stile-tabella-margini: non aperto; dwg-stile-tabella-margini: 0; dwg-stile-tabella-margini: 8; dwg-stile-tabella-riempimento: 0; dwg-stile-tabella-riempimento: non aperto; dwg-stile-tabella-riempimento: 0; dwg-stile-tabella-riempimento: 8; dwg-stile-tabella-senza-intestazione: 0; dwg-stile-tabella-senza-intestazione: non aperto; dwg-stile-tabella-senza-intestazione: 0; dwg-stile-tabella-senza-intestazione: 8; dwg-stile-tabella-senza-titolo: 0; dwg-stile-tabella-senza-titolo: non aperto; dwg-stile-tabella-senza-titolo: 0; dwg-stile-tabella-senza-titolo: 8; dwg-stile-tabella-testo-dati: 0; dwg-stile-tabella-testo-dati: non aperto; dwg-stile-tabella-testo-dati: 0; dwg-stile-tabella-testo-dati: 8 |

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| autocad | originale | 23 | 23 | 0 | 23 | 23 | 23 | 23 |
| acadsharp | da-dwg | 23 | 23 | 0 | 23 | 23 | 23 | 23 |
| acadsharp | da-dxf | 23 | 0 | 0 | 0 | 0 | 0 | 0 |
| libredwg | da-dwg | 23 | 23 | 0 | 23 | 23 | 23 | 23 |
| libredwg | da-dxf | 23 | 14 | 0 | 11 | 0 | 14 | 0 |
| **totale** | | 115 | 83 | 0 | 80 | 69 | 83 | 69 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `dxf-test-file:dwg/dwg-ellissi-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-ellissi-2010.dxf) | 2.8 | superato |  |
| `dxf-test-file:dwg/dwg-ellissi-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-ellissi-2013.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-ellissi-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-ellissi-2018.dxf) | 2 | superato |  |
| `dxf-test-file:dwg/dwg-polilinee-reti-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-reti-2010.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-polilinee-reti-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-reti-2013.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-polilinee-reti-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-reti-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-spline-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-spline-2010.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-spline-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-spline-2013.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-spline-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-spline-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-allineamento-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-allineamento-2018.dxf) | 1.5 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-base-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-base-2010.dxf) | 1.5 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-base-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-base-2013.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-base-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-base-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-bordi-esterni-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-bordi-esterni-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-bordi-interni-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-bordi-interni-2018.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-cella-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-cella-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-direzione-su-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-direzione-su-2018.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-formato-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-formato-2018.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-margini-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-margini-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-riempimento-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-riempimento-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-senza-intestazione-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-senza-intestazione-2018.dxf) | 1.5 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-senza-titolo-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-senza-titolo-2018.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-stile-tabella-testo-dati-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-stile-tabella-testo-dati-2018.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-ellissi-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-ellissi-2010.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-ellissi-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-ellissi-2010.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2010.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-ellissi-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-ellissi-2013.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-ellissi-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-ellissi-2013.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2013.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-ellissi-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-ellissi-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-ellissi-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-ellissi-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2018.dwg` | sì | no | 4 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-ellissi-2018.dxf) | 3.1 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-reti-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-polilinee-reti-2010.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2010.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-reti-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-polilinee-reti-2010.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-reti-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-polilinee-reti-2013.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-reti-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-polilinee-reti-2013.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2013.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-reti-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-polilinee-reti-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-reti-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-polilinee-reti-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2018.dwg` | sì | no | 4 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-polilinee-reti-2018.dxf) | 3 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-spline-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-spline-2010.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2010.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-spline-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-spline-2010.dxf) | 1.7 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2010.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-spline-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-spline-2013.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-spline-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-spline-2013.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2013.dwg` | no | ? | — | — | 2.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-spline-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-spline-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-spline-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-spline-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-allineamento-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-allineamento-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-allineamento-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-allineamento-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-allineamento-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-allineamento-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-allineamento-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-base-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-base-2010.dxf) | 1.7 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-base-2010.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-base-2010.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2010.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-base-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-base-2013.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-base-2013.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-base-2013.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-base-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-base-2018.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-base-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-base-2018.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2018.dwg` | sì | no | 4 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-base-2018.dxf) | 3 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-bordi-esterni-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-bordi-esterni-2018.dxf) | 1.7 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-bordi-esterni-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-bordi-esterni-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-bordi-interni-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-bordi-interni-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-interni-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-bordi-interni-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-bordi-interni-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-bordi-interni-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-bordi-interni-2018.dxf) | 1.6 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-cella-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-cella-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-cella-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-cella-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-cella-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-cella-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-cella-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-direzione-su-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-direzione-su-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-direzione-su-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-direzione-su-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-direzione-su-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-direzione-su-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-direzione-su-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-formato-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-formato-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-formato-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-formato-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-formato-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-formato-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-formato-2018.dxf) | 1.4 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-margini-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-margini-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-margini-2018.dwg` | no | ? | — | — | 1.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-margini-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-margini-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-margini-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-margini-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-riempimento-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-riempimento-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-riempimento-2018.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-riempimento-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-riempimento-2018.dxf) | 1.6 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-riempimento-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-riempimento-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-senza-intestazione-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-senza-intestazione-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-senza-intestazione-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-senza-intestazione-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-senza-titolo-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-senza-titolo-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-titolo-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-senza-titolo-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-senza-titolo-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-senza-titolo-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-senza-titolo-2018.dxf) | 1.5 | **non superato** |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dwg/dwg-stile-tabella-testo-dati-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/acadsharp/da-dwg/dwg-stile-tabella-testo-dati-2018.dxf) | 1.5 | superato |  |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-testo-dati-2018.dwg` | no | ? | — | — | 2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dwg/dwg-stile-tabella-testo-dati-2018.dwg` | sì | no | 0 | [dxf](dxf/riscritti/libredwg/da-dwg/dwg-stile-tabella-testo-dati-2018.dxf) | 1.4 | superato |  |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-testo-dati-2018.dwg` | sì | no | 8 | [dxf](dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-testo-dati-2018.dxf) | 1.6 | **non superato** |  |

## Righe degli errori di AUDIT

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-allineamento-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-bordi-interni-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-cella-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-direzione-su-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-formato-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-margini-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-riempimento-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-senza-titolo-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-testo-dati-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "Annotative"
                                  was not repaired.
```

## Recupero con AutoCAD LT (interfaccia, senza mani)

La console non tenta mai il recupero (passo 4). Qui AutoCAD LT 2026 con l'interfaccia, avviato da riga di comando con uno script, un avvio per file e nessun clic: `acadlt.exe /nologo /t acadiso-Tecnigrafo.dwt /b <script> /language en-US`. Ricetta: `_.RECOVER <dwg>` (con `FILEDIA` a 0, che sul PC di lavoro era già 0), stampa di `DWGNAME`, `_.AUDIT _N`, DXF 2018 a 16 decimali, DWG di scarto, `_.COPYHIST` (la cronologia negli appunti: nessun file di log letto dal profilo), `_.QUIT`. Dati in [`recupero/esiti.json`](recupero/esiti.json), cronologia di ogni file in `recupero/log/`, DXF dopo il recupero in `recupero/dxf/` (ripuliti come sopra e controllati con `dwgscan.py`).

`RECOVER` fa da solo un controllo che **corregge** (non si può dirgli di no): «trovati / corretti» sono suoi. `AUDIT _N` dopo è sul disegno già recuperato.

| File | Recupero riuscito | Database salvato | Errori trovati / corretti dal recupero | AUDIT dopo | DXF | Secondi | Note |
|---|---|---|---|---:|---|---:|---|
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-ellissi-2010.dxf) | 20.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2010.dwg` | sì | sì | 7 / 7 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-ellissi-2010.dxf) | 14.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2013.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-ellissi-2013.dxf) | 14.1 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2013.dwg` | sì | sì | 8 / 8 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-ellissi-2013.dxf) | 13.5 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2018.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-ellissi-2018.dxf) | 13.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-polilinee-reti-2010.dxf) | 13.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2010.dwg` | sì | sì | 11 / 11 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-polilinee-reti-2010.dxf) | 13.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2013.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-polilinee-reti-2013.dxf) | 13.2 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2013.dwg` | sì | sì | 12 / 12 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-polilinee-reti-2013.dxf) | 12.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2018.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-polilinee-reti-2018.dxf) | 13.2 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-spline-2010.dxf) | 12.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2010.dwg` | sì | sì | 7 / 7 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-spline-2010.dxf) | 13.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2013.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-spline-2013.dxf) | 13.1 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2013.dwg` | sì | sì | 8 / 8 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-spline-2013.dxf) | 12.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2018.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-spline-2018.dxf) | 13.2 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2018.dwg` | sì | sì | 8 / 8 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-spline-2018.dxf) | 12.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-allineamento-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-allineamento-2018.dxf) | 12.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2010.dwg` | sì | sì | 23 / 23 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-base-2010.dxf) | 12.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2010.dwg` | sì | sì | 7 / 7 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-base-2010.dxf) | 12.6 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2013.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-base-2013.dxf) | 12.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2013.dwg` | sì | sì | 8 / 8 | 0 | [dxf](recupero/dxf/riscritti/libredwg/da-dxf/dwg-stile-tabella-base-2013.dxf) | 12.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-base-2018.dxf) | 21.1 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dxf) | 16.5 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-interni-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-bordi-interni-2018.dxf) | 15.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-cella-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-cella-2018.dxf) | 15.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-direzione-su-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-direzione-su-2018.dxf) | 15 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-formato-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-formato-2018.dxf) | 15.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-margini-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-margini-2018.dxf) | 14.5 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-riempimento-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-riempimento-2018.dxf) | 14.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dxf) | 13.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-titolo-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-senza-titolo-2018.dxf) | 13.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |
| `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-testo-dati-2018.dwg` | sì | sì | 22 / 22 | 0 | [dxf](recupero/dxf/riscritti/acadsharp/da-dxf/dwg-stile-tabella-testo-dati-2018.dxf) | 13.6 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; variabili dopo RECOVER: PROXYNOTICE=0 CMDDIA=0 |

### Messaggi del recupero

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2010.dwg`

```text
Valid objects 224    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 14 fixed 14
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 20.8 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2
   4 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   6 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   6 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) errore
  14 s: finestre nascoste:  x23

  14 s: CPU 146.3% di un core (18.3% della macchina, 8 core), memoria 258 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2010.dwg`

```text
Valid objects 230    Invalid objects 0
Salvaged database from drawing.
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 7 fixed 7
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 14.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 117.0% di un core (14.6% della macchina, 8 core), memoria 266 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2013.dwg`

```text
Valid objects 174    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 14.1 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 121.7% di un core (15.2% della macchina, 8 core), memoria 379 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-ellissi-2013.dwg`

```text
Valid objects 180    Invalid objects 0
Salvaged database from drawing.
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 8 fixed 8
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.5 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 120.7% di un core (15.1% della macchina, 8 core), memoria 388 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-ellissi-2018.dwg`

```text
Valid objects 166    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.8 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 121.4% di un core (15.2% della macchina, 8 core), memoria 371 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2010.dwg`

```text
Valid objects 523    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbSpace (×17)
Failed to read id #… of 10. Error 34 (eWrongObjectType). Ignored (×10)
Reading handle 93 object type AcDbPolyFaceMesh
Error 34 (eWrongObjectType)                       Object discarded (×2)
Failed to read id #… of 7. Error 34 (eWrongObjectType). Ignored (×7)
Reading handle 9F object type AcDbPolyFaceMesh
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 14 fixed 14
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.9 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 117.4% di un core (14.7% della macchina, 8 core), memoria 393 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2010.dwg`

```text
Valid objects 230    Invalid objects 0
Salvaged database from drawing.
AcDbSpace (×17)
Failed to read id #… of 10. Error 34 (eWrongObjectType). Ignored (×10)
Reading handle 93 object type AcDbPolyFaceMesh
Error 34 (eWrongObjectType)                       Object discarded (×2)
Failed to read id #… of 7. Error 34 (eWrongObjectType). Ignored (×7)
Reading handle 9F object type AcDbPolyFaceMesh
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
AcDbPolygonMesh(B6)               could not be repaired.  It will be Erased.
AcDbPolygonMesh(114)              could not be repaired.  It will be Erased.
AcDbPolygonMesh(162)              could not be repaired.  It will be Erased.
Total errors found 11 fixed 11
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 119.1% di un core (14.9% della macchina, 8 core), memoria 374 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2013.dwg`

```text
Valid objects 473    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbSpace (×17)
Failed to read id #… of 10. Error 34 (eWrongObjectType). Ignored (×10)
Reading handle 93 object type AcDbPolyFaceMesh
Error 34 (eWrongObjectType)                       Object discarded (×2)
Failed to read id #… of 7. Error 34 (eWrongObjectType). Ignored (×7)
Reading handle 9F object type AcDbPolyFaceMesh
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.2 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 117.5% di un core (14.7% della macchina, 8 core), memoria 381 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-reti-2013.dwg`

```text
Valid objects 180    Invalid objects 0
Salvaged database from drawing.
AcDbSpace (×17)
Failed to read id #… of 10. Error 34 (eWrongObjectType). Ignored (×10)
Reading handle 93 object type AcDbPolyFaceMesh
Error 34 (eWrongObjectType)                       Object discarded (×2)
Failed to read id #… of 7. Error 34 (eWrongObjectType). Ignored (×7)
Reading handle 9F object type AcDbPolyFaceMesh
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
AcDbPolygonMesh(B6)               could not be repaired.  It will be Erased.
AcDbPolygonMesh(114)              could not be repaired.  It will be Erased.
AcDbPolygonMesh(162)              could not be repaired.  It will be Erased.
Total errors found 12 fixed 12
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.9 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 117.1% di un core (14.6% della macchina, 8 core), memoria 336 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-reti-2018.dwg`

```text
Valid objects 465    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbSpace (×17)
Failed to read id #… of 10. Error 34 (eWrongObjectType). Ignored (×10)
Reading handle 93 object type AcDbPolyFaceMesh
Error 34 (eWrongObjectType)                       Object discarded (×2)
Failed to read id #… of 7. Error 34 (eWrongObjectType). Ignored (×7)
Reading handle 9F object type AcDbPolyFaceMesh
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.2 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 116.8% di un core (14.6% della macchina, 8 core), memoria 378 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2010.dwg`

```text
Valid objects 223    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 14 fixed 14
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.8 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 122.9% di un core (15.4% della macchina, 8 core), memoria 381 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2010.dwg`

```text
Valid objects 229    Invalid objects 0
Salvaged database from drawing.
Reading handle 91 object type AcDbSpline
Error 34 (eWrongObjectType)                       Object discarded
Reading handle 178 object type AcDbSpline
Error 150 (eGeneralModelingFailure)                       Object discarded (×2)
Reading handle 1A8 object type AcDbSpline
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 7 fixed 7
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.3 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 117.1% di un core (14.6% della macchina, 8 core), memoria 378 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2013.dwg`

```text
Valid objects 173    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.1 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Start]' (AfxMDIFrame140u)
  11 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HH_API x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x5, MSCTFIME UI x1, OleDdeWndClass x1

  11 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 579 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2013.dwg`

```text
Valid objects 179    Invalid objects 0
Salvaged database from drawing.
Reading handle 91 object type AcDbSpline
Error 34 (eWrongObjectType)                       Object discarded
Reading handle A5 object type AcDbSpline
Error 150 (eGeneralModelingFailure)                       Object discarded (×6)
Reading handle A6 object type AcDbSpline
Reading handle A7 object type AcDbSpline
Reading handle A8 object type AcDbSpline
Reading handle 178 object type AcDbSpline
Reading handle 1A8 object type AcDbSpline
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 8 fixed 8
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 113.7% di un core (14.2% della macchina, 8 core), memoria 375 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-spline-2018.dwg`

```text
Valid objects 165    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 13 fixed 13
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.2 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [Start]' (AfxMDIFrame140u)
  11 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HH_API x1, HwndWrapper[DefaultDomain;;<guid>] x5, IME x5, MSCTFIME UI x1, OleDdeWndClass x1

  11 s: CPU 107.0% di un core (13.4% della macchina, 8 core), memoria 577 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-spline-2018.dwg`

```text
Valid objects 167    Invalid objects 0
Salvaged database from drawing.
Reading handle 91 object type AcDbSpline
Error 34 (eWrongObjectType)                       Object discarded
Reading handle A5 object type AcDbSpline
Error 150 (eGeneralModelingFailure)                       Object discarded (×6)
Reading handle A6 object type AcDbSpline
Reading handle A7 object type AcDbSpline
Reading handle A8 object type AcDbSpline
Reading handle 178 object type AcDbSpline
Reading handle 1A8 object type AcDbSpline
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 8 fixed 8
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 114.1% di un core (14.3% della macchina, 8 core), memoria 378 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-allineamento-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.9 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x24

  11 s: CPU 114.5% di un core (14.3% della macchina, 8 core), memoria 378 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2010.dwg`

```text
Valid objects 191    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 23 fixed 23
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-stile-tabella-base-2010-scarto.dwg]' (AfxMDIFrame140u)
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x19, AdApplicationButton x3, HwndWrapper[DefaultDomain;;<guid>] x1

  11 s: CPU 112.0% di un core (14.0% della macchina, 8 core), memoria 375 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2010.dwg`

```text
Valid objects 198    Invalid objects 0
Salvaged database from drawing.
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 7 fixed 7
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.6 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [Start]' (AfxMDIFrame140u)
  11 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HH_API x1, HwndWrapper[DefaultDomain;;<guid>] x5, IME x5, MSCTFIME UI x1, OleDdeWndClass x1

  11 s: CPU  99.1% di un core (12.4% della macchina, 8 core), memoria 581 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2013.dwg`

```text
Valid objects 141    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.4 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-stile-tabella-base-2013-scarto.dwg]' (AfxMDIFrame140u)
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x19, AdApplicationButton x3, HwndWrapper[DefaultDomain;;<guid>] x1

  11 s: CPU 115.0% di un core (14.4% della macchina, 8 core), memoria 362 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/libredwg/da-dxf/dwg-stile-tabella-base-2013.dwg`

```text
Valid objects 148    Invalid objects 0
Salvaged database from drawing.
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 8 fixed 8
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 12.4 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  11 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [Start]' (AfxMDIFrame140u)
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  11 s: finestre nascoste:  x18, AdApplicationButton x3

  11 s: CPU 112.5% di un core (14.1% della macchina, 8 core), memoria 377 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-base-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 21.1 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) errore
  13 s: finestre nascoste:  x23

  13 s: CPU 157.4% di un core (19.7% della macchina, 8 core), memoria 339 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-esterni-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 16.5 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  14 s: finestre nascoste:  x23

  14 s: CPU 127.4% di un core (15.9% della macchina, 8 core), memoria 381 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-bordi-interni-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 15.7 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x2, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  14 s: finestre nascoste:  x24

  14 s: CPU 123.9% di un core (15.5% della macchina, 8 core), memoria 379 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-cella-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 15.3 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 124.9% di un core (15.6% della macchina, 8 core), memoria 383 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-direzione-su-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 15 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 126.2% di un core (15.8% della macchina, 8 core), memoria 380 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-formato-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 15.4 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 123.9% di un core (15.5% della macchina, 8 core), memoria 382 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-margini-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 14.5 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x4, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 122.7% di un core (15.3% della macchina, 8 core), memoria 385 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-riempimento-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 14.9 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x4, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x24

  13 s: CPU 118.8% di un core (14.9% della macchina, 8 core), memoria 379 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-intestazione-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.8 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 119.0% di un core (14.9% della macchina, 8 core), memoria 373 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-senza-titolo-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.8 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 119.9% di un core (15.0% della macchina, 8 core), memoria 374 MB, risponde
```

#### `aggiunte-2/scrittura/dwg/acadsharp/da-dxf/dwg-stile-tabella-testo-dati-2018.dwg`

```text
Valid objects 133    Invalid objects 0
Reading handle E object type AcDbDictionaryWithDefault
Error 13 (eUnknownHandle)                       Object discarded
Creating new ACAD_PLOTSTYLENAME dictionary
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
AcDbTableStyle(65)                was repaired.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 22 fixed 22
```

Finestre del processo (quando cambiano), CPU ogni 10 s, fine: AutoCAD uscito da solo dopo 13.6 s, codice d'uscita 0.

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x24

  12 s: CPU 116.9% di un core (14.6% della macchina, 8 core), memoria 374 MB, risponde
```
