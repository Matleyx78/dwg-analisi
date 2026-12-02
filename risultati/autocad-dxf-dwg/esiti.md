# Seduta con AutoCAD: DXF → DWG con il segnaposto, e polilinee riscritte

Seduta con AutoCAD del 2026-12-02 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), voce 1 di [`docs/da-fare.md`](../../docs/da-fare.md). Stessa postazione, stesso script e stessi criteri del passo 4 ([`autocad/`](../autocad/esiti.md)) e del secondo giro ([`autocad-esperimenti/`](../autocad-esperimenti/esiti.md)). Dati per file in [`esiti.json`](esiti.json).

- **Segnaposto** (48 DWG, variante `segnaposto`): [`dxf-dwg/elenco.json`](../dxf-dwg/elenco.json), scritti da ACadSharp dal DXF gemello con il segnaposto di `ACAD_PLOTSTYLENAME` ridato. SHA-256 controllato prima di aprire ogni file. Per `dwg-grande` solo l'esito, non il DXF.
- **Polilinee riscritte** (12 DWG, variante `polilinee-riscritte`): [`aggiunte/scrittura/elenco.json`](../aggiunte/scrittura/elenco.json), ACadSharp e LibreDWG, da DWG e da DXF. SHA-256 controllato.
- **Originali** (3 DWG, variante `originale`, per controllo): `dwg/dwg-polilinee-2010.dwg`, `-2013`, `-2018` di dxf-test-file al commit `ecc948b`, SHA-256 controllato contro il report del pacchetto.

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. La lettura degli esiti è della chat, nel documento di analisi.
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`.

## In breve

Gli esiti, senza interpretarli: la lettura la fa la chat in [`docs/analisi.md`](../../docs/analisi.md).

- **Originali `dwg-polilinee`** (controllo): **3 su 3 superati**, `AUDIT` completo con 0 errori.
- **Segnaposto, 2010:** **0 su 16 aperti**. Tutti danno `ErrorStatus=53`: 14 dopo «Regenerating model.», `dwg-non-gestiti` e `dwg-xref` prima. `dwg-acis` scrive anche «Modeling Operation Error: Error Code Number is 58000».
- **Segnaposto, 2013 e 2018:** **15 su 16 aperti** in ognuna delle due versioni. Non si apre solo `dwg-non-gestiti` (`ErrorStatus=53`, prima di «Regenerating model.»). Tutti i 30 file aperti hanno `AUDIT` completo con **18 errori, 0 corretti**. Le sole righe d'errore sono `AcDbTableStyle(65) was not repaired.`, una nel *Pass 1* e una nel *Pass 2*: le altre 16 il log non le mostra. Nessuno è superato. I DXF 2018 sono in `dxf/segnaposto/`; per `dwg-grande` c'è solo l'esito.
- **Polilinee riscritte, da DWG:** **6 su 6 superati** (ACadSharp e LibreDWG, in 2010, 2013 e 2018), `AUDIT` completo con 0 errori.
- **Polilinee riscritte, da DXF:**
  - ACadSharp: **0 su 3 aperti**.
  - LibreDWG 2010 e 2013: non aperti.
  - Tutti e cinque danno `ErrorStatus=53` prima di «Regenerating model.».
  - LibreDWG 2018 si apre. `AUDIT` si ferma dopo *Auditing Tables*, con 4 errori nelle variabili d'intestazione `UXAREA`, `UXDWG`, `UXLENI` e `UXLENO`. Il DXF è scritto in un secondo giro, senza `AUDIT`.
- **Recupero dei 23 file che la console non apre:** **non fatto**: vedi la sezione in fondo.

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
| `originale` | 2010 | 1 | 1 | dwg-polilinee: 0 |
| `originale` | 2013 | 1 | 1 | dwg-polilinee: 0 |
| `originale` | 2018 | 1 | 1 | dwg-polilinee: 0 |
| `segnaposto` | 2010 | 16 | 0 | dwg-acis: non aperto; dwg-entita-base: non aperto; dwg-grande: non aperto; dwg-layout: non aperto; dwg-non-gestiti: non aperto; dwg-quote: non aperto; dwg-quote-z: non aperto; dwg-retini: non aperto; dwg-simbolo: non aperto; dwg-simbolo-contatto: non aperto; dwg-solid: non aperto; dwg-specchiati: non aperto; dwg-testi: non aperto; dwg-vuoto: non aperto; dwg-xref: non aperto; dwg-xref-parte: non aperto |
| `segnaposto` | 2013 | 16 | 15 | dwg-acis: 18; dwg-entita-base: 18; dwg-grande: 18; dwg-layout: 18; dwg-non-gestiti: non aperto; dwg-quote: 18; dwg-quote-z: 18; dwg-retini: 18; dwg-simbolo: 18; dwg-simbolo-contatto: 18; dwg-solid: 18; dwg-specchiati: 18; dwg-testi: 18; dwg-vuoto: 18; dwg-xref: 18; dwg-xref-parte: 18 |
| `segnaposto` | 2018 | 16 | 15 | dwg-acis: 18; dwg-entita-base: 18; dwg-grande: 18; dwg-layout: 18; dwg-non-gestiti: non aperto; dwg-quote: 18; dwg-quote-z: 18; dwg-retini: 18; dwg-simbolo: 18; dwg-simbolo-contatto: 18; dwg-solid: 18; dwg-specchiati: 18; dwg-testi: 18; dwg-vuoto: 18; dwg-xref: 18; dwg-xref-parte: 18 |
| `polilinee-riscritte` | 2010 | 4 | 2 | dwg-polilinee: 0; dwg-polilinee: non aperto; dwg-polilinee: 0; dwg-polilinee: non aperto |
| `polilinee-riscritte` | 2013 | 4 | 2 | dwg-polilinee: 0; dwg-polilinee: non aperto; dwg-polilinee: 0; dwg-polilinee: non aperto |
| `polilinee-riscritte` | 2018 | 4 | 3 | dwg-polilinee: 0; dwg-polilinee: non aperto; dwg-polilinee: 0; dwg-polilinee: 4 (AUDIT interrotto) |

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| autocad | originale | 3 | 3 | 0 | 3 | 3 | 3 | 3 |
| acadsharp | da-dxf | 51 | 30 | 0 | 30 | 0 | 30 | 0 |
| acadsharp | da-dwg | 3 | 3 | 0 | 3 | 3 | 3 | 3 |
| libredwg | da-dwg | 3 | 3 | 0 | 3 | 3 | 3 | 3 |
| libredwg | da-dxf | 3 | 1 | 0 | 0 | 0 | 1 | 0 |
| **totale** | | 63 | 40 | 0 | 39 | 9 | 40 | 9 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `dxf-test-file:dwg/dwg-polilinee-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-2010.dxf) | 2.8 | superato |  |
| `dxf-test-file:dwg/dwg-polilinee-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-2013.dxf) | 1.5 | superato |  |
| `dxf-test-file:dwg/dwg-polilinee-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-polilinee-2018.dxf) | 1.7 | superato |  |
| `dxf-dwg/dwg/segnaposto/dwg-acis-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53; Modeling Operation Error:; Error Code Number is 58000 |
| `dxf-dwg/dwg/segnaposto/dwg-acis-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-acis-2013.dxf) | 2.1 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-acis-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-acis-2018.dxf) | 2.4 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2010.dwg` | no | ? | — | — | 3.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-entita-base-2013.dxf) | 2 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-entita-base-2018.dxf) | 2.3 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2013.dwg` | sì | no | 18 | — | 4 | **non superato** | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2018.dwg` | sì | no | 18 | — | 4.1 | **non superato** | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-layout-2013.dxf) | 1.6 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-layout-2018.dxf) | 2.1 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2010.dwg` | no | ? | — | — | 3.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2013.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2018.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-quote-2013.dxf) | 2.1 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-quote-2018.dxf) | 2.1 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2010.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-quote-z-2013.dxf) | 1.7 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-quote-z-2018.dxf) | 1.8 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-retini-2013.dxf) | 1.6 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-retini-2018.dxf) | 1.9 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2010.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-simbolo-2013.dxf) | 1.5 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-simbolo-2018.dxf) | 1.9 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-simbolo-contatto-2013.dxf) | 1.5 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-simbolo-contatto-2018.dxf) | 1.7 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-solid-2013.dxf) | 1.4 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-solid-2018.dxf) | 1.7 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-specchiati-2013.dxf) | 1.5 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-specchiati-2018.dxf) | 1.8 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-testi-2013.dxf) | 2.2 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-testi-2018.dxf) | 2.1 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-vuoto-2013.dxf) | 1.6 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-vuoto-2018.dxf) | 1.9 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-xref-2013.dxf) | 1.5 | **non superato** | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\dxf-dwg\in\segnaposto\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference fil... |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-xref-2018.dxf) | 1.8 | **non superato** | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\dxf-dwg\in\segnaposto\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference fil... |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2010.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2013.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-xref-parte-2013.dxf) | 1.5 | **non superato** |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2018.dwg` | sì | no | 18 | [dxf](dxf/segnaposto/dwg-xref-parte-2018.dxf) | 1.8 | **non superato** |  |
| `aggiunte/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-2010.dwg` | sì | no | 0 | [dxf](dxf/polilinee/acadsharp/da-dwg/dwg-polilinee-2010.dxf) | 1.9 | superato |  |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-2010.dwg` | sì | no | 0 | [dxf](dxf/polilinee/libredwg/da-dwg/dwg-polilinee-2010.dxf) | 1.6 | superato |  |
| `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-2013.dwg` | sì | no | 0 | [dxf](dxf/polilinee/acadsharp/da-dwg/dwg-polilinee-2013.dxf) | 1.5 | superato |  |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2013.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-2013.dwg` | sì | no | 0 | [dxf](dxf/polilinee/libredwg/da-dwg/dwg-polilinee-2013.dxf) | 1.5 | superato |  |
| `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2013.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte/scrittura/dwg/acadsharp/da-dwg/dwg-polilinee-2018.dwg` | sì | no | 0 | [dxf](dxf/polilinee/acadsharp/da-dwg/dwg-polilinee-2018.dxf) | 1.5 | superato |  |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2018.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `aggiunte/scrittura/dwg/libredwg/da-dwg/dwg-polilinee-2018.dwg` | sì | no | 0 | [dxf](dxf/polilinee/libredwg/da-dwg/dwg-polilinee-2018.dxf) | 1.5 | superato |  |
| `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2018.dwg` | sì | no | 4 | [dxf](dxf/polilinee/libredwg/da-dxf/dwg-polilinee-2018.dxf) | 3.4 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |

## Righe degli errori di AUDIT

### `dxf-dwg/dwg/segnaposto/dwg-acis-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-acis-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-entita-base-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-entita-base-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-grande-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-grande-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-layout-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-layout-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-quote-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-quote-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-quote-z-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-quote-z-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-retini-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-retini-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-simbolo-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-simbolo-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-solid-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-solid-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-specchiati-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-specchiati-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-testi-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-testi-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-vuoto-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-vuoto-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-xref-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-xref-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2013.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2018.dwg`

```text
AcDbTableStyle(65)                was not repaired.
AcDbTableStyle(65)                was not repaired.
```

### `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

## Recupero con AutoCAD LT (interfaccia, senza mani): non fatto

La voce 1 di [`docs/da-fare.md`](../../docs/da-fare.md) chiede, per i file che la console non apre, il recupero senza mani del secondo giro ([`autocad-esperimenti/`](../autocad-esperimenti/esiti.md#recupero-con-autocad-lt-interfaccia-senza-mani)). Qui sono **23 file**:

- i 16 col segnaposto del 2010;
- `dwg-non-gestiti` col segnaposto, 2013 e 2018;
- delle polilinee riscritte da DXF, ACadSharp 2010, 2013 e 2018 e LibreDWG 2010 e 2013.

**Non è stato fatto.** Lo script prende la cronologia dei comandi da `_.COPYHIST` negli Appunti di Windows, così non legge nessun file di log dal profilo. Il 02/12 sera il PC di lavoro era bloccato, e la prima scrittura negli Appunti è fallita al primo file («Operazione richiesta sugli Appunti non riuscita»). Con la sessione di Windows bloccata gli Appunti non sono disponibili. AutoCAD LT non è stato avviato e non ci sono esiti del recupero: va rifatto con il PC sbloccato, con lo stesso script e la stessa ricetta del secondo giro.
