# Passo 5: esiti del secondo giro con AutoCAD (varianti)

Secondo giro con AutoCAD del 2026-12-02 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082): le 39 varianti dei DWG scritti da ACadSharp ([`esperimenti/elenco.md`](../esperimenti/elenco.md), che cosa cambia ogni variante e che cosa ci si aspetta), per le ipotesi di [`docs/analisi.md`](../../docs/analisi.md) § 4.3. Stessa postazione, stesso script e stessi criteri del passo 4 ([`autocad/`](../autocad/esiti.md)). Dati per file in [`esiti.json`](esiti.json).

- **Varianti:** `risultati/esperimenti/elenco.json`, SHA-256 controllato prima di aprire ogni file. Scrittore ACadSharp; fonte `da-dwg`, tranne `dxf-classi-originali` (`da-dxf`).

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. Il confronto dei DXF si fa nel passo 5 (CI).
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`.

## In breve

Esiti, senza interpretazione (la lettura è del passo 6). Le attese sono quelle di [`esperimenti/elenco.md`](../esperimenti/elenco.md).

- **`classi-zero`** (ACadSharp da DWG, tutte le classi a versione 0): **12 su 12 aperti**, `AUDIT` completo, 0 errori, in 2010, 2013 e 2018 per i quattro disegni. Le classi a 0 da sole non fanno rifiutare il file.
- **`dxf-classi-originali`** (ACadSharp da DXF, versioni delle classi dell'originale): **0 su 12 aperti**, tutti `ErrorStatus=53` prima di «Regenerating model.», come i file da DXF del passo 4. Con le versioni giuste il file resta rifiutato.
- **`dwg-blocchi`** (ACadSharp da DWG): si apre **solo `blocchi-senza-minsert`**, in 2010, 2013 e 2018, `AUDIT` completo con 0 errori. Il controllo `blocchi-nessuna` e le varianti senza attributi su più righe, senza `ATTRIB` e senza inserimenti annidati non si aprono (`ErrorStatus=53`; nel 2018 dopo «Regenerating model.», nel 2010 e 2013 prima, come nel passo 4). In 2010 e 2013 `blocchi-senza-attributi-multiriga` è uguale al controllo (in quelle versioni non ci sono attributi su più righe, `Tolti` vuoto in `elenco.md`).
- Nessun file aperto ha errori di `AUDIT`, quindi non c'è la sezione con le righe degli errori; nessun recupero nei log della console.
- **Recupero** dei sei file del passo 4 con AutoCAD LT avviato da riga di comando con uno script (sezione in fondo): **6 su 6 recuperati senza mani**, poi `AUDIT _N` con 0 errori e DXF 2018 scritto.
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
| `classi-zero` | 2010 | 4 | 4 | dwg-vuoto: 0; dwg-entita-base: 0; dwg-testi: 0; dwg-quote: 0 |
| `dxf-classi-originali` | 2010 | 4 | 0 | dwg-vuoto: non aperto; dwg-entita-base: non aperto; dwg-testi: non aperto; dwg-quote: non aperto |
| `classi-zero` | 2013 | 4 | 4 | dwg-vuoto: 0; dwg-entita-base: 0; dwg-testi: 0; dwg-quote: 0 |
| `dxf-classi-originali` | 2013 | 4 | 0 | dwg-vuoto: non aperto; dwg-entita-base: non aperto; dwg-testi: non aperto; dwg-quote: non aperto |
| `classi-zero` | 2018 | 4 | 4 | dwg-vuoto: 0; dwg-entita-base: 0; dwg-testi: 0; dwg-quote: 0 |
| `dxf-classi-originali` | 2018 | 4 | 0 | dwg-vuoto: non aperto; dwg-entita-base: non aperto; dwg-testi: non aperto; dwg-quote: non aperto |
| `blocchi-nessuna` | 2010 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-minsert` | 2010 | 1 | 1 | dwg-blocchi: 0 |
| `blocchi-senza-attributi-multiriga` | 2010 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-attributi` | 2010 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-annidati` | 2010 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-nessuna` | 2013 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-minsert` | 2013 | 1 | 1 | dwg-blocchi: 0 |
| `blocchi-senza-attributi-multiriga` | 2013 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-attributi` | 2013 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-annidati` | 2013 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-nessuna` | 2018 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-minsert` | 2018 | 1 | 1 | dwg-blocchi: 0 |
| `blocchi-senza-attributi-multiriga` | 2018 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-attributi` | 2018 | 1 | 0 | dwg-blocchi: non aperto |
| `blocchi-senza-annidati` | 2018 | 1 | 0 | dwg-blocchi: non aperto |

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| acadsharp | da-dwg | 27 | 15 | 0 | 15 | 15 | 15 | 15 |
| acadsharp | da-dxf | 12 | 0 | 0 | 0 | 0 | 0 | 0 |
| **totale** | | 39 | 15 | 0 | 15 | 15 | 15 | 15 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `esperimenti/dwg/classi-zero/dwg-vuoto-2010.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-vuoto-2010.dxf) | 2.2 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2010.dwg` | no | ? | — | — | 3.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-vuoto-2013.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-vuoto-2013.dxf) | 1.9 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2013.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-vuoto-2018.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-vuoto-2018.dxf) | 2.2 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2018.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2010.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-entita-base-2010.dxf) | 2.8 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2013.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-entita-base-2013.dxf) | 2.7 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2013.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2018.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-entita-base-2018.dxf) | 2.3 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2018.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-testi-2010.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-testi-2010.dxf) | 3.1 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-testi-2013.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-testi-2013.dxf) | 2.9 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2013.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-testi-2018.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-testi-2018.dxf) | 2.6 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2018.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-quote-2010.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-quote-2010.dxf) | 2.8 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-quote-2013.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-quote-2013.dxf) | 2.9 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2013.dwg` | no | ? | — | — | 5.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/classi-zero/dwg-quote-2018.dwg` | sì | no | 0 | [dxf](dxf/classi-zero/dwg-quote-2018.dxf) | 3 | superato |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2018.dwg` | no | ? | — | — | 3.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2010.dwg` | no | ? | — | — | 3.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2010.dwg` | sì | no | 0 | [dxf](dxf/blocchi-senza-minsert/dwg-blocchi-2010.dxf) | 2.5 | superato |  |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2010.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2010.dwg` | no | ? | — | — | 3.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2010.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2013.dwg` | sì | no | 0 | [dxf](dxf/blocchi-senza-minsert/dwg-blocchi-2013.dxf) | 2.2 | superato |  |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2018.dwg` | sì | no | 0 | [dxf](dxf/blocchi-senza-minsert/dwg-blocchi-2018.dxf) | 1.9 | superato |  |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2018.dwg` | no | ? | — | — | 3.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |

