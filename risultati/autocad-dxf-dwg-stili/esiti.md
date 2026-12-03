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
- **Diagnosi del blocco** (sezione in fondo, prova in più su `dwg-non-gestiti`): nessuna finestra di dialogo in nessun giro. `stili` 2010 e 2013 e `segnaposto` 2013 restano fermi per 900 s con la CPU intorno al 100% di un core. `stili` 2018 si recupera, una volta in 15,5 s e una in 295 s; `segnaposto` 2010 si recupera in 22 s; l'originale di AutoCAD si recupera sempre.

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

## Diagnosi del blocco

Prova in più del 03/12/2026 sul recupero di `dwg-non-gestiti`, dove AutoCAD LT smette di rispondere (voce 1 e recupero qui sopra). Stesso script del recupero (`Test-DwgRecoverLt.ps1`, sul PC), stessa ricetta, con due opzioni nuove che non cambiano il giro normale. Nessun DWG toccato: AutoCAD apre una copia, e lo SHA-256 del file di partenza è controllato prima e dopo ogni file. Nessun clic. Dati in `recupero/diagnosi/<giro>/`: `esiti.json` (campo `diagnosi`), `log/`, e `dxf/` dei file recuperati.

- **Sorveglianza** (`-Diagnose`):
  - ogni 2 s, tutte le finestre del processo di AutoCAD, lette con chiamate Win32 che non aspettano una finestra bloccata: titolo, classe, visibile o no, bloccata o no per Windows (`IsHungAppWindow`);
  - per ogni finestra visibile diversa da quella principale, i testi delle finestre figlie (etichette e pulsanti). In più quelli che trova UI Automation, una volta per finestra, solo se AutoCAD risponde e nessuna finestra è bloccata;
  - le finestre sono scritte quando cambiano, quelle nascoste solo come numero per classe. «risponde / non risponde» è `Process.Responding` di .NET;
  - ogni 10 s, il tempo di CPU del processo diviso il tempo trascorso (100% = un core intero; la macchina ne ha 8) e la memoria (*working set*);
  - nei titoli c'è solo il nome del file; i GUID delle classi WPF sono sostituiti da `<guid>`, i percorsi ripuliti come nei log.
- **Variabili** (`-SetVars`): prima di `RECOVER`, `PROXYNOTICE` 0 e `CMDDIA` 0 (`FILEDIA` era già 0). Sono variabili del registro:
  - i valori di prima li ha letti un avvio di AutoCAD a parte: 1 e 1;
  - lo script li rimette alla fine, e dopo l'ultimo file un altro avvio li rimette e li rilegge: 1 e 1 dopo ogni giro;
  - dal giro B la cronologia del disegno recuperato stampa i valori dopo `RECOVER`: `PROXYNOTICE=0 CMDDIA=0` su ogni file recuperato. Sui file bloccati la cronologia non c'è, perché lo script non arriva a `COPYHIST`.
- **Tempo massimo:** 900 s; nel passo 1, 300 s come nella voce 3.
- **Controllo (passo 1):** l'originale di AutoCAD `dwg/dwg-non-gestiti-2018.dwg` di dxf-test-file al commit `6946ece`, SHA-256 `34ba7b73624f0c9630c4afadc1c33c5a909ca829d71d4f0f29d87cf84a145363`, uguale a quello del report del pacchetto. Con la ricetta di sempre, poi in testa a ogni giro con le variabili.

### Esiti (senza interpretazione)

- **Finestre di dialogo: nessuna**, in nessun giro e su nessun file. Le finestre visibili sono sempre e solo la principale (`AfxMDIFrame140u`) e una o due finestre WPF senza titolo (`HwndWrapper`; una è la riga di comando, «Type a command»). Per questo il passo 3 (rifare il giro con la variabile che evita la finestra) non c'è stato.
- **Originale di AutoCAD:** recuperato in tutti e quattro i giri, in 12-22 s, sempre «risponde»; 1 errore corretto (`ISO-25` fuori dalla sua tabella), poi `AUDIT` 0.
- **`stili` 2010 e 2013, `segnaposto` 2013:** fermati dopo 900 s.
  - AutoCAD passa a «non risponde» 16-19 s dopo l'avvio (`stili` 2013 nel giro A: vedi i limiti), con il titolo già sul file (`[dwg-non-gestiti-2010.dwg]`, `-2013`), e resta così fino alla fine. Tutte le finestre visibili sono bloccate per Windows.
  - CPU fra 98,5 e 105,8% di un core in ogni misura dopo la prima.
  - Memoria: in `stili` 2013 del giro B resta fra 1572 e 1620 MB; negli altri sale e scende, con massimi fra 6875 e 8160 MB.
- **`stili` 2018:**
  - giro A: recuperato in 15,5 s, sempre «risponde»;
  - giro B: recuperato in 295 s, «non risponde» da 17 a 290 s, con CPU intorno al 100% di un core e memoria fra 3264 e 7000 MB;
  - tutti e due: 5 errori corretti, fra cui la `ACAD_TABLE` B7 scartata («eWrongObjectType»), poi `AUDIT` 0;
  - nel recupero della voce 3 qui sopra (tempo massimo 300 s) era stato fermato dopo 300 s.
