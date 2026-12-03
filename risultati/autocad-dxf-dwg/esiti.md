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
- **Recupero dei 23 file che la console non apre** (AutoCAD LT con l'interfaccia, senza mani; sezione in fondo): **21 su 23 recuperati**. `RECOVER` trova e corregge da 7 a 15 errori, poi `AUDIT _N` dà 0 errori su tutti i 21, e il DXF 2018 è scritto. `dwg-non-gestiti` 2010 e 2013: AutoCAD smette di rispondere durante il recupero ed è fermato dopo 300 s, quindi non c'è esito. `dwg-non-gestiti-2018` si recupera in questo giro, ma in un giro precedente si era bloccato allo stesso modo.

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

## Recupero con AutoCAD LT (interfaccia, senza mani)

La console non tenta mai il recupero (passo 4). Qui AutoCAD LT 2026 con l'interfaccia, avviato da riga di comando con uno script, un avvio per file e nessun clic: `acadlt.exe /nologo /t acadiso-Tecnigrafo.dwt /b <script> /language en-US`. Ricetta: `_.RECOVER <dwg>` (con `FILEDIA` a 0, che sul PC di lavoro era già 0), stampa di `DWGNAME`, `_.AUDIT _N`, DXF 2018 a 16 decimali, DWG di scarto, `_.COPYHIST` (la cronologia negli appunti: nessun file di log letto dal profilo), `_.QUIT`. Dati in [`recupero/esiti.json`](recupero/esiti.json), cronologia di ogni file in `recupero/log/`, DXF dopo il recupero in `recupero/dxf/` (ripuliti come sopra e controllati con `dwgscan.py`).

`RECOVER` fa da solo un controllo che **corregge** (non si può dirgli di no): «trovati / corretti» sono suoi. `AUDIT _N` dopo è sul disegno già recuperato.

I 23 file sono quelli che la console non apre. Il giro qui sotto è del 03/12/2026, completo, con lo script finale; prima ci sono stati quattro giri, e nessuno dei loro esiti è qui:

1. Il 02/12 sera il PC era bloccato: senza gli Appunti di Windows lo script si è fermato al primo file, prima di avviare AutoCAD.
2. Il 03/12 mattina il PC si è bloccato da solo durante il giro, al quinto file. Lo script ora tiene acceso lo schermo finché gira.
3. Nel giro dopo, AutoCAD ha smesso di rispondere su `dwg-non-gestiti-2010` e lo script è rimasto in attesa senza arrivare al tempo massimo. Lo script ora non legge le finestre di un AutoCAD che non risponde e lo ferma dopo 300 s.

Il quarto giro, completo, con lo stesso script salvo il controllo degli Appunti, ha dato gli stessi esiti tranne uno: anche **`dwg-non-gestiti-2018`** non rispondeva ed è stato fermato dopo 300 s. In quel giro nel log di questo file era finito un testo copiato negli Appunti da un'altra parte. Ora lo script prende la cronologia solo se contiene il nome del disegno stampato da AutoCAD, e scarta gli Appunti quando ferma AutoCAD. Il giro è stato rifatto da capo: nel giro qui sotto `dwg-non-gestiti-2018` si recupera. Lo stesso file, con la stessa ricetta, una volta si blocca e una volta no.

| File | Recupero riuscito | Database salvato | Errori trovati / corretti dal recupero | AUDIT dopo | DXF | Secondi | Note |
|---|---|---|---|---:|---|---:|---|
| `dxf-dwg/dwg/segnaposto/dwg-acis-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-acis-2010.dxf) | 15.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-entita-base-2010.dxf) | 13.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2010.dwg` | sì | sì | 14 / 14 | 0 | — | 21.1 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto; DXF 2018 scritto, non nel repository (15 MB), come nel passo 4 |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-layout-2010.dxf) | 15.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2010.dwg` | no | ? | — | — | — | 302.7 | cronologia non copiata (lo script non è arrivato a COPYHIST); AutoCAD fermato dopo 300 s; finestra aperta: AutoCAD non risponde: finestre non lette |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2013.dwg` | no | ? | — | — | — | 304.2 | cronologia non copiata (lo script non è arrivato a COPYHIST); AutoCAD fermato dopo 300 s; finestra aperta: AutoCAD non risponde: finestre non lette |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2018.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-non-gestiti-2018.dxf) | 22.6 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2010.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/segnaposto/dwg-quote-2010.dxf) | 15.1 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-quote-z-2010.dxf) | 12.7 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-retini-2010.dxf) | 14.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-simbolo-2010.dxf) | 14 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-simbolo-contatto-2010.dxf) | 11.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2010.dwg` | sì | sì | 15 / 15 | 0 | [dxf](recupero/dxf/segnaposto/dwg-solid-2010.dxf) | 12.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-specchiati-2010.dxf) | 12.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-testi-2010.dxf) | 14.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-vuoto-2010.dxf) | 11.4 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-xref-2010.dxf) | 14 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/segnaposto/dwg-xref-parte-2010.dxf) | 11.6 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/polilinee/acadsharp/da-dxf/dwg-polilinee-2010.dxf) | 11.8 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2010.dwg` | sì | sì | 7 / 7 | 0 | [dxf](recupero/dxf/polilinee/libredwg/da-dxf/dwg-polilinee-2010.dxf) | 14 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2013.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/polilinee/acadsharp/da-dxf/dwg-polilinee-2013.dxf) | 11.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2013.dwg` | sì | sì | 8 / 8 | 0 | [dxf](recupero/dxf/polilinee/libredwg/da-dxf/dwg-polilinee-2013.dxf) | 12.2 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2018.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/polilinee/acadsharp/da-dxf/dwg-polilinee-2018.dxf) | 12.3 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |

### Messaggi del recupero

#### `dxf-dwg/dwg/segnaposto/dwg-acis-2010.dwg`

```text
Valid objects 204    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
Loading Modeler DLLs.
Modeling Operation Error: (×11)
Error Code Number is 58000 (×11)
Reading handle 8F object type AcDbRegion
Error 300 (eCannotRestoreFromAcisFile)                       Object discarded (×11)
Reading handle 91 object type AcDbRegion
Reading handle 93 object type AcDbRegion
Reading handle 98 object type AcDb3dSolid
Reading handle 9C object type AcDb3dSolid
Reading handle A0 object type AcDb3dSolid
Reading handle A4 object type AcDb3dSolid
Reading handle A9 object type AcDb3dSolid
Reading handle AE object type AcDb3dSolid
Reading handle B2 object type AcDb3dSolid
Reading handle BA object type AcDb3dSolid
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 14 fixed 14
```

#### `dxf-dwg/dwg/segnaposto/dwg-entita-base-2010.dwg`

```text
Valid objects 207    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-grande-2010.dwg`

```text
Valid objects 100189 Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-layout-2010.dwg`

```text
Valid objects 233    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Regenerating layout.
Total errors found 14 fixed 14
```

#### `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2010.dwg`

```text
(nessun messaggio)
```

#### `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2013.dwg`

```text
(nessun messaggio)
```

#### `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2018.dwg`

```text
Valid objects 197    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle B7 object type AcDbTable
Error 34 (eWrongObjectType)                       Object discarded
AcDbTableStyle(65)                was repaired.
Total errors found 14 fixed 14
```

#### `dxf-dwg/dwg/segnaposto/dwg-quote-2010.dwg`

```text
Valid objects 578    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
Total errors found 13 fixed 13
```

#### `dxf-dwg/dwg/segnaposto/dwg-quote-z-2010.dwg`

```text
Valid objects 203    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-retini-2010.dwg`

```text
Valid objects 222    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-simbolo-2010.dwg`

```text
Valid objects 224    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2010.dwg`

```text
Valid objects 202    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-solid-2010.dwg`

```text
Valid objects 202    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Reading handle 98 object type AcDbUCSTableRecord
Error 34 (eWrongObjectType)                       Object discarded
Replacing UCS table record at index 0.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 15 fixed 15
```

#### `dxf-dwg/dwg/segnaposto/dwg-specchiati-2010.dwg`

```text
Valid objects 209    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-testi-2010.dwg`

```text
Valid objects 228    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-vuoto-2010.dwg`

```text
Valid objects 189    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `dxf-dwg/dwg/segnaposto/dwg-xref-2010.dwg`

```text
Valid objects 209    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle 34 object type AcDbVisualStyle
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbTableStyle(65)                was repaired.
AcDbDictionary(29)            Dim ePermanentlyErased    Delete Entry
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg
"dwg-xref-parte-2018.dwg" cannot be found.
Resolve Xref "dwg-xref-parte-2013": dwg-xref-parte-2013.dwg
"dwg-xref-parte-2013.dwg" cannot be found.
Total errors found 14 fixed 14
```

#### `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2010.dwg`

```text
Valid objects 202    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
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

#### `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2010.dwg`

```text
Valid objects 365    Invalid objects 0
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

#### `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2010.dwg`

```text
Valid objects 371    Invalid objects 0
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

#### `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2013.dwg`

```text
Valid objects 315    Invalid objects 0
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

#### `aggiunte/scrittura/dwg/libredwg/da-dxf/dwg-polilinee-2013.dwg`

```text
Valid objects 321    Invalid objects 0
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

#### `aggiunte/scrittura/dwg/acadsharp/da-dxf/dwg-polilinee-2018.dwg`

```text
Valid objects 307    Invalid objects 0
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
