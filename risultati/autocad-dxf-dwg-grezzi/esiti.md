# Seduta con AutoCAD: DXF → DWG senza i grezzi

Seduta con AutoCAD del 2026-12-03 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), voce 4 di [`docs/da-fare.md`](../../docs/da-fare.md). Stessa postazione, stesso script e stessi criteri delle voci 1 e 3 ([`autocad-dxf-dwg/`](../autocad-dxf-dwg/esiti.md), [`autocad-dxf-dwg-stili/`](../autocad-dxf-dwg-stili/esiti.md)). Dati per file in [`esiti.json`](esiti.json).

- **Senza grezzi** (6 DWG, variante `senza-grezzi`, `dwg-acis` e `dwg-non-gestiti`): [`dxf-dwg/elenco.json`](../dxf-dwg/elenco.json), scritti da ACadSharp come la variante `stili`, senza le entità che Tecnigrafo lascerebbe grezze e ometterebbe dal DXF (`ACAD_TABLE`, `3DSOLID`, `REGION`, `BODY`), tolte anche dai gruppi e dagli ordini di disegno (§ 8.4 di [`analisi.md`](../../docs/analisi.md)). SHA-256 controllato prima di aprire ogni file.
- **Senza annotazioni** (3 DWG, variante `senza-annotazioni`, solo `dwg-non-gestiti`): stesso elenco, in più senza `LEADER`, `MULTILEADER`, `MLINE` e `WIPEOUT`. SHA-256 controllato. I 3 `dwg-acis` di questa variante non si aprono, come dice la voce 4: hanno la stessa lunghezza di quelli di `senza-grezzi` e SHA-256 diversi (13, 14 e 13 byte diversi in 2010, 2013 e 2018).

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. La lettura degli esiti è della chat, nel documento di analisi.
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`.

## In breve

Gli esiti, senza interpretarli: la lettura la fa la chat in [`docs/analisi.md`](../../docs/analisi.md).

- **Aperti dalla console:** tutti e 9, in 2,2-3,7 s, con `AUDIT` completo (fino a «Auditing Blocks») e DXF 2018 scritto. Nessuna riga `ErrorStatus=`, nessun messaggio di recupero.
- **`senza-grezzi`, `dwg-acis` 2010, 2013 e 2018:** superati, `AUDIT` 0. Nella voce 3 ([`autocad-dxf-dwg-stili/`](../autocad-dxf-dwg-stili/esiti.md)), variante `stili`, il 2010 non si apriva (`ErrorStatus=53`), il 2013 e il 2018 erano superati.
- **`senza-grezzi`, `dwg-non-gestiti` 2010, 2013 e 2018:** aperti, **non superati**: `AUDIT` trova 2 errori e ne corregge 0 (`AUDIT _N`), gli stessi nelle tre versioni, uno nel passo 1 e uno nel passo 2 delle entità: `AcDbLeader(93) annotation id Bad mtext id Disable annotation`, «was not repaired». Nella voce 3, variante `stili`, la console non li apriva (`ErrorStatus=53`); il recupero si bloccava nel 2010 e nel 2013, e nel 2018 una volta si bloccava e due volte si recuperava (diagnosi).
- **`senza-annotazioni`, `dwg-non-gestiti` 2010, 2013 e 2018:** superati, `AUDIT` 0.
- **In tutto:** **6 su 9 superati**.
- **Recupero:** non fatto, perché la console ha aperto tutti i file (la voce 4 lo chiede solo per i file che la console non apre). Quindi niente sorveglianza (finestre, CPU), niente `PROXYNOTICE`/`CMDDIA` e niente cartella `recupero/`.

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
| `senza-grezzi` | 2010 | 2 | 2 | dwg-acis: 0; dwg-non-gestiti: 2 |
| `senza-grezzi` | 2013 | 2 | 2 | dwg-acis: 0; dwg-non-gestiti: 2 |
| `senza-grezzi` | 2018 | 2 | 2 | dwg-acis: 0; dwg-non-gestiti: 2 |
| `senza-annotazioni` | 2010 | 1 | 1 | dwg-non-gestiti: 0 |
| `senza-annotazioni` | 2013 | 1 | 1 | dwg-non-gestiti: 0 |
| `senza-annotazioni` | 2018 | 1 | 1 | dwg-non-gestiti: 0 |

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| acadsharp | da-dxf | 9 | 9 | 0 | 9 | 6 | 9 | 6 |
| **totale** | | 9 | 9 | 0 | 9 | 6 | 9 | 6 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `dxf-dwg/dwg/senza-grezzi/dwg-acis-2010.dwg` | sì | no | 0 | [dxf](dxf/senza-grezzi/dwg-acis-2010.dxf) | 3.4 | superato |  |
| `dxf-dwg/dwg/senza-grezzi/dwg-acis-2013.dwg` | sì | no | 0 | [dxf](dxf/senza-grezzi/dwg-acis-2013.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/senza-grezzi/dwg-acis-2018.dwg` | sì | no | 0 | [dxf](dxf/senza-grezzi/dwg-acis-2018.dxf) | 2.8 | superato |  |
| `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2010.dwg` | sì | no | 2 | [dxf](dxf/senza-grezzi/dwg-non-gestiti-2010.dxf) | 3.6 | **non superato** |  |
| `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2013.dwg` | sì | no | 2 | [dxf](dxf/senza-grezzi/dwg-non-gestiti-2013.dxf) | 3.2 | **non superato** |  |
| `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2018.dwg` | sì | no | 2 | [dxf](dxf/senza-grezzi/dwg-non-gestiti-2018.dxf) | 3.7 | **non superato** |  |
| `dxf-dwg/dwg/senza-annotazioni/dwg-non-gestiti-2010.dwg` | sì | no | 0 | [dxf](dxf/senza-annotazioni/dwg-non-gestiti-2010.dxf) | 2.8 | superato |  |
| `dxf-dwg/dwg/senza-annotazioni/dwg-non-gestiti-2013.dwg` | sì | no | 0 | [dxf](dxf/senza-annotazioni/dwg-non-gestiti-2013.dxf) | 2.6 | superato |  |
| `dxf-dwg/dwg/senza-annotazioni/dwg-non-gestiti-2018.dwg` | sì | no | 0 | [dxf](dxf/senza-annotazioni/dwg-non-gestiti-2018.dxf) | 2.6 | superato |  |

## Righe degli errori di AUDIT

### `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2010.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```

### `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2013.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```

### `dxf-dwg/dwg/senza-grezzi/dwg-non-gestiti-2018.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```
