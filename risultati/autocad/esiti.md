# Passo 4: esiti della seduta con AutoCAD

Seduta del 2026-12-02 per la [tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), istruzioni in [docs/passo-4-autocad.md](../../docs/passo-4-autocad.md). Dati per file in [esiti.json](esiti.json).

- **Prodotto:** AutoCAD LT 2026 (accoreconsole W.164.0.0), postazione di lavoro, lingua en-US.
- **Nota:** la #1075 (D7) prevede AutoCAD 2021; questa seduta è stata fatta con AutoCAD LT 2026. Nei DXF il nome di login è tolto (`$LASTSAVEDBY` vuoto).
- **Originali:** `dwg/` di dxf-test-file al commit `6946ece`, SHA-256 controllato contro il report del pacchetto. **Riscritti:** `risultati/scrittura/elenco.json`, SHA-256 controllato.
- **Ricetta per ogni file** (`/i` sul DWG, `/s` sulla ricetta): `_.AUDIT _N _.SAVEAS _DXF _V _2018 16 <dxf> _.SAVEAS 2018 <dwg di scarto>`. Tempo massimo 10 minuti per file.
- **Superato:** aperto, nessun recupero, zero errori di `AUDIT`. Il confronto dei DXF si fa nel passo 5 (CI).
- **DXF e log:** ripuliti (`$LASTSAVEDBY` vuoto, stampanti `none_device`, percorsi locali sostituiti da `<build>`, `<autocad>`, `<profilo>`) e controllati con `dwgscan.py`. Per `dwg-grande` il DXF non è nel repository.

## Criteri

- **aperto**: codice d'uscita 0, nessuna riga 'ErrorStatus=', domanda di AUDIT ('Fix any errors detected?') raggiunta, console non fermata dal tempo massimo (10 minuti)
- **non_aperto**: riga 'ErrorStatus=(-?\d+)' (con /i la console non apre il file e termina con quel codice), oppure console fermata dal tempo massimo
- **recupero**: una riga del log che corrisponde a '(?i)recover|not valid|damaged|corrupt|needs? recovery|requires? recovery'; null se il file non si apre: con /i la console non chiede e non fa il recupero, e _RECOVER in uno script perde lo script
- **audit**: riga 'Total errors found (\d+) fixed (\d+)' dopo '_.AUDIT _N'; audit_righe = le righe fra la domanda e il totale che non sono di avanzamento (^\s*Auditing , ^\s*Pass \d+ +\d+ +objects audited$, ^\s*\d+ +Blocks audited$, ^\s*Erased \d+ objects$); audit_completo = c'è 'Auditing Blocks' prima del totale (se no AUDIT si è fermato prima delle entità e il totale conta solo quello che ha visto)
- **dxf**: se il file si apre ma la console non arriva al salvataggio (script fermato dopo AUDIT), secondo giro con il solo '_.SAVEAS', senza AUDIT, scritto nelle note
- **note**: le altre righe del log che non sono quelle di ogni apertura (riferimenti esterni, font, domande inattese), il tempo massimo, l'ultima riga di una console fermata
- **superato**: aperto, nessun recupero, zero errori di AUDIT

## Riepilogo per scrittore e fonte

| Scrittore | Fonte | File | Aperti | Con recupero | AUDIT completo | AUDIT 0 | DXF scritti | Superati |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| autocad | originale | 52 | 52 | 0 | 52 | 52 | 52 | 52 |
| acadsharp | dwg | 52 | 49 | 0 | 49 | 46 | 49 | 46 |
| acadsharp | dxf | 52 | 0 | 0 | 0 | 0 | 0 | 0 |
| libredwg | dwg | 52 | 49 | 0 | 49 | 48 | 49 | 48 |
| libredwg | dxf | 52 | 15 | 0 | 1 | 0 | 15 | 0 |
| **totale** | | 260 | 165 | 0 | 151 | 146 | 165 | 146 |

## Per file