## Recupero con AutoCAD LT (interfaccia, senza mani)

La console non tenta mai il recupero (passo 4). Qui AutoCAD LT 2026 con l'interfaccia, avviato da riga di comando con uno script, un avvio per file e nessun clic: `acadlt.exe /nologo /t acadiso-Tecnigrafo.dwt /b <script> /language en-US`. Ricetta: `_.RECOVER <dwg>` (con `FILEDIA` a 0, che sul PC di lavoro era già 0), stampa di `DWGNAME`, `_.AUDIT _N`, DXF 2018 a 16 decimali, DWG di scarto, `_.COPYHIST` (la cronologia negli appunti: nessun file di log letto dal profilo), `_.QUIT`. Dati in [`recupero/esiti.json`](recupero/esiti.json), cronologia di ogni file in `recupero/log/`, DXF dopo il recupero in `recupero/dxf/` (ripuliti come sopra e controllati con `dwgscan.py`).

`RECOVER` fa da solo un controllo che **corregge** (non si può dirgli di no): «trovati / corretti» sono suoi. `AUDIT _N` dopo è sul disegno già recuperato.

| File | Recupero riuscito | Database salvato | Errori trovati / corretti dal recupero | AUDIT dopo | DXF | Secondi | Note |
|---|---|---|---|---:|---|---:|---|
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2018.dwg` | sì | sì | 13 / 13 | 0 | [dxf](recupero/dxf/acadsharp/da-dxf/dwg-vuoto-2018.dxf) | 28 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2010.dwg` | sì | sì | 14 / 14 | 0 | [dxf](recupero/dxf/acadsharp/da-dxf/dwg-vuoto-2010.dxf) | 15.6 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `scrittura/dwg/acadsharp/da-dwg/dwg-blocchi-2018.dwg` | sì | sì | 5 / 5 | 0 | [dxf](recupero/dxf/acadsharp/da-dwg/dwg-blocchi-2018.dxf) | 14 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2010.dwg` | sì | sì | 7 / 7 | 0 | [dxf](recupero/dxf/libredwg/da-dxf/dwg-vuoto-2010.dxf) | 15.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `scrittura/dwg/libredwg/da-dxf/dwg-blocchi-2018.dwg` | sì | sì | 11 / 11 | 0 | [dxf](recupero/dxf/libredwg/da-dxf/dwg-blocchi-2018.dxf) | 15.2 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `scrittura/dwg/libredwg/da-dwg/dwg-grande-2018.dwg` | sì | sì | 1 / 1 | 0 | — | 24.3 | DXF 2018 scritto (14.6 MB, 100000 LINE), non nel repository come nel passo 4; cronologia troncata da COPYHIST (solo le ultime righe, CMDHISTLINES): manca l'inizio dei messaggi del recupero, il totale c'è; DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |

### Messaggi del recupero

#### `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2018.dwg`

```text
Valid objects 130    Invalid objects 0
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