- **`segnaposto` 2010:** recuperato in 22 s, sempre «risponde», 15 errori corretti, poi `AUDIT` 0. Nella voce 1 si era bloccato.

### Per file
| Giro | File | Finestre di dialogo | Stato di AutoCAD | CPU e memoria (ogni 10 s) | Fine | Recupero |
|---|---|---|---|---|---|---|
| 1-originale | `originale dwg-non-gestiti-2018.dwg` | nessuna | sempre «risponde» | 1 misura: 118.3% di un core a 13 s | AutoCAD uscito da solo dopo 14.6 s, codice d'uscita 0 | recuperato (1 errore trovato e corretto), poi `AUDIT` 0 |
| 2-stili-giro-a | `originale dwg-non-gestiti-2018.dwg` | nessuna | sempre «risponde» | 1 misura: 114.6% di un core a 11 s | AutoCAD uscito da solo dopo 12.6 s, codice d'uscita 0 | recuperato (1 errore trovato e corretto), poi `AUDIT` 0 |
| 2-stili-giro-a | `stili/dwg-non-gestiti-2010.dwg` | nessuna | «non risponde» da 16 s alla fine | non risponde: 88 misure, CPU 99.8–105.7% di un core dopo la prima (123.3% a 16 s), memoria 3075–7173 MB | fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde | nessun esito |
| 2-stili-giro-a | `stili/dwg-non-gestiti-2013.dwg` | nessuna | «non risponde» da 84 s alla fine | non risponde: 81 misure, CPU 99.6–105.4% di un core dopo la prima (3.6% a 84 s), memoria 4081–8160 MB | fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde | nessun esito |
| 2-stili-giro-a | `stili/dwg-non-gestiti-2018.dwg` | nessuna | sempre «risponde» | 1 misura: 102.9% di un core a 14 s | AutoCAD uscito da solo dopo 15.5 s, codice d'uscita 0 | recuperato (5 errori trovati e corretti), poi `AUDIT` 0 |
| 2-stili | `originale dwg-non-gestiti-2018.dwg` | nessuna | sempre «risponde» | 1 misura: 100.9% di un core a 12 s | AutoCAD uscito da solo dopo 12 s, codice d'uscita 0 | recuperato (1 errore trovato e corretto), poi `AUDIT` 0 |
| 2-stili | `stili/dwg-non-gestiti-2010.dwg` | nessuna | «non risponde» da 18 s alla fine | non risponde: 88 misure, CPU 99.9–105.5% di un core dopo la prima (129.1% a 18 s), memoria 1572–6875 MB | fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde | nessun esito |
| 2-stili | `stili/dwg-non-gestiti-2013.dwg` | nessuna | «non risponde» da 19 s alla fine | non risponde: 88 misure, CPU 99.7–104.6% di un core dopo la prima (118.5% a 19 s), memoria 1572–1620 MB | fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde | nessun esito |
| 2-stili | `stili/dwg-non-gestiti-2018.dwg` | nessuna | «non risponde» da 17 s a 290 s | non risponde: 27 misure, CPU 76.3–106.6% di un core dopo la prima (119.2% a 17 s), memoria 3264–7000 MB | AutoCAD uscito da solo dopo 295.2 s, codice d'uscita 0 | recuperato (5 errori trovati e corretti), poi `AUDIT` 0 |
| 4-segnaposto | `originale dwg-non-gestiti-2018.dwg` | nessuna | sempre «risponde» | 1 misura: 154.8% di un core a 14 s | AutoCAD uscito da solo dopo 22.1 s, codice d'uscita 0 | recuperato (1 errore trovato e corretto), poi `AUDIT` 0 |
| 4-segnaposto | `segnaposto/dwg-non-gestiti-2010.dwg` | nessuna | sempre «risponde» | 1 misura: 142.8% di un core a 15 s | AutoCAD uscito da solo dopo 22 s, codice d'uscita 0 | recuperato (15 errori trovati e corretti), poi `AUDIT` 0 |
| 4-segnaposto | `segnaposto/dwg-non-gestiti-2013.dwg` | nessuna | «non risponde» da 18 s alla fine | non risponde: 88 misure, CPU 98.5–105.8% di un core dopo la prima (127.5% a 18 s), memoria 3041–7728 MB | fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde | nessun esito |

Finestre e CPU file per file (dagli `esiti.json`, campo `diagnosi`; le stesse righe nei log):

<details><summary>1-originale, <code>originale dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2018.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  13 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  13 s: finestre nascoste:  x22

  13 s: CPU 118.3% di un core (14.8% della macchina, 8 core), memoria 0 MB, risponde

fine: AutoCAD uscito da solo dopo 14.6 s, codice d'uscita 0
```

</details>

<details><summary>2-stili-giro-a, <code>originale dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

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

  11 s: CPU 114.6% di un core (14.3% della macchina, 8 core), memoria 0 MB, risponde

fine: AutoCAD uscito da solo dopo 12.6 s, codice d'uscita 0
```