| File | Aperto | Recupero | Errori AUDIT | DXF | Secondi | Esito | Note |
|---|---|---|---:|---|---:|---|---|
| `dxf-test-file:dwg/dwg-acis-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-acis-2010.dxf) | 2.1 | superato |  |
| `dxf-test-file:dwg/dwg-acis-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-acis-2013.dxf) | 2.1 | superato |  |
| `dxf-test-file:dwg/dwg-acis-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-acis-2018.dxf) | 2.2 | superato |  |
| `dxf-test-file:dwg/dwg-blocchi-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-blocchi-2010.dxf) | 2.5 | superato |  |
| `dxf-test-file:dwg/dwg-blocchi-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-blocchi-2013.dxf) | 2.3 | superato |  |
| `dxf-test-file:dwg/dwg-blocchi-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-blocchi-2018.dxf) | 2.4 | superato |  |
| `dxf-test-file:dwg/dwg-entita-base-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-entita-base-2010.dxf) | 2.4 | superato |  |
| `dxf-test-file:dwg/dwg-entita-base-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-entita-base-2013.dxf) | 2.4 | superato |  |
| `dxf-test-file:dwg/dwg-entita-base-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-entita-base-2018.dxf) | 2.4 | superato |  |
| `dxf-test-file:dwg/dwg-grande-2010.dwg` | sì | no | 0 | — | 4.8 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-test-file:dwg/dwg-grande-2013.dwg` | sì | no | 0 | — | 4.4 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-test-file:dwg/dwg-grande-2018.dwg` | sì | no | 0 | — | 4 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `dxf-test-file:dwg/dwg-layout-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-layout-2010.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-layout-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-layout-2013.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-layout-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-layout-2018.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-non-gestiti-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-non-gestiti-2010.dxf) | 2.4 | superato |  |
| `dxf-test-file:dwg/dwg-non-gestiti-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-non-gestiti-2013.dxf) | 2.3 | superato |  |
| `dxf-test-file:dwg/dwg-non-gestiti-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-non-gestiti-2018.dxf) | 2.2 | superato |  |
| `dxf-test-file:dwg/dwg-quote-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-2010.dxf) | 2.5 | superato |  |
| `dxf-test-file:dwg/dwg-quote-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-2013.dxf) | 2.2 | superato |  |
| `dxf-test-file:dwg/dwg-quote-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-2018.dxf) | 2.2 | superato |  |
| `dxf-test-file:dwg/dwg-quote-z-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-z-2010.dxf) | 2 | superato |  |
| `dxf-test-file:dwg/dwg-quote-z-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-z-2013.dxf) | 2.1 | superato |  |
| `dxf-test-file:dwg/dwg-quote-z-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-quote-z-2018.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-retini-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-retini-2010.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-retini-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-retini-2013.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-retini-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-retini-2018.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-2010.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-2013.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-2018.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-contatto-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-contatto-2010.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-contatto-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-contatto-2013.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-simbolo-contatto-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-simbolo-contatto-2018.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-solid-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-solid-2010.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-solid-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-solid-2013.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-solid-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-solid-2018.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-specchiati-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-specchiati-2010.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-specchiati-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-specchiati-2013.dxf) | 1.9 | superato |  |
| `dxf-test-file:dwg/dwg-specchiati-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-specchiati-2018.dxf) | 2 | superato |  |
| `dxf-test-file:dwg/dwg-testi-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-testi-2010.dxf) | 2.3 | superato |  |
| `dxf-test-file:dwg/dwg-testi-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-testi-2013.dxf) | 2.2 | superato |  |
| `dxf-test-file:dwg/dwg-testi-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-testi-2018.dxf) | 2.3 | superato |  |
| `dxf-test-file:dwg/dwg-versioni-rifiutate-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-versioni-rifiutate-2018.dxf) | 2 | superato |  |
| `dxf-test-file:dwg/dwg-vuoto-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-vuoto-2010.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-vuoto-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-vuoto-2013.dxf) | 1.6 | superato |  |
| `dxf-test-file:dwg/dwg-vuoto-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-vuoto-2018.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-xref-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-2010.dxf) | 1.7 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\originali\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference file ... |
| `dxf-test-file:dwg/dwg-xref-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-2013.dxf) | 1.8 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\originali\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference file ... |
| `dxf-test-file:dwg/dwg-xref-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-2018.dxf) | 1.7 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\originali\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference file ... |
| `dxf-test-file:dwg/dwg-xref-parte-2010.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-parte-2010.dxf) | 1.8 | superato |  |
| `dxf-test-file:dwg/dwg-xref-parte-2013.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-parte-2013.dxf) | 1.7 | superato |  |
| `dxf-test-file:dwg/dwg-xref-parte-2018.dwg` | sì | no | 0 | [dxf](dxf/originali/dwg-xref-parte-2018.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dwg/dwg-acis-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-acis-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-acis-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-acis-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-acis-2010.dxf) | 1.7 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-acis-2010.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-acis-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-acis-2013.dxf) | 1.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-acis-2013.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-acis-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-acis-2013.dxf) | 1.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-acis-2013.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-acis-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-acis-2018.dxf) | 1.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-acis-2018.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-acis-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-acis-2018.dxf) | 1.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-acis-2018.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-blocchi-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dxf/dwg-blocchi-2010.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-blocchi-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-blocchi-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-blocchi-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dxf/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-blocchi-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-blocchi-2013.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-blocchi-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dxf/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-blocchi-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-blocchi-2018.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-blocchi-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-entita-base-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-entita-base-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-entita-base-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-entita-base-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-entita-base-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-entita-base-2010.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-entita-base-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-entita-base-2013.dxf) | 2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-entita-base-2013.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-entita-base-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-entita-base-2013.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-entita-base-2013.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-entita-base-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-entita-base-2018.dxf) | 1.8 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-entita-base-2018.dwg` | no | ? | — | — | 2.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-entita-base-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-entita-base-2018.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-entita-base-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-entita-base-2018.dxf) | 5.2 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-grande-2010.dwg` | sì | no | 0 | — | 4.6 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `scrittura/dwg/acadsharp/da-dxf/dwg-grande-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-grande-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dxf/dwg-grande-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-grande-2013.dwg` | sì | no | 0 | — | 4.3 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `scrittura/dwg/acadsharp/da-dxf/dwg-grande-2013.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-grande-2013.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dxf/dwg-grande-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-grande-2018.dwg` | sì | no | 0 | — | 4.9 | superato | DXF 2018 scritto (14.3 MB), non nel repository |
| `scrittura/dwg/acadsharp/da-dxf/dwg-grande-2018.dwg` | no | ? | — | — | 3.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-grande-2018.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dxf/dwg-grande-2018.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-layout-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-layout-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-layout-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-layout-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-layout-2010.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-layout-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-layout-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-layout-2013.dxf) | 1.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-layout-2013.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-layout-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-layout-2013.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-layout-2013.dwg` | no | ? | — | — | 3.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-layout-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-layout-2018.dxf) | 2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-layout-2018.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-layout-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-layout-2018.dxf) | 2.1 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-layout-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-layout-2018.dxf) | 4 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2010.dwg` | sì | no | 2 | [dxf](dxf/acadsharp/da-dwg/dwg-non-gestiti-2010.dxf) | 2.7 | **non superato** |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-non-gestiti-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-non-gestiti-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-non-gestiti-2010.dxf) | 2.2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-non-gestiti-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2013.dwg` | sì | no | 2 | [dxf](dxf/acadsharp/da-dwg/dwg-non-gestiti-2013.dxf) | 2.2 | **non superato** |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-non-gestiti-2013.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-non-gestiti-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-non-gestiti-2013.dxf) | 2.8 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-non-gestiti-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2018.dwg` | sì | no | 2 | [dxf](dxf/acadsharp/da-dwg/dwg-non-gestiti-2018.dxf) | 2.5 | **non superato** |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-non-gestiti-2018.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-non-gestiti-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-non-gestiti-2018.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-non-gestiti-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-non-gestiti-2018.dxf) | 4.5 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-2010.dxf) | 2.2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-2010.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-2010.dwg` | sì | no | 2 | [dxf](dxf/libredwg/da-dwg/dwg-quote-2010.dxf) | 2.1 | **non superato** |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-2013.dxf) | 2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-2013.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-quote-2013.dxf) | 2.1 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-2013.dwg` | no | ? | — | — | 2.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-2018.dxf) | 2.2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-2018.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-quote-2018.dxf) | 2.1 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-quote-2018.dxf) | 4.3 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-z-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-z-2010.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-z-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-z-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-quote-z-2010.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-z-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-z-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-z-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-z-2013.dwg` | no | ? | — | — | 4.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-z-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-quote-z-2013.dxf) | 2.2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-z-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-quote-z-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-quote-z-2018.dxf) | 1.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-quote-z-2018.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-quote-z-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-quote-z-2018.dxf) | 1.4 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-quote-z-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-quote-z-2018.dxf) | 3.5 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-retini-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-retini-2010.dxf) | 1.8 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-retini-2010.dwg` | no | ? | — | — | 2.5 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-retini-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-retini-2010.dxf) | 1.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-retini-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-retini-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-retini-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-retini-2013.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-retini-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-retini-2013.dxf) | 1.7 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-retini-2013.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-retini-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-retini-2018.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-retini-2018.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-retini-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-retini-2018.dxf) | 1.8 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-retini-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-retini-2018.dxf) | 3.6 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-2010.dxf) | 2.3 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-2010.dxf) | 1.7 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-2013.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-2018.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-2018.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-2018.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-simbolo-2018.dxf) | 3.5 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-contatto-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-contatto-2010.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-contatto-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-contatto-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-contatto-2010.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-contatto-2010.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-contatto-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-contatto-2013.dxf) | 1.8 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-contatto-2013.dwg` | no | ? | — | — | 3.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-contatto-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-contatto-2013.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-contatto-2013.dwg` | no | ? | — | — | 3.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-simbolo-contatto-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-simbolo-contatto-2018.dxf) | 1.8 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-simbolo-contatto-2018.dwg` | no | ? | — | — | 3.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-simbolo-contatto-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-simbolo-contatto-2018.dxf) | 1.9 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-contatto-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-simbolo-contatto-2018.dxf) | 4.3 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-solid-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-solid-2010.dxf) | 2.4 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-solid-2010.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-solid-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-solid-2010.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-solid-2010.dwg` | no | ? | — | — | 3.4 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-solid-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-solid-2013.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-solid-2013.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-solid-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-solid-2013.dxf) | 1.7 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-solid-2013.dwg` | no | ? | — | — | 3.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-solid-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-solid-2018.dxf) | 1.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-solid-2018.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-solid-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-solid-2018.dxf) | 1.8 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-solid-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-solid-2018.dxf) | 4 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-specchiati-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-specchiati-2010.dxf) | 2.2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-specchiati-2010.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-specchiati-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-specchiati-2010.dxf) | 1.8 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-specchiati-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-specchiati-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-specchiati-2013.dxf) | 1.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-specchiati-2013.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-specchiati-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-specchiati-2013.dxf) | 1.7 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-specchiati-2013.dwg` | no | ? | — | — | 2.8 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-specchiati-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-specchiati-2018.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-specchiati-2018.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-specchiati-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-specchiati-2018.dxf) | 1.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-specchiati-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-specchiati-2018.dxf) | 3.9 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-testi-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-testi-2010.dxf) | 2.9 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-testi-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-testi-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-testi-2010.dxf) | 2.3 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-testi-2010.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-testi-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-testi-2013.dxf) | 2.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-testi-2013.dwg` | no | ? | — | — | 3.2 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-testi-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-testi-2013.dxf) | 2.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-testi-2013.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-testi-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-testi-2018.dxf) | 2.2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-testi-2018.dwg` | no | ? | — | — | 3.3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-testi-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-testi-2018.dxf) | 2.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-testi-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-testi-2018.dxf) | 4.6 | **non superato** | romans.shx is a normal text font file, not a shape file.; Missing font.  Text may not plot; AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello ch... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-versioni-rifiutate-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-versioni-rifiutate-2018.dxf) | 2.2 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-versioni-rifiutate-2018.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-versioni-rifiutate-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-versioni-rifiutate-2018.dxf) | 2 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-versioni-rifiutate-2018.dwg` | sì | no | 8 | [dxf](dxf/libredwg/da-dxf/dwg-versioni-rifiutate-2018.dxf) | 2.3 | **non superato** |  |
| `scrittura/dwg/acadsharp/da-dwg/dwg-vuoto-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-vuoto-2010.dxf) | 1.6 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-vuoto-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-vuoto-2010.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2010.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-vuoto-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-vuoto-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2013.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-vuoto-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-vuoto-2013.dxf) | 1.6 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2013.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-vuoto-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-vuoto-2018.dxf) | 1.4 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-vuoto-2018.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-vuoto-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-vuoto-2018.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-vuoto-2018.dxf) | 3.6 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-2010.dxf) | 1.9 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\acadsharp\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" referenc... |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-2010.dwg` | no | ? | — | — | 2.9 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-2010.dxf) | 1.7 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\libredwg\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference... |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-2010.dwg` | no | ? | — | — | 3.1 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-2013.dxf) | 1.5 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\acadsharp\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" referenc... |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-2013.dxf) | 1.5 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\libredwg\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference... |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-2018.dxf) | 1.5 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\acadsharp\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" referenc... |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-2018.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-2018.dxf) | 1.6 | superato | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\libredwg\da-dwg\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference... |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-xref-2018.dxf) | 3.5 | **non superato** | Resolve Xref "dwg-xref-parte-2018": dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" loaded: <build>\file_cad\lavoro\passo4\in\libredwg\da-dxf\dwg-xref-parte-2018.dwg; "dwg-xref-parte-2018" reference... |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-parte-2010.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-parte-2010.dxf) | 1.7 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-parte-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-parte-2010.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-parte-2010.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-parte-2010.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-parte-2013.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-parte-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-parte-2013.dwg` | no | ? | — | — | 2.7 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-parte-2013.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-parte-2013.dxf) | 1.5 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-parte-2013.dwg` | no | ? | — | — | 2.6 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/acadsharp/da-dwg/dwg-xref-parte-2018.dwg` | sì | no | 0 | [dxf](dxf/acadsharp/da-dwg/dwg-xref-parte-2018.dxf) | 1.5 | superato |  |
| `scrittura/dwg/acadsharp/da-dxf/dwg-xref-parte-2018.dwg` | no | ? | — | — | 3 | **non superato** | non aperto: ErrorStatus=53, codice d'uscita 53 |
| `scrittura/dwg/libredwg/da-dwg/dwg-xref-parte-2018.dwg` | sì | no | 0 | [dxf](dxf/libredwg/da-dwg/dwg-xref-parte-2018.dxf) | 1.4 | superato |  |
| `scrittura/dwg/libredwg/da-dxf/dwg-xref-parte-2018.dwg` | sì | no | 4 | [dxf](dxf/libredwg/da-dxf/dwg-xref-parte-2018.dxf) | 3.4 | **non superato** | AUDIT interrotto dopo 'Auditing Tables': entità e blocchi non controllati, il totale conta solo quello che ha visto; script fermato dopo AUDIT (ultima riga: 'Erased 0 objects'): DXF scritto con un ... |

