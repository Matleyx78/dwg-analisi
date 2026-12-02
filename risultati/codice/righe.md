# Righe di codice delle due librerie

Scritto dalla CI (`bench/analysis/loc.py`) sui sorgenti ai commit di `bench/versions.env`: ACadSharp `4ef6c6a`, LibreDWG 0.15 `a8f182c`. «Righe» = tutte; «codice» = senza righe vuote e di solo commento. ACadSharp si divide per file (lettore e scrittore sono classi separate); LibreDWG per funzione dentro `decode.c` ed `encode.c` e per file altrove (i tipi stanno una volta sola nei `.spec`, che le macro espandono in lettura, scrittura e il resto). I file di ogni parte sono in [righe.json](righe.json).

| Parte | ACadSharp: righe / codice | LibreDWG: righe / codice |
|---|---|---|
| Tipi e intestazione: lettura | 12236 / 7614 (9 file) | 5247 / 4451 |
| Tipi e intestazione: scrittura | 10388 / 6718 (8 file) | 4078 / 3461 |
| Tipi e intestazione: comune (descrizione unica) | 193 / 158 (2 file) | 17532 / 15231 |
| Contenitore: lettura | 2167 / 1317 (13 file) | 3385 / 2866 |
| Contenitore: scrittura | 1782 / 1290 (11 file) | 3900 / 3317 |
| Contenitore: comune | 632 / 517 (4 file) | 5496 / 4961 |
| Bit: lettura | 2103 / 1359 (5 file) | — |
| Bit: scrittura | 1321 / 1054 (5 file) | — |
| Bit: comune | — | 5277 / 4274 |
| Solo versioni prima del 2010 | 2696 / 2242 (20 file) | 9218 / 7921 |
| Costruzione del documento (comune con il DXF) | 4345 / 3477 (109 file) | — |
| Modello del documento (comune con il DXF) | 49666 / 26986 (557 file) | 13114 / 9389 |


Altri file di LibreDWG che non sono il codec DWG, per confronto: `src/in_dxf.c` 18938 / 17265, `src/out_dxf.c` 5076 / 4439, `src/dynapi.c` 16025 / 15392, `src/print.c` 663 / 582, `src/free.c` 1864 / 1666, `src/out_json.c` 2705 / 2404, `src/in_json.c` 6383 / 5807.


## Tipi di esempio

| Tipo | Parte | File e righe | Righe / codice |
|---|---|---|---|
| `LINE` | ACadSharp, lettura | `src/ACadSharp/IO/DWG/DwgStreamReaders/DwgObjectReader.cs` 3039–3091 | 53 / 31 |
| `LINE` | ACadSharp, scrittura | `src/ACadSharp/IO/DWG/DwgStreamWriters/DwgObjectWriter.Entities.cs` 1290–1331 | 42 / 24 |
| `LINE` | ACadSharp, modello | `src/ACadSharp/Entities/Line.cs` 1–98 | 98 / 48 |
| `LINE` | LibreDWG, descrizione (lettura e scrittura) | `src/dwg.spec` 1369–1440 | 72 / 66 |
| `LINE` | LibreDWG, struttura C | `include/dwg.h` 2535–2545 | 11 / 10 |
| `MTEXT` | ACadSharp, lettura | `src/ACadSharp/IO/DWG/DwgStreamReaders/DwgObjectReader.cs` 3886–3892 | 7 / 6 |
| `MTEXT` | ACadSharp, lettura | `src/ACadSharp/IO/DWG/DwgStreamReaders/DwgObjectReader.cs` 3894–4038 | 145 / 78 |
| `MTEXT` | ACadSharp, scrittura | `src/ACadSharp/IO/DWG/DwgStreamWriters/DwgObjectWriter.Entities.cs` 1779–1915 | 137 / 72 |
| `MTEXT` | ACadSharp, modello | `src/ACadSharp/Entities/MText.cs` 1–376 | 376 / 211 |
| `MTEXT` | LibreDWG, descrizione (lettura e scrittura) | `src/dwg.spec` 2824–2935 | 112 / 99 |
| `MTEXT` | LibreDWG, struttura C | `include/dwg.h` 3121–3172 | 52 / 51 |

