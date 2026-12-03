# Seduta con AutoCAD: DXF → DWG con gli stili

Seduta con AutoCAD del 2026-12-03 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), voce 3 di [`docs/da-fare.md`](../../docs/da-fare.md). Stessa postazione, stesso script e stessi criteri della voce 1 ([`autocad-dxf-dwg/`](../autocad-dxf-dwg/esiti.md)). Dati per file in [`esiti.json`](esiti.json).

- **Stili** (48 DWG, variante `stili`): [`dxf-dwg/elenco.json`](../dxf-dwg/elenco.json), scritti da ACadSharp dal DXF gemello con il segnaposto di `ACAD_PLOTSTYLENAME` ridato e, in più, le voci di `ACAD_TABLESTYLE` e `ACAD_VISUALSTYLE` copiate dagli oggetti letti dal DWG originale, con gli stessi nomi e handle (§ 8.3 di [`analisi.md`](../../docs/analisi.md)). SHA-256 controllato prima di aprire ogni file. Per `dwg-grande` solo l'esito, non il DXF.
- La variante `segnaposto` dello stesso elenco è già stata aperta nella voce 1 e qui non si riapre.

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. La lettura degli esiti è della chat, nel documento di analisi.
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`.

## In breve

Gli esiti, senza interpretarli: la lettura la fa la chat in [`docs/analisi.md`](../../docs/analisi.md).

- **2013 e 2018:** **15 su 16 superati** in ognuna delle due versioni: aperti, `AUDIT` completo con 0 errori, DXF 2018 scritto (per `dwg-grande` solo l'esito). Non si apre solo `dwg-non-gestiti` (`ErrorStatus=53`). Nella voce 1 ([`autocad-dxf-dwg/`](../autocad-dxf-dwg/esiti.md)), con la variante `segnaposto`, gli stessi 30 file si aprivano tutti con 18 errori di `AUDIT`.
- **2010:** **14 su 16 superati**, `AUDIT` completo con 0 errori. Non si aprono `dwg-acis` (`ErrorStatus=53`, con «Modeling Operation Error: Error Code Number is 58000») e `dwg-non-gestiti` (`ErrorStatus=53`). Nella voce 1 non se ne apriva nessuno.
- **In tutto:** **44 su 48 superati**; nessuna riga d'errore di `AUDIT`.
- **Recupero dei 4 file che la console non apre** (AutoCAD LT con l'interfaccia, senza mani; sezione in fondo):
  - `dwg-acis-2010`: recuperato. `RECOVER` trova e corregge 4 errori: scarta le 11 entità ACIS (3 `REGION`, 8 `3DSOLID`, «Error 300 (eCannotRestoreFromAcisFile)») e rimette lo stile di quota `ISO-25` nella sua tabella («Not in Table … Added»). Poi `AUDIT _N` dà 0 errori e il DXF 2018 è scritto. Fra i messaggi del recupero non c'è nessun `VISUALSTYLE`.
  - `dwg-non-gestiti` 2010, 2013 e 2018: AutoCAD smette di rispondere 17-19 s dopo l'avvio ed è fermato dopo 300 s, quindi non c'è esito. Nella voce 1 lo stesso disegno (variante `segnaposto`) si era bloccato nel 2010 e nel 2013, e il 2018 si era recuperato.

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
| `stili` | 2010 | 16 | 14 | dwg-acis: non aperto; dwg-entita-base: 0; dwg-grande: 0; dwg-layout: 0; dwg-non-gestiti: non aperto; dwg-quote: 0; dwg-quote-z: 0; dwg-retini: 0; dwg-simbolo: 0; dwg-simbolo-contatto: 0; dwg-solid: 0; dwg-specchiati: 0; dwg-testi: 0; dwg-vuoto: 0; dwg-xref: 0; dwg-xref-parte: 0 |
| `stili` | 2013 | 16 | 15 | dwg-acis: 0; dwg-entita-base: 0; dwg-grande: 0; dwg-layout: 0; dwg-non-gestiti: non aperto; dwg-quote: 0; dwg-quote-z: 0; dwg-retini: 0; dwg-simbolo: 0; dwg-simbolo-contatto: 0; dwg-solid: 0; dwg-specchiati: 0; dwg-testi: 0; dwg-vuoto: 0; dwg-xref: 0; dwg-xref-parte: 0 |
| `stili` | 2018 | 16 | 15 | dwg-acis: 0; dwg-entita-base: 0; dwg-grande: 0; dwg-layout: 0; dwg-non-gestiti: non aperto; dwg-quote: 0; dwg-quote-z: 0; dwg-retini: 0; dwg-simbolo: 0; dwg-simbolo-contatto: 0; dwg-solid: 0; dwg-specchiati: 0; dwg-testi: 0; dwg-vuoto: 0; dwg-xref: 0; dwg-xref-parte: 0 |

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| acadsharp | da-dxf | 48 | 44 | 0 | 44 | 44 | 44 | 44 |
| **totale** | | 48 | 44 | 0 | 44 | 44 | 44 | 44 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `dxf-dwg/dwg/stili/dwg-acis-2010.dwg` | no | ? | — | — | 3.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53; Modeling Operation Error:; Error Code Number is 58000 |
| `dxf-dwg/dwg/stili/dwg-acis-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-acis-2013.dxf) | 1.9 | superato |  |
| `dxf-dwg/dwg/stili/dwg-acis-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-acis-2018.dxf) | 1.7 | superato |  |
| `dxf-dwg/dwg/stili/dwg-entita-base-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-entita-base-2010.dxf) | 2.6 | superato |  |
| `dxf-dwg/dwg/stili/dwg-entita-base-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-entita-base-2013.dxf) | 2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-entita-base-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-entita-base-2018.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-grande-2010.dwg` | sì | no | 0 | — | 3.9 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-dwg/dwg/stili/dwg-grande-2013.dwg` | sì | no | 0 | — | 4.2 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-dwg/dwg/stili/dwg-grande-2018.dwg` | sì | no | 0 | — | 3.7 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-dwg/dwg/stili/dwg-layout-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-layout-2010.dxf) | 2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-layout-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-layout-2013.dxf) | 1.7 | superato |  |
| `dxf-dwg/dwg/stili/dwg-layout-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-layout-2018.dxf) | 1.8 | superato |  |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2013.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2018.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `dxf-dwg/dwg/stili/dwg-quote-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-2010.dxf) | 2.1 | superato |  |
| `dxf-dwg/dwg/stili/dwg-quote-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-2013.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-quote-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-2018.dxf) | 2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-quote-z-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-z-2010.dxf) | 1.7 | superato |  |
| `dxf-dwg/dwg/stili/dwg-quote-z-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-z-2013.dxf) | 1.7 | superato |  |
| `dxf-dwg/dwg/stili/dwg-quote-z-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-quote-z-2018.dxf) | 2.8 | superato |  |
| `dxf-dwg/dwg/stili/dwg-retini-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-retini-2010.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-retini-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-retini-2013.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-retini-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-retini-2018.dxf) | 2.6 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-2010.dxf) | 2.3 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-2013.dxf) | 2.4 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-2018.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-contatto-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-contatto-2010.dxf) | 4.1 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-contatto-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-contatto-2013.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-simbolo-contatto-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-simbolo-contatto-2018.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-solid-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-solid-2010.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-solid-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-solid-2013.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-solid-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-solid-2018.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-specchiati-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-specchiati-2010.dxf) | 2.7 | superato |  |
| `dxf-dwg/dwg/stili/dwg-specchiati-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-specchiati-2013.dxf) | 2.9 | superato |  |
| `dxf-dwg/dwg/stili/dwg-specchiati-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-specchiati-2018.dxf) | 2.3 | superato |  |
| `dxf-dwg/dwg/stili/dwg-testi-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-testi-2010.dxf) | 2.8 | superato |  |
| `dxf-dwg/dwg/stili/dwg-testi-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-testi-2013.dxf) | 2.9 | superato |  |
| `dxf-dwg/dwg/stili/dwg-testi-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-testi-2018.dxf) | 2.8 | superato |  |
| `dxf-dwg/dwg/stili/dwg-vuoto-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-vuoto-2010.dxf) | 2.4 | superato |  |
| `dxf-dwg/dwg/stili/dwg-vuoto-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-vuoto-2013.dxf) | 2.1 | superato |  |
| `dxf-dwg/dwg/stili/dwg-vuoto-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-vuoto-2018.dxf) | 2.2 | superato |  |
| `dxf-dwg/dwg/stili/dwg-xref-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-2010.dxf) | 2.7 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\dxf-dwg-stili\in\stili\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference fi... |
| `dxf-dwg/dwg/stili/dwg-xref-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-2013.dxf) | 2.5 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\dxf-dwg-stili\in\stili\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference fi... |
| `dxf-dwg/dwg/stili/dwg-xref-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-2018.dxf) | 2.7 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\dxf-dwg-stili\in\stili\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference fi... |
| `dxf-dwg/dwg/stili/dwg-xref-parte-2010.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-parte-2010.dxf) | 2.5 | superato |  |
| `dxf-dwg/dwg/stili/dwg-xref-parte-2013.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-parte-2013.dxf) | 2.4 | superato |  |
| `dxf-dwg/dwg/stili/dwg-xref-parte-2018.dwg` | sì | no | 0 | [dxf](dxf/stili/dwg-xref-parte-2018.dxf) | 2 | superato |  |

## Recupero con AutoCAD LT (interfaccia, senza mani)

La console non tenta mai il recupero (passo 4). Qui AutoCAD LT 2026 con l'interfaccia, avviato da riga di comando con uno script, un avvio per file e nessun clic: `acadlt.exe /nologo /t acadiso-Tecnigrafo.dwt /b <script> /language en-US`. Ricetta: `_.RECOVER <dwg>` (con `FILEDIA` a 0, che sul PC di lavoro era già 0), stampa di `DWGNAME`, `_.AUDIT _N`, DXF 2018 a 16 decimali, DWG di scarto, `_.COPYHIST` (la cronologia negli appunti: nessun file di log letto dal profilo), `_.QUIT`. Dati in [`recupero/esiti.json`](recupero/esiti.json), cronologia di ogni file in `recupero/log/`, DXF dopo il recupero in `recupero/dxf/` (ripuliti come sopra e controllati con `dwgscan.py`).

`RECOVER` fa da solo un controllo che **corregge** (non si può dirgli di no): «trovati / corretti» sono suoi. `AUDIT _N` dopo è sul disegno già recuperato.

| File | Recupero riuscito | Database salvato | Errori trovati / corretti dal recupero | AUDIT dopo | DXF | Secondi | Note |
|---|---|---|---|---:|---|---:|---|
| `dxf-dwg/dwg/stili/dwg-acis-2010.dwg` | sì | sì | 4 / 4 | 0 | [dxf](recupero/dxf/stili/dwg-acis-2010.dxf) | 19.9 | DXF: ACAD_LAST_SAVED_VERSION_INFO tolto |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2010.dwg` | no | ? | — | — | — | 305.6 | cronologia non copiata (lo script non è arrivato a COPYHIST); AutoCAD fermato dopo 300 s; finestra aperta: AutoCAD non risponde: finestre non lette |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2013.dwg` | no | ? | — | — | — | 304.5 | cronologia non copiata (lo script non è arrivato a COPYHIST); AutoCAD fermato dopo 300 s; finestra aperta: AutoCAD non risponde: finestre non lette |
| `dxf-dwg/dwg/stili/dwg-non-gestiti-2018.dwg` | no | ? | — | — | — | 305.8 | cronologia non copiata (lo script non è arrivato a COPYHIST); AutoCAD fermato dopo 300 s; finestra aperta: AutoCAD non risponde: finestre non lette |

### Messaggi del recupero

#### `dxf-dwg/dwg/stili/dwg-acis-2010.dwg`

```text
Valid objects 204    Invalid objects 0
Setting hdr ACAD_PLOTSTYLENAME dict id.
Setting hdr ACAD_PLOTSETTINGS dict id.
Setting hdr ACAD_VISUALSTYLE dict id.
Salvaged database from drawing.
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
AcDbDimStyleTableRecord: "ISO-25"
Not in Table          Added
Total errors found 4 fixed 4
```

#### `dxf-dwg/dwg/stili/dwg-non-gestiti-2010.dwg`

```text
(nessun messaggio)
```

#### `dxf-dwg/dwg/stili/dwg-non-gestiti-2013.dwg`

```text
(nessun messaggio)
```

#### `dxf-dwg/dwg/stili/dwg-non-gestiti-2018.dwg`

```text
(nessun messaggio)
```
