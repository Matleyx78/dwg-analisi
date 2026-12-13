# DXF di AutoCAD: riscritti contro originali, lotto 2

Scritto dalla CI (`bench/holes/run.py`). Per ogni DWG riscritto del secondo lotto delle aggiunte che AutoCAD LT 2026 ha aperto nella voce 5 di `docs/da-fare.md`, il DXF 2018 che AutoCAD ne ha salvato (`risultati/autocad-aggiunte-2/dxf/riscritti/`) contro quello che ha salvato dall'originale nella stessa seduta (`dxf/originali/`), oggetto per oggetto per handle: numeri con tolleranza 1e-9, stringhe senza gli spazi ai lati. Un file superato può avere valori diversi dall'originale: AutoCAD non segnala un valore sbagliato se è codificato bene. Gli oggetti che AutoCAD rifà a ogni salvataggio con handle nuovi (`CELLSTYLEMAP`, dizionari e `XRECORD` di round-trip) compaiono fra i persi e quelli in più.

## `acadsharp/da-dwg` (23 file)

| Tipo | Uguali | Diversi | Persi | In più | Esempi (file, handle: codici diversi) |
|---|---:|---:|---:|---:|---|
| `ACDBDETAILVIEWSTYLE` | 0 | 0 | 23 | 23 |  |
| `ACDBSECTIONVIEWSTYLE` | 0 | 0 | 23 | 23 |  |
| `CELLSTYLEMAP` | 0 | 0 | 37 | 37 |  |
| `DICTIONARY` | 329 | 152 | 0 | 46 | dwg-ellissi-2010 C: 3, 350; dwg-ellissi-2010 6A: 3, 350; dwg-ellissi-2010 5F: 3; dwg-ellissi-2010 42: 3, 350 |
| `DICTIONARYVAR` | 115 | 46 | 0 | 0 | dwg-ellissi-2010 81: 1; dwg-ellissi-2010 82: 1; dwg-ellissi-2013 81: 1; dwg-ellissi-2013 82: 1 |
| `DIMSTYLE` | 0 | 46 | 0 | 0 | dwg-ellissi-2010 58: 70, 176, 177, 178; dwg-ellissi-2010 59: 70, 176, 177, 178; dwg-ellissi-2013 58: 70, 176, 177, 178; dwg-ellissi-2013 59: 70, 176, 177, 178 |
| `LAYOUT` | 23 | 46 | 0 | 0 | dwg-ellissi-2010 77: 11, 21; dwg-ellissi-2010 73: 11, 21; dwg-ellissi-2013 77: 11, 21; dwg-ellissi-2013 73: 11, 21 |
| `MLEADERSTYLE` | 0 | 23 | 0 | 0 | dwg-ellissi-2010 67: 91, 93, 94; dwg-ellissi-2013 67: 91, 93, 94; dwg-ellissi-2018 67: 91, 93, 94; dwg-polilinee-reti-2010 67: 91, 93, 94 |
| `MLINESTYLE` | 15 | 8 | 0 | 0 | dwg-ellissi-2010 60: 6; dwg-ellissi-2013 60: 6; dwg-polilinee-reti-2010 60: 6; dwg-polilinee-reti-2013 60: 6 |
| `SECTION` | 0 | 0 | 23 | 23 |  |
| `TABLESTYLE` | 0 | 37 | 0 | 0 | dwg-ellissi-2010 65: 63, 283, 421; dwg-ellissi-2013 65: 63, 283, 421; dwg-ellissi-2018 65: 63, 283, 421; dwg-polilinee-reti-2010 65: 63, 283, 421 |
| `VERTEX` | 945 | 3 | 0 | 0 | dwg-polilinee-reti-2010 9D: 62; dwg-polilinee-reti-2013 9D: 62; dwg-polilinee-reti-2018 9D: 62 |
| `VISUALSTYLE` | 8 | 544 | 0 | 0 | dwg-ellissi-2010 2F: 62, 420; dwg-ellissi-2010 2E: 62, 291, 420; dwg-ellissi-2010 35: 40, 62, 291, 420; dwg-ellissi-2010 39: 62, 291, 420 |
| `XRECORD` | 437 | 0 | 23 | 23 |  |