</details>

<details><summary>2-stili-giro-a, <code>stili/dwg-non-gestiti-2010.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  16 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2010.dwg]' (AfxMDIFrame140u) [non risponde]
  16 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1

  16 s: CPU 123.3% di un core (15.4% della macchina, 8 core), memoria 3,075 MB, non risponde
  26 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 3,977 MB, non risponde
  36 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 4,989 MB, non risponde
  47 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 4,188 MB, non risponde
  57 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 3,921 MB, non risponde
  67 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 4,267 MB, non risponde
  77 s: CPU 105.7% di un core (13.2% della macchina, 8 core), memoria 4,397 MB, non risponde
  87 s: CPU 103.7% di un core (13.0% della macchina, 8 core), memoria 4,178 MB, non risponde
  97 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 4,684 MB, non risponde
 107 s: CPU 101.2% di un core (12.7% della macchina, 8 core), memoria 4,790 MB, non risponde
 118 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 5,275 MB, non risponde
 128 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5,314 MB, non risponde
 138 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 5,786 MB, non risponde
 148 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 5,592 MB, non risponde
 158 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 5,658 MB, non risponde
 168 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 5,566 MB, non risponde
 178 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,871 MB, non risponde
 188 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 5,360 MB, non risponde
 199 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5,654 MB, non risponde
 209 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 5,346 MB, non risponde
 219 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 5,817 MB, non risponde
 229 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 4,743 MB, non risponde
 239 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5,629 MB, non risponde
 249 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 5,180 MB, non risponde
 259 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 6,244 MB, non risponde
 270 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 5,690 MB, non risponde
 280 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5,942 MB, non risponde
 290 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 6,931 MB, non risponde
 300 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 6,655 MB, non risponde
 310 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 6,592 MB, non risponde
 320 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 7,103 MB, non risponde
 330 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 6,224 MB, non risponde
 340 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 7,059 MB, non risponde
 351 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5,796 MB, non risponde
 361 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5,460 MB, non risponde
 371 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 6,934 MB, non risponde
 381 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 6,260 MB, non risponde
 391 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 5,742 MB, non risponde
 401 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 5,795 MB, non risponde
 411 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 6,025 MB, non risponde
 422 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 7,173 MB, non risponde
 432 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 6,085 MB, non risponde
 442 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,872 MB, non risponde
 452 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 5,756 MB, non risponde
 462 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 6,740 MB, non risponde
 472 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 6,235 MB, non risponde
 482 s: CPU  99.8% di un core (12.5% della macchina, 8 core), memoria 6,381 MB, non risponde
 493 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 5,990 MB, non risponde
 503 s: CPU 104.7% di un core (13.1% della macchina, 8 core), memoria 7,165 MB, non risponde
 513 s: CPU  99.9% di un core (12.5% della macchina, 8 core), memoria 6,355 MB, non risponde
 523 s: CPU 104.4% di un core (13.0% della macchina, 8 core), memoria 7,164 MB, non risponde
 533 s: CPU 103.0% di un core (12.9% della macchina, 8 core), memoria 6,282 MB, non risponde
 543 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 6,208 MB, non risponde
 553 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5,471 MB, non risponde
 563 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 6,288 MB, non risponde
 574 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 6,134 MB, non risponde
 584 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,859 MB, non risponde
 594 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 4,638 MB, non risponde
 604 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 6,127 MB, non risponde
 614 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 6,878 MB, non risponde
 624 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 4,828 MB, non risponde
 634 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5,637 MB, non risponde
 645 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 4,626 MB, non risponde
 655 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 4,697 MB, non risponde
 665 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6,384 MB, non risponde
 675 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 5,995 MB, non risponde
 685 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 4,774 MB, non risponde
 695 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 6,014 MB, non risponde
 705 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 5,508 MB, non risponde
 715 s: CPU 102.8% di un core (12.9% della macchina, 8 core), memoria 5,821 MB, non risponde
 726 s: CPU 102.8% di un core (12.8% della macchina, 8 core), memoria 4,724 MB, non risponde
 736 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5,972 MB, non risponde
 746 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5,424 MB, non risponde
 756 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 6,736 MB, non risponde
 766 s: CPU 102.9% di un core (12.9% della macchina, 8 core), memoria 6,849 MB, non risponde
 776 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5,232 MB, non risponde
 786 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 4,892 MB, non risponde
 796 s: CPU 104.1% di un core (13.0% della macchina, 8 core), memoria 6,256 MB, non risponde
 807 s: CPU 103.6% di un core (13.0% della macchina, 8 core), memoria 6,692 MB, non risponde
 817 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5,413 MB, non risponde
 827 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,832 MB, non risponde
 837 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 4,858 MB, non risponde
 847 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,243 MB, non risponde
 857 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5,428 MB, non risponde
 867 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 4,218 MB, non risponde
 878 s: CPU 105.1% di un core (13.1% della macchina, 8 core), memoria 5,817 MB, non risponde
 888 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 6,116 MB, non risponde
 898 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 6,522 MB, non risponde