#### `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2010.dwg`

```text
Valid objects 188    Invalid objects 0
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

#### `scrittura/dwg/acadsharp/da-dwg/dwg-blocchi-2018.dwg`

```text
Valid objects 206    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
Reading handle DE object type AcDbMInsertBlock
Error 67 (eDwgObjectImproperlyRead)                       Object discarded
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 5 fixed 5
```

#### `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2010.dwg`

```text
Valid objects 194    Invalid objects 0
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

#### `scrittura/dwg/libredwg/da-dxf/dwg-blocchi-2018.dwg`

```text
Valid objects 208    Invalid objects 0
Salvaged database from drawing.
Reading handle C9 object type AcDbAttributeDefinition
Error 34 (eWrongObjectType)                       Object discarded (×5)
Reading handle CA object type AcDbAttributeDefinition
Error 434 (eUnsupportedFileFormat)                       Object discarded
AcDbSpace (×12)
Failed to read id #… of 6. Error 34 (eWrongObjectType). Ignored (×12)
Reading handle DF object type AcDbBlockReference
Reading handle E1 object type AcDbAttribute
Reading handle E7 object type AcDbBlockReference
Reading handle E9 object type AcDbAttribute
UXAREA      0.00                 0.00                    1.00
UXDWG       0.00                 0.00                   4.121486E+011
UXLENI      0.00                 0.00                    1.00
UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
AcDbViewportTable(8)    Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
DIMTXT       0.0000               invalid               0.1800
DIMALTF      0.0000               invalid               25.4000
Regapp ID Missing or bad ID: $AUDIT_BAD_APPID1   Replaced Record.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Invalid BlockReference id (×2)
AcDbBlockTableRecord: "BK-ATTRIBUTI"
Total errors found 11 fixed 11
```

#### `scrittura/dwg/libredwg/da-dwg/dwg-grande-2018.dwg`

```text
Failed to read id #… of 100000. Error 34 (eWrongObjectType). Ignored (×146)
AcDbSpace (×145)
Reading handle 70 object type AcDbBlockTableRecord
Error 34 (eWrongObjectType)                       Object discarded
Salvaged database from drawing.
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 1 fixed 1
```

### Che cosa manca dopo il recupero

Oggetti per tipo nel DXF 2018 dopo il recupero contro il DXF 2018 dell'originale del passo 4 ([`autocad/dxf/originali/`](../autocad/dxf/originali/)), solo i tipi che cambiano (sezioni `ENTITIES`, `BLOCKS`, `OBJECTS`). Nel DXF il `MINSERT` è un `INSERT` con righe e colonne.

| File | Tipo | Originale | Dopo il recupero |
|---|---|---:|---:|
| `acadsharp/da-dxf/dwg-vuoto-2018` | `OBJECTS/DICTIONARY` | 20 | 22 |
| `acadsharp/da-dxf/dwg-vuoto-2010` | `OBJECTS/DICTIONARY` | 21 | 22 |
| `acadsharp/da-dwg/dwg-blocchi-2018` | `ENTITIES/INSERT` | 13 | 12 (il `MINSERT`, handle DE, scartato dal recupero) |
| `acadsharp/da-dwg/dwg-blocchi-2018` | `OBJECTS/DICTIONARY` | 20 | 22 |
| `libredwg/da-dxf/dwg-vuoto-2010` | `OBJECTS/DICTIONARY` | 21 | 20 |
| `libredwg/da-dxf/dwg-blocchi-2018` | `ENTITIES/INSERT` | 13 | 11 |
| `libredwg/da-dxf/dwg-blocchi-2018` | `ENTITIES/ATTRIB` | 12 | 0 |
| `libredwg/da-dxf/dwg-blocchi-2018` | `ENTITIES/SEQEND` | 2 | 0 |
| `libredwg/da-dxf/dwg-blocchi-2018` | `BLOCKS/ATTDEF` | 7 | 5 |

`dwg-grande` non ha il DXF dell'originale nel repository (15 MB): dopo il recupero il DXF 2018 (14.6 MB, non nel repository come nel passo 4) ha **100 000 `LINE`**, come il disegno di partenza. Il recupero segnala ogni elemento della lista delle entità del modello («Failed to read id #… of 100000. Error 34 (eWrongObjectType). Ignored»), scarta il record del blocco (handle 70) e salva il database con tutte le linee; per questo la cronologia è troncata (`COPYHIST` porta solo le ultime righe, `CMDHISTLINES` non è stato cambiato).

Il giro è stato fatto due volte con lo stesso script: stessi recuperi, stessi errori trovati e corretti, stessi `AUDIT`.