Tutti uguali: `ACDBDICTIONARYWDFLT`, `ACDBPLACEHOLDER`, `APPID`, `BLOCK`, `BLOCK_RECORD`, `ELLIPSE`, `ENDBLK`, `INSERT`, `LAYER`, `LTYPE`, `MATERIAL`, `POLYLINE`, `SCALE`, `SEQEND`, `SORTENTSTABLE`, `SPLINE`, `STYLE`, `TABLE`, `VPORT`.

## `libredwg/da-dwg` (23 file)

| Tipo | Uguali | Diversi | Persi | In più | Esempi (file, handle: codici diversi) |
|---|---:|---:|---:|---:|---|
| `SECTION` | 0 | 23 | 0 | 0 | dwg-ellissi-2010 15E: 2, 40; dwg-ellissi-2013 186: 2, 40; dwg-ellissi-2018 196: 2, 40; dwg-polilinee-reti-2010 286: 2, 40 |

Tutti uguali: `ACDBDETAILVIEWSTYLE`, `ACDBDICTIONARYWDFLT`, `ACDBPLACEHOLDER`, `ACDBSECTIONVIEWSTYLE`, `APPID`, `BLOCK`, `BLOCK_RECORD`, `CELLSTYLEMAP`, `DICTIONARY`, `DICTIONARYVAR`, `DIMSTYLE`, `ELLIPSE`, `ENDBLK`, `INSERT`, `LAYER`, `LAYOUT`, `LTYPE`, `MATERIAL`, `MLEADERSTYLE`, `MLINESTYLE`, `POLYLINE`, `SCALE`, `SEQEND`, `SORTENTSTABLE`, `SPLINE`, `STYLE`, `TABLE`, `TABLESTYLE`, `VERTEX`, `VISUALSTYLE`, `VPORT`, `XRECORD`.

## `libredwg/da-dxf` (14 file)