## Righe degli errori di AUDIT

### `scrittura/dwg/libredwg/da-dxf/dwg-entita-base-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-layout-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2010.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```

### `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2013.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```

### `scrittura/dwg/acadsharp/da-dwg/dwg-non-gestiti-2018.dwg`

```text
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
AcDbLeader(93)      annotation id Bad mtext id          Disable annotation
AcDbLeader(93)                    was not repaired.
```

### `scrittura/dwg/libredwg/da-dxf/dwg-non-gestiti-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dwg/dwg-quote-2010.dwg`

```text
Dim Block     eNotThatKindOfClass
Dim Block     eNotThatKindOfClass
```

### `scrittura/dwg/libredwg/da-dxf/dwg-quote-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-quote-z-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-retini-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-simbolo-contatto-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-solid-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-specchiati-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-testi-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-versioni-rifiutate-2018.dwg`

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

### `scrittura/dwg/libredwg/da-dxf/dwg-vuoto-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-xref-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```

### `scrittura/dwg/libredwg/da-dxf/dwg-xref-parte-2018.dwg`

```text
 UXAREA      0.00                 0.00                    1.00
 UXDWG       0.00                 0.00                   4.121486E+011
 UXLENI      0.00                 0.00                    1.00
 UXLENO      0.00                 0.00                    1.00
Error found in auditing header variables
```