fine: fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde
```

</details>

<details><summary>2-stili-giro-a, <code>stili/dwg-non-gestiti-2013.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2
   4 s: finestre nascoste: AdApplicationButton x3, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   6 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   8 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Drawing created using acadiso-Tecnigrafo.dwt from AutoCAD profile: <<Unnamed Profile>>
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   8 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x4, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2013.dwg]' (AfxMDIFrame140u) [non risponde]
  14 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1
  84 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2013.dwg]' (AfxMDIFrame140u) [non risponde]

  14 s: CPU 596.0% di un core (74.5% della macchina, 8 core), memoria 6,832 MB, risponde
  84 s: CPU   3.6% di un core (0.4% della macchina, 8 core), memoria 6,704 MB, non risponde
  94 s: CPU 103.0% di un core (12.9% della macchina, 8 core), memoria 7,456 MB, non risponde
 104 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 7,958 MB, non risponde
 114 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 8,160 MB, non risponde
 124 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 6,696 MB, non risponde
 134 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 6,511 MB, non risponde
 145 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 6,733 MB, non risponde
 155 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6,830 MB, non risponde
 165 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 7,034 MB, non risponde
 175 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 7,021 MB, non risponde
 185 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 6,692 MB, non risponde
 195 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 6,108 MB, non risponde
 205 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,327 MB, non risponde
 215 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,972 MB, non risponde
 225 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6,498 MB, non risponde
 236 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 6,622 MB, non risponde
 246 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,291 MB, non risponde
 256 s: CPU 104.9% di un core (13.1% della macchina, 8 core), memoria 7,311 MB, non risponde
 266 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 6,297 MB, non risponde
 276 s: CPU 103.6% di un core (13.0% della macchina, 8 core), memoria 7,328 MB, non risponde
 286 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 7,250 MB, non risponde
 297 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6,917 MB, non risponde
 307 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 6,980 MB, non risponde
 317 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 7,188 MB, non risponde
 327 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 7,236 MB, non risponde
 337 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 7,327 MB, non risponde
 347 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5,873 MB, non risponde
 357 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 7,249 MB, non risponde
 368 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 5,781 MB, non risponde
 378 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 6,019 MB, non risponde
 388 s: CPU 100.0% di un core (12.5% della macchina, 8 core), memoria 6,168 MB, non risponde
 398 s: CPU 100.4% di un core (12.5% della macchina, 8 core), memoria 5,728 MB, non risponde
 408 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 5,947 MB, non risponde
 418 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6,287 MB, non risponde
 428 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,619 MB, non risponde
 439 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,412 MB, non risponde
 449 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 5,491 MB, non risponde
 459 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 5,770 MB, non risponde
 469 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 5,735 MB, non risponde
 480 s: CPU 105.0% di un core (13.1% della macchina, 8 core), memoria 6,074 MB, non risponde
 490 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 6,797 MB, non risponde
 500 s: CPU 101.2% di un core (12.7% della macchina, 8 core), memoria 6,630 MB, non risponde
 510 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5,671 MB, non risponde
 520 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 5,641 MB, non risponde
 530 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 5,740 MB, non risponde
 540 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 6,122 MB, non risponde
 551 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6,503 MB, non risponde
 561 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 6,656 MB, non risponde
 571 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 6,594 MB, non risponde
 581 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 6,291 MB, non risponde
 591 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 7,251 MB, non risponde
 601 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 6,671 MB, non risponde
 611 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5,986 MB, non risponde
 621 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6,326 MB, non risponde
 631 s: CPU  99.7% di un core (12.5% della macchina, 8 core), memoria 5,201 MB, non risponde
 642 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 4,935 MB, non risponde
 652 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 4,872 MB, non risponde
 662 s: CPU 100.0% di un core (12.5% della macchina, 8 core), memoria 4,838 MB, non risponde
 672 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 6,242 MB, non risponde
 682 s: CPU  99.6% di un core (12.5% della macchina, 8 core), memoria 6,388 MB, non risponde
 692 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 4,619 MB, non risponde
 702 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 4,356 MB, non risponde
 713 s: CPU 100.0% di un core (12.5% della macchina, 8 core), memoria 5,922 MB, non risponde
 723 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 6,894 MB, non risponde
 733 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 6,664 MB, non risponde
 743 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5,796 MB, non risponde
 753 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 5,610 MB, non risponde
 763 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 6,162 MB, non risponde
 773 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 6,479 MB, non risponde
 784 s: CPU 105.1% di un core (13.1% della macchina, 8 core), memoria 4,625 MB, non risponde
 794 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6,847 MB, non risponde
 804 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 4,339 MB, non risponde
 814 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 5,746 MB, non risponde
 824 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 5,484 MB, non risponde
 834 s: CPU 103.0% di un core (12.9% della macchina, 8 core), memoria 4,650 MB, non risponde
 844 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5,521 MB, non risponde
 854 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 4,302 MB, non risponde
 865 s: CPU 105.4% di un core (13.2% della macchina, 8 core), memoria 6,014 MB, non risponde
 875 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 5,723 MB, non risponde
 885 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 4,519 MB, non risponde
 895 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 4,081 MB, non risponde

fine: fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde
```