| Tipo | Uguali | Diversi | Persi | In più | Esempi (file, handle: codici diversi) |
|---|---:|---:|---:|---:|---|
| `ACDBDETAILVIEWSTYLE` | 0 | 14 | 0 | 0 | dwg-ellissi-2018 6B: 62, 420; dwg-polilinee-reti-2018 6B: 62, 420; dwg-stile-tabella-allineamento-2018 6B: 62, 420; dwg-stile-tabella-base-2018 6B: 62, 420 |
| `ACDBSECTIONVIEWSTYLE` | 0 | 14 | 0 | 0 | dwg-ellissi-2018 69: 62, 420; dwg-polilinee-reti-2018 69: 62, 420; dwg-stile-tabella-allineamento-2018 69: 62, 420; dwg-stile-tabella-base-2018 69: 62, 420 |
| `BLOCK` | 30 | 14 | 0 | 0 | dwg-ellissi-2018 75: 2, 3; dwg-polilinee-reti-2018 75: 2, 3; dwg-stile-tabella-allineamento-2018 75: 2, 3; dwg-stile-tabella-base-2018 75: 2, 3 |
| `BLOCK_RECORD` | 28 | 16 | 0 | 0 | dwg-ellissi-2018 74: 2; dwg-ellissi-2018 A5: 70; dwg-ellissi-2018 AC: 70; dwg-polilinee-reti-2018 74: 2 |
| `CELLSTYLEMAP` | 0 | 0 | 26 | 26 |  |
| `DICTIONARY` | 252 | 40 | 0 | 0 | dwg-ellissi-2018 C: 350; dwg-ellissi-2018 BC: 360; dwg-polilinee-reti-2018 C: 350; dwg-polilinee-reti-2018 1E4: 360 |
| `DIMSTYLE` | 0 | 28 | 0 | 0 | dwg-ellissi-2018 58: 49, 289; dwg-ellissi-2018 59: 41, 42, 43, 44, 49, 50, 73, 74, 140, 141, 143, 147, 171, 271, 272, 274, 278, 283, 289; dwg-polilinee-reti-2018 58: 49, 289; dwg-polilinee-reti-2018 59: 41, 42, 43, 44, 49, 50, 73, 74, 140, 141, 143, 147, 171, 271, 272, 274, 278, 283, 289 |
| `ELLIPSE` | 16 | 1 | 0 | 0 | dwg-ellissi-2018 9F: 440 |
| `MLINESTYLE` | 0 | 14 | 0 | 0 | dwg-ellissi-2018 60: 62, 420; dwg-polilinee-reti-2018 60: 62, 420; dwg-stile-tabella-allineamento-2018 60: 62, 420; dwg-stile-tabella-base-2018 60: 62, 420 |
| `POLYLINE` | 4 | 2 | 0 | 0 | dwg-polilinee-reti-2018 93: 71, 72; dwg-polilinee-reti-2018 9F: 71, 72 |
| `SECTION` | 0 | 0 | 14 | 14 |  |
| `SEQEND` | 0 | 0 | 6 | 4 |  |
| `TABLE` | 122 | 4 | 0 | 0 | dwg-ellissi-2018 8: 1000, 1001, 1071; dwg-polilinee-reti-2018 8: 1000, 1001, 1071; dwg-polilinee-reti-2018 2: 330; dwg-stile-tabella-base-2018 8: 1000, 1001, 1071 |
| `TABLESTYLE` | 0 | 26 | 0 | 0 | dwg-ellissi-2018 65: 1, 7, 40, 41, 62, 63, 64, 65, 66, 67, 68, 69, 90, 91, 140, 170, 274, 275, 276, 277, 278, 279, 283, 284, 285, 286, 287, 288, 289; dwg-polilinee-reti-2018 65: 1, 7, 40, 41, 62, 63, 64, 65, 66, 67, 68, 69, 90, 91, 140, 170, 274, 275, 276, 277, 278, 279, 283, 284, 285, 286, 287, 288, 289; dwg-stile-tabella-allineamento-2018 8D: 1, 7, 40, 41, 62, 63, 64, 65, 66, 67, 68, 69, 90, 91, 140, 170, 274, 275, 276, 277, 278, 279, 283, 284, 285, 286, 287, 288, 289; dwg-stile-tabella-allineamento-2018 65: 1, 7, 40, 41, 62, 63, 64, 65, 66, 67, 68, 69, 90, 91, 140, 170, 274, 275, 276, 277, 278, 279, 283, 284, 285, 286, 287, 288, 289 |
| `VERTEX` | 0 | 0 | 316 | 0 |  |
| `VISUALSTYLE` | 0 | 336 | 0 | 0 | dwg-ellissi-2018 2F: 40, 62, 70, 90, 176, 290, 420; dwg-ellissi-2018 2E: 40, 62, 70, 90, 176, 290, 420; dwg-ellissi-2018 35: 40, 62, 70, 90, 176, 290, 420; dwg-ellissi-2018 39: 40, 62, 70, 90, 176, 290, 420 |
| `VPORT` | 0 | 14 | 0 | 0 | dwg-ellissi-2018 57: 281; dwg-polilinee-reti-2018 57: 281; dwg-stile-tabella-allineamento-2018 57: 281; dwg-stile-tabella-base-2018 57: 281 |
| `XRECORD` | 266 | 0 | 14 | 14 |  |

Tutti uguali: `ACDBDICTIONARYWDFLT`, `ACDBPLACEHOLDER`, `APPID`, `DICTIONARYVAR`, `ENDBLK`, `INSERT`, `LAYER`, `LAYOUT`, `LTYPE`, `MATERIAL`, `MLEADERSTYLE`, `SCALE`, `STYLE`.