</details>

<details><summary>2-stili-giro-a, <code>stili/dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   6 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   6 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  14 s: finestre nascoste:  x24

  14 s: CPU 102.9% di un core (12.9% della macchina, 8 core), memoria 0 MB, risponde

fine: AutoCAD uscito da solo dopo 15.5 s, codice d'uscita 0
```

</details>

<details><summary>2-stili, <code>originale dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2018.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  12 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
  12 s: finestre nascoste:  x13

  12 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 0 MB, risponde

fine: AutoCAD uscito da solo dopo 12 s, codice d'uscita 0
```

</details>

<details><summary>2-stili, <code>stili/dwg-non-gestiti-2010.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  18 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2010.dwg]' (AfxMDIFrame140u) [non risponde]
  18 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1

  18 s: CPU 129.1% di un core (16.1% della macchina, 8 core), memoria 1619 MB, non risponde
  28 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1610 MB, non risponde
  38 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
  48 s: CPU 104.6% di un core (13.1% della macchina, 8 core), memoria 1611 MB, non risponde
  59 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
  69 s: CPU 105.5% di un core (13.2% della macchina, 8 core), memoria 1611 MB, non risponde
  79 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
  89 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
  99 s: CPU 104.4% di un core (13.1% della macchina, 8 core), memoria 1611 MB, non risponde
 109 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 1611 MB, non risponde
 119 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
 129 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
 139 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
 150 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 160 s: CPU 101.2% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 170 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 180 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 190 s: CPU 103.6% di un core (12.9% della macchina, 8 core), memoria 1572 MB, non risponde
 200 s: CPU  99.9% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 210 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 220 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 230 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 241 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 251 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 1572 MB, non risponde
 261 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 271 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 281 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 291 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 301 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 311 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 322 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 332 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 342 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 352 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 362 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 372 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 382 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 392 s: CPU 102.8% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 402 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 413 s: CPU 100.4% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 423 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 433 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 443 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 453 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 463 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 473 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 483 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 493 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 504 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 514 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 524 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 534 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 544 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 554 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 564 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 574 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 584 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 595 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 605 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 615 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 625 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 635 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 645 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 655 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 665 s: CPU 101.2% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 675 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 686 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 696 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 1572 MB, non risponde
 706 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 2725 MB, non risponde
 716 s: CPU 103.6% di un core (13.0% della macchina, 8 core), memoria 4023 MB, non risponde
 726 s: CPU 104.3% di un core (13.0% della macchina, 8 core), memoria 4796 MB, non risponde
 736 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5762 MB, non risponde
 746 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 5954 MB, non risponde
 756 s: CPU 105.3% di un core (13.2% della macchina, 8 core), memoria 6812 MB, non risponde
 767 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 6727 MB, non risponde
 777 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 6875 MB, non risponde
 787 s: CPU 102.9% di un core (12.9% della macchina, 8 core), memoria 5735 MB, non risponde
 797 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 5447 MB, non risponde
 807 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 5296 MB, non risponde
 817 s: CPU 103.8% di un core (13.0% della macchina, 8 core), memoria 5689 MB, non risponde
 827 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 5416 MB, non risponde
 837 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 5905 MB, non risponde
 848 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5356 MB, non risponde
 858 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 6222 MB, non risponde
 868 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 5090 MB, non risponde
 878 s: CPU 104.0% di un core (13.0% della macchina, 8 core), memoria 6014 MB, non risponde
 888 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 5965 MB, non risponde
 898 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 5443 MB, non risponde

fine: fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde
```

</details>

<details><summary>2-stili, <code>stili/dwg-non-gestiti-2013.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2
   4 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   6 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   6 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  19 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2013.dwg]' (AfxMDIFrame140u) [non risponde]
  19 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1

  19 s: CPU 118.5% di un core (14.8% della macchina, 8 core), memoria 1620 MB, non risponde
  29 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 1610 MB, non risponde
  39 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
  49 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1611 MB, non risponde
  59 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 1611 MB, non risponde
  69 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
  79 s: CPU 103.7% di un core (13.0% della macchina, 8 core), memoria 1611 MB, non risponde
  89 s: CPU 103.5% di un core (12.9% della macchina, 8 core), memoria 1611 MB, non risponde
 100 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 1611 MB, non risponde
 110 s: CPU 103.0% di un core (12.9% della macchina, 8 core), memoria 1611 MB, non risponde
 120 s: CPU 102.0% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
 130 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1611 MB, non risponde
 140 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 150 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 160 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 170 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 181 s: CPU  99.8% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 191 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 1572 MB, non risponde
 201 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 211 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 221 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 231 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 241 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 251 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 261 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 271 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 282 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 292 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 302 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 312 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 322 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 332 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 342 s: CPU 103.6% di un core (12.9% della macchina, 8 core), memoria 1572 MB, non risponde
 352 s: CPU 100.0% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 362 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 373 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 383 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 393 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 403 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 1572 MB, non risponde
 413 s: CPU  99.7% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 423 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 433 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 443 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 453 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 464 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 474 s: CPU 103.6% di un core (13.0% della macchina, 8 core), memoria 1572 MB, non risponde
 484 s: CPU 102.0% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 494 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 504 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 514 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 524 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 534 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 544 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 555 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 1572 MB, non risponde
 565 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1572 MB, non risponde
 575 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 585 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 1572 MB, non risponde
 595 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 1572 MB, non risponde
 605 s: CPU  99.8% di un core (12.5% della macchina, 8 core), memoria 1573 MB, non risponde
 615 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 625 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 635 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 646 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 656 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 666 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 676 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 686 s: CPU 100.0% di un core (12.5% della macchina, 8 core), memoria 1573 MB, non risponde
 696 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 1573 MB, non risponde
 706 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 716 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 726 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 737 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 747 s: CPU 104.4% di un core (13.1% della macchina, 8 core), memoria 1573 MB, non risponde
 757 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 767 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 777 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 787 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 797 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 807 s: CPU 104.6% di un core (13.1% della macchina, 8 core), memoria 1573 MB, non risponde
 817 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 828 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 838 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 848 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 858 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 868 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde
 878 s: CPU 100.7% di un core (12.6% della macchina, 8 core), memoria 1573 MB, non risponde
 888 s: CPU 102.0% di un core (12.8% della macchina, 8 core), memoria 1573 MB, non risponde
 898 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 1573 MB, non risponde

fine: fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde
```

</details>

<details><summary>2-stili, <code>stili/dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  17 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2018.dwg]' (AfxMDIFrame140u) [non risponde]
  17 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1
 290 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2018.dwg]' (AfxMDIFrame140u)
 290 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x7, IME x4, MSCTFIME UI x1, OleDdeWndClass x1
 293 s: risponde
       finestra 'Autodesk AutoCAD LT 2026 - [Start]' (AfxMDIFrame140u)
 293 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HH_API x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x5, MSCTFIME UI x1, OleDdeWndClass x1

  17 s: CPU 119.2% di un core (14.9% della macchina, 8 core), memoria 3264 MB, non risponde
  27 s: CPU 104.3% di un core (13.0% della macchina, 8 core), memoria 4423 MB, non risponde
  37 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 5226 MB, non risponde
  47 s: CPU  99.8% di un core (12.5% della macchina, 8 core), memoria 5552 MB, non risponde
  57 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 6153 MB, non risponde
  67 s: CPU 106.6% di un core (13.3% della macchina, 8 core), memoria 6556 MB, non risponde
  78 s: CPU 102.0% di un core (12.7% della macchina, 8 core), memoria 6987 MB, non risponde
  88 s: CPU 106.3% di un core (13.3% della macchina, 8 core), memoria 4420 MB, non risponde
  98 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 4815 MB, non risponde
 108 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 5325 MB, non risponde
 118 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 5372 MB, non risponde
 128 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5792 MB, non risponde
 138 s: CPU 100.4% di un core (12.6% della macchina, 8 core), memoria 5892 MB, non risponde
 149 s: CPU 103.5% di un core (12.9% della macchina, 8 core), memoria 5222 MB, non risponde
 159 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 5427 MB, non risponde
 169 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 5145 MB, non risponde
 179 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 5545 MB, non risponde
 189 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5289 MB, non risponde
 199 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5510 MB, non risponde
 209 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6124 MB, non risponde
 219 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 5915 MB, non risponde
 230 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5782 MB, non risponde
 240 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 6145 MB, non risponde
 250 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6009 MB, non risponde
 260 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 6598 MB, non risponde
 270 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 7000 MB, non risponde
 280 s: CPU  76.3% di un core (9.5% della macchina, 8 core), memoria 5909 MB, non risponde
 290 s: CPU  89.8% di un core (11.2% della macchina, 8 core), memoria 238 MB, risponde

fine: AutoCAD uscito da solo dopo 295.2 s, codice d'uscita 0
```

</details>

<details><summary>4-segnaposto, <code>originale dwg-non-gestiti-2018.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra 'Autodesk AutoCAD LT 2026' (AfxMDIFrame140u)
   4 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, MSCTFIME UI x1, OleDdeWndClass x1
   7 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   7 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  14 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) errore
  14 s: finestre nascoste:  x24

  14 s: CPU 154.8% di un core (19.3% della macchina, 8 core), memoria 0 MB, risponde

fine: AutoCAD uscito da solo dopo 22.1 s, codice d'uscita 0
```

</details>

<details><summary>4-segnaposto, <code>segnaposto/dwg-non-gestiti-2010.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2
   4 s: finestre nascoste: AdApplicationButton x3, AfxFrameOrView140u x1, AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x2, OleDdeWndClass x1
   6 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   6 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  15 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) errore
  15 s: finestre nascoste:  x24

  15 s: CPU 142.8% di un core (17.8% della macchina, 8 core), memoria 59 MB, risponde

fine: AutoCAD uscito da solo dopo 22 s, codice d'uscita 0
```

</details>

<details><summary>4-segnaposto, <code>segnaposto/dwg-non-gestiti-2013.dwg</code>: finestre e CPU</summary>

```text
   2 s: risponde
   2 s: finestre nascoste: AfxMDIFrame140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, IME x2, OleDdeWndClass x1
   4 s: risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>])
         (UIA) [Text] Type a command
         (UIA) [Button] M0,4L4,0 8,4z
         (UIA) [Button] M0,0L4,4 8,0z
       finestra 'Autodesk AutoCAD LT 2026 - [Drawing1.dwg]' (AfxMDIFrame140u)
   4 s: finestre nascoste:  x1, AdApplicationButton x3, adpsdknotification x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x3, IME x3, MSCTFIME UI x1, OleDdeWndClass x1
  18 s: non risponde
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra '' (HwndWrapper[DefaultDomain;;<guid>]) [non risponde]
       finestra 'Autodesk AutoCAD LT 2026 - [dwg-non-gestiti-2013.dwg]' (AfxMDIFrame140u) [non risponde]
  18 s: finestre nascoste: AdApplicationButton x3, adpsdknotification x1, AdUiTaskbarProxy x1, AfxFrameOrView140u x1, DDEMLEvent x1, DDEMLMom x1, GDI+ Hook Window Class x1, HwndWrapper[DefaultDomain;;<guid>] x6, IME x4, MSCTFIME UI x1, OleDdeWndClass x1

  18 s: CPU 127.5% di un core (15.9% della macchina, 8 core), memoria 3041 MB, non risponde
  28 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 3974 MB, non risponde
  38 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 4935 MB, non risponde
  48 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5270 MB, non risponde
  58 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 6018 MB, non risponde
  68 s: CPU 100.3% di un core (12.5% della macchina, 8 core), memoria 6262 MB, non risponde
  79 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 7291 MB, non risponde
  89 s: CPU 103.4% di un core (12.9% della macchina, 8 core), memoria 7226 MB, non risponde
  99 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 7728 MB, non risponde
 109 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 6699 MB, non risponde
 119 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 5887 MB, non risponde
 129 s: CPU 102.8% di un core (12.8% della macchina, 8 core), memoria 6512 MB, non risponde
 139 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 6034 MB, non risponde
 149 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 6185 MB, non risponde
 160 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6040 MB, non risponde
 170 s: CPU 100.6% di un core (12.6% della macchina, 8 core), memoria 6520 MB, non risponde
 180 s: CPU 102.1% di un core (12.8% della macchina, 8 core), memoria 6180 MB, non risponde
 190 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 5772 MB, non risponde
 200 s: CPU 105.0% di un core (13.1% della macchina, 8 core), memoria 6205 MB, non risponde
 210 s: CPU 104.6% di un core (13.1% della macchina, 8 core), memoria 5727 MB, non risponde
 221 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5790 MB, non risponde
 231 s: CPU  99.9% di un core (12.5% della macchina, 8 core), memoria 6026 MB, non risponde
 241 s: CPU 101.5% di un core (12.7% della macchina, 8 core), memoria 6717 MB, non risponde
 251 s: CPU 101.2% di un core (12.6% della macchina, 8 core), memoria 6464 MB, non risponde
 261 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5908 MB, non risponde
 271 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 5947 MB, non risponde
 281 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6327 MB, non risponde
 291 s: CPU 103.0% di un core (12.9% della macchina, 8 core), memoria 5440 MB, non risponde
 302 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 6508 MB, non risponde
 312 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 6101 MB, non risponde
 322 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5620 MB, non risponde
 332 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5171 MB, non risponde
 342 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5680 MB, non risponde
 352 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 6251 MB, non risponde
 363 s: CPU 104.8% di un core (13.1% della macchina, 8 core), memoria 6159 MB, non risponde
 373 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 5684 MB, non risponde
 383 s: CPU 100.8% di un core (12.6% della macchina, 8 core), memoria 6622 MB, non risponde
 393 s: CPU 101.8% di un core (12.7% della macchina, 8 core), memoria 6163 MB, non risponde
 403 s: CPU 102.7% di un core (12.8% della macchina, 8 core), memoria 6333 MB, non risponde
 413 s: CPU 103.6% di un core (12.9% della macchina, 8 core), memoria 5971 MB, non risponde
 423 s: CPU 104.2% di un core (13.0% della macchina, 8 core), memoria 6240 MB, non risponde
 433 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6632 MB, non risponde
 444 s: CPU  99.7% di un core (12.5% della macchina, 8 core), memoria 6833 MB, non risponde
 454 s: CPU 102.4% di un core (12.8% della macchina, 8 core), memoria 5615 MB, non risponde
 464 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 5535 MB, non risponde
 474 s: CPU 101.6% di un core (12.7% della macchina, 8 core), memoria 5637 MB, non risponde
 484 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 5708 MB, non risponde
 494 s: CPU 100.2% di un core (12.5% della macchina, 8 core), memoria 5936 MB, non risponde
 504 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 6194 MB, non risponde
 515 s: CPU 103.3% di un core (12.9% della macchina, 8 core), memoria 5567 MB, non risponde
 525 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 5340 MB, non risponde
 535 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 5487 MB, non risponde
 545 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6136 MB, non risponde
 555 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 6250 MB, non risponde
 565 s: CPU 103.2% di un core (12.9% della macchina, 8 core), memoria 5873 MB, non risponde
 575 s: CPU 105.8% di un core (13.2% della macchina, 8 core), memoria 5253 MB, non risponde
 586 s: CPU 101.4% di un core (12.7% della macchina, 8 core), memoria 5110 MB, non risponde
 596 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 5113 MB, non risponde
 606 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 6130 MB, non risponde
 616 s: CPU 103.8% di un core (13.0% della macchina, 8 core), memoria 6266 MB, non risponde
 626 s: CPU 104.7% di un core (13.1% della macchina, 8 core), memoria 5315 MB, non risponde
 636 s: CPU 101.7% di un core (12.7% della macchina, 8 core), memoria 4975 MB, non risponde
 646 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 5509 MB, non risponde
 656 s: CPU 101.0% di un core (12.6% della macchina, 8 core), memoria 5397 MB, non risponde
 667 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 4719 MB, non risponde
 677 s: CPU  98.5% di un core (12.3% della macchina, 8 core), memoria 4845 MB, non risponde
 687 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 4463 MB, non risponde
 697 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 4789 MB, non risponde
 707 s: CPU 104.1% di un core (13.0% della macchina, 8 core), memoria 4778 MB, non risponde
 717 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 4675 MB, non risponde
 727 s: CPU 102.8% di un core (12.9% della macchina, 8 core), memoria 5241 MB, non risponde
 738 s: CPU 101.9% di un core (12.7% della macchina, 8 core), memoria 6840 MB, non risponde
 748 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 6104 MB, non risponde
 758 s: CPU 100.9% di un core (12.6% della macchina, 8 core), memoria 5326 MB, non risponde
 768 s: CPU 100.1% di un core (12.5% della macchina, 8 core), memoria 6252 MB, non risponde
 778 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 4813 MB, non risponde
 788 s: CPU 102.3% di un core (12.8% della macchina, 8 core), memoria 5213 MB, non risponde
 798 s: CPU 100.5% di un core (12.6% della macchina, 8 core), memoria 5698 MB, non risponde
 808 s: CPU 101.1% di un core (12.6% della macchina, 8 core), memoria 4950 MB, non risponde
 819 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 5472 MB, non risponde
 829 s: CPU 103.9% di un core (13.0% della macchina, 8 core), memoria 5355 MB, non risponde
 839 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 4620 MB, non risponde
 849 s: CPU 101.3% di un core (12.7% della macchina, 8 core), memoria 4721 MB, non risponde
 859 s: CPU 102.2% di un core (12.8% della macchina, 8 core), memoria 4906 MB, non risponde
 869 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 4927 MB, non risponde
 879 s: CPU 102.6% di un core (12.8% della macchina, 8 core), memoria 4760 MB, non risponde
 890 s: CPU 102.5% di un core (12.8% della macchina, 8 core), memoria 5352 MB, non risponde
 900 s: CPU 103.1% di un core (12.9% della macchina, 8 core), memoria 4501 MB, non risponde

fine: fermato dopo 900 s; all'ultimo controllo AutoCAD non risponde
```

</details>

### Limiti

- **Giro A.** È il primo giro del passo 2, tenuto com'è, con tre difetti della sorveglianza, corretti dal giro B:
  - in `stili` 2013 la finestra principale era già bloccata a 14 s, mentre `Process.Responding` diceva ancora «risponde». UI Automation sulla riga di comando ha tenuto ferma la sorveglianza da 14 a 84 s: nessuna misura, e CPU media di AutoCAD in quei 70 s 3,6%. Non si può escludere che la lettura stessa abbia fermato AutoCAD; dal giro B, niente UI Automation se una finestra è bloccata;
  - i valori delle variabili sono stampati in `Drawing1`, prima di `RECOVER`, quindi non sono nella cronologia copiata;
  - la memoria è scritta con la virgola delle migliaia (`3,075 MB` = 3075 MB).
- **Un giro per configurazione** (due per le `stili`). Lo stesso file si comporta in modo diverso da un giro all'altro: `stili` 2018 e `segnaposto` 2010.
- **CPU.** È una media ogni 10 s sul processo intero: non dice quale thread lavora né che cosa fa.
- **Che cosa fa AutoCAD mentre non risponde non si vede:** lo script non arriva a `COPYHIST`, quindi dei file bloccati non c'è cronologia.