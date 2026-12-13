# Scrittura: tabella per tipo di oggetto

Scritto dalla CI. Per ogni scrittore e fonte, la somma su tutti i file riscritti: per tipo, gli oggetti del DXF che il lettore fa dal DWG originale e come tornano dopo la riscrittura (uguali / quasi o con codici in più / diversi / persi), riletti con ciascuna libreria.

## ACadSharp, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 0 / 23 |
| ACDBDICTIONARYWDFLT | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 0 / 23 |
| APPID | 74: 74 / 0 / 0 / 0 | 74: 74 / 0 / 0 / 0 |
| BLOCK | 75: 75 / 0 / 0 / 0 | 75: 75 / 0 / 0 / 0 |
| BLOCK_RECORD | 75: 75 / 0 / 0 / 0 | 75: 75 / 0 / 0 / 0 |
| DICTIONARY | 317: 248 / 0 / 23 / 46 | 621: 490 / 0 / 115 / 16 |
| DICTIONARYVAR | 161: 161 / 0 / 0 / 0 | 161: 161 / 0 / 0 / 0 |
| DIMSTYLE | 46: 46 / 0 / 0 / 0 | 46: 0 / 0 / 46 / 0 |
| ELLIPSE | 54: 54 / 0 / 0 / 0 | 54: 51 / 0 / 3 / 0 |
| ENDBLK | 75: 75 / 0 / 0 / 0 | 75: 75 / 0 / 0 / 0 |
| INSERT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| LAYER | 113: 113 / 0 / 0 / 0 | 113: 0 / 0 / 113 / 0 |
| LAYOUT | 69: 0 / 0 / 69 / 0 | 69: 0 / 0 / 69 / 0 |
| LTYPE | 78: 78 / 0 / 0 / 0 | 78: 78 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 69: 69 / 0 / 0 / 0 |
| MLEADERSTYLE | 23: 23 / 0 / 0 / 0 | 23: 0 / 0 / 23 / 0 |
| MLINESTYLE | 23: 15 / 0 / 8 / 0 | 23: 15 / 0 / 8 / 0 |
| POLYLINE | 18: 18 / 0 / 0 / 0 | 18: 18 / 0 / 0 / 0 |
| SCALE | 391: 391 / 0 / 0 / 0 | 391: 391 / 0 / 0 / 0 |
| SEQEND | 18: 18 / 0 / 0 / 0 | 18: 18 / 0 / 0 / 0 |
| SORTENTSTABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| SPLINE | 51: 51 / 0 / 0 / 0 | 51: 48 / 0 / 3 / 0 |
| STYLE | 60: 60 / 0 / 0 / 0 | 60: 60 / 0 / 0 / 0 |
| TABLE | 207: 207 / 0 / 0 / 0 | 207: 207 / 0 / 0 / 0 |
| TABLESTYLE | 37: 37 / 0 / 0 / 0 | 37: 0 / 0 / 37 / 0 |
| VERTEX | 948: 948 / 0 / 0 / 0 | 948: 945 / 0 / 3 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 552: 8 / 0 / 544 / 0 |
| VPORT | 23: 23 / 0 / 0 / 0 | 23: 0 / 0 / 23 / 0 |
| XRECORD | 71: 71 / 0 / 0 / 0 | 597: 581 / 0 / 0 / 16 |

## ACadSharp, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 0 / 23 |
| ACDBDICTIONARYWDFLT | 23: 0 / 0 / 0 / 23 | 23: 0 / 0 / 23 / 0 |
| ACDBPLACEHOLDER | 23: 0 / 0 / 0 / 23 | 23: 0 / 0 / 0 / 23 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 0 / 23 |
| APPID | 74: 72 / 0 / 0 / 0 | 74: 72 / 0 / 0 / 0 |
| BLOCK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| BLOCK_RECORD | 75: 75 / 0 / 0 / 0 | 75: 75 / 0 / 0 / 0 |
| DICTIONARY | 317: 224 / 0 / 23 / 46 | 621: 362 / 0 / 115 / 0 |
| DICTIONARYVAR | 161: 161 / 0 / 0 / 0 | 161: 161 / 0 / 0 / 0 |
| DIMSTYLE | 46: 23 / 0 / 23 / 0 | 46: 0 / 0 / 46 / 0 |
| ELLIPSE | 54: 54 / 0 / 0 / 0 | 54: 34 / 0 / 20 / 0 |
| ENDBLK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| INSERT | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| LAYER | 113: 113 / 0 / 0 / 0 | 113: 0 / 0 / 113 / 0 |
| LAYOUT | 69: 0 / 0 / 69 / 0 | 69: 0 / 0 / 69 / 0 |
| LTYPE | 78: 78 / 0 / 0 / 0 | 78: 78 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 69: 0 / 0 / 69 / 0 |
| MLEADERSTYLE | 23: 19 / 0 / 4 / 0 | 23: 0 / 0 / 23 / 0 |
| MLINESTYLE | 23: 15 / 0 / 8 / 0 | 23: 15 / 0 / 8 / 0 |
| POLYLINE | 18: 18 / 0 / 0 / 0 | 18: 18 / 0 / 0 / 0 |
| SCALE | 391: 391 / 0 / 0 / 0 | 391: 391 / 0 / 0 / 0 |
| SEQEND | 18: 18 / 0 / 0 / 0 | 18: 12 / 0 / 6 / 0 |
| SORTENTSTABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| SPLINE | 51: 37 / 0 / 14 / 0 | 51: 22 / 0 / 29 / 0 |
| STYLE | 60: 60 / 0 / 0 / 0 | 60: 60 / 0 / 0 / 0 |
| TABLE | 207: 206 / 0 / 1 / 0 | 207: 206 / 0 / 1 / 0 |
| TABLESTYLE | 37: 0 / 0 / 37 / 0 | 37: 0 / 0 / 37 / 0 |
| VERTEX | 948: 945 / 0 / 3 / 0 | 948: 927 / 0 / 21 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 552: 0 / 0 / 552 / 0 |
| VPORT | 23: 23 / 0 / 0 / 0 | 23: 0 / 0 / 23 / 0 |
| XRECORD | 71: 23 / 0 / 0 / 0 | 597: 437 / 0 / 0 / 0 |

## LibreDWG, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBDICTIONARYWDFLT | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| APPID | 74: 74 / 0 / 0 / 0 | 74: 74 / 0 / 0 / 0 |
| BLOCK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| BLOCK_RECORD | 75: 75 / 0 / 0 / 0 | 75: 75 / 0 / 0 / 0 |
| DICTIONARY | 317: 317 / 0 / 0 / 0 | 621: 621 / 0 / 0 / 0 |
| DICTIONARYVAR | 161: 161 / 0 / 0 / 0 | 161: 161 / 0 / 0 / 0 |
| DIMSTYLE | 46: 46 / 0 / 0 / 0 | 46: 46 / 0 / 0 / 0 |
| ELLIPSE | 54: 54 / 0 / 0 / 0 | 54: 36 / 0 / 18 / 0 |
| ENDBLK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| INSERT | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| LAYER | 113: 113 / 0 / 0 / 0 | 113: 113 / 0 / 0 / 0 |
| LAYOUT | 69: 69 / 0 / 0 / 0 | 69: 69 / 0 / 0 / 0 |
| LTYPE | 78: 78 / 0 / 0 / 0 | 78: 78 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 69: 69 / 0 / 0 / 0 |
| MLEADERSTYLE | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| MLINESTYLE | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| POLYLINE | 18: 18 / 0 / 0 / 0 | 18: 18 / 0 / 0 / 0 |
| SCALE | 391: 391 / 0 / 0 / 0 | 391: 391 / 0 / 0 / 0 |
| SEQEND | 18: 18 / 0 / 0 / 0 | 18: 12 / 0 / 6 / 0 |
| SORTENTSTABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| SPLINE | 51: 51 / 0 / 0 / 0 | 51: 36 / 0 / 15 / 0 |
| STYLE | 60: 60 / 0 / 0 / 0 | 60: 60 / 0 / 0 / 0 |
| TABLE | 207: 207 / 0 / 0 / 0 | 207: 207 / 0 / 0 / 0 |
| TABLESTYLE | 37: 37 / 0 / 0 / 0 | 37: 37 / 0 / 0 / 0 |
| VERTEX | 948: 948 / 0 / 0 / 0 | 948: 931 / 0 / 17 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 552: 552 / 0 / 0 / 0 |
| VPORT | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| XRECORD | 71: 71 / 0 / 0 / 0 | 597: 597 / 0 / 0 / 0 |

## LibreDWG, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 23 / 0 |
| ACDBDICTIONARYWDFLT | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 23: 0 / 0 / 23 / 0 |
| APPID | 74: 72 / 0 / 0 / 0 | 74: 72 / 0 / 0 / 0 |
| BLOCK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| BLOCK_RECORD | 75: 69 / 0 / 6 / 0 | 75: 69 / 0 / 6 / 0 |
| DICTIONARY | 317: 270 / 0 / 23 / 0 | 621: 417 / 37 / 23 / 0 |
| DICTIONARYVAR | 161: 161 / 0 / 0 / 0 | 161: 161 / 0 / 0 / 0 |
| DIMSTYLE | 46: 0 / 0 / 23 / 23 | 46: 0 / 0 / 46 / 0 |
| ELLIPSE | 54: 51 / 0 / 3 / 0 | 54: 34 / 0 / 20 / 0 |
| ENDBLK | 75: 75 / 0 / 0 / 0 | 75: 28 / 0 / 47 / 0 |
| INSERT | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| LAYER | 113: 113 / 0 / 0 / 0 | 113: 113 / 0 / 0 / 0 |
| LAYOUT | 69: 65 / 0 / 4 / 0 | 69: 65 / 0 / 4 / 0 |
| LTYPE | 78: 78 / 0 / 0 / 0 | 78: 78 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 69: 69 / 0 / 0 / 0 |
| MLEADERSTYLE | 23: 19 / 0 / 4 / 0 | 23: 19 / 0 / 4 / 0 |
| MLINESTYLE | 23: 0 / 0 / 23 / 0 | 23: 0 / 0 / 23 / 0 |
| POLYLINE | 18: 12 / 0 / 6 / 0 | 18: 18 / 0 / 0 / 0 |
| SCALE | 391: 391 / 0 / 0 / 0 | 391: 391 / 0 / 0 / 0 |
| SEQEND | 18: 0 / 0 / 0 / 18 | 18: 4 / 0 / 2 / 12 |
| SORTENTSTABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| SPLINE | 51: 20 / 0 / 21 / 10 | 51: 18 / 0 / 33 / 0 |
| STYLE | 60: 60 / 0 / 0 / 0 | 60: 60 / 0 / 0 / 0 |
| TABLE | 207: 183 / 0 / 24 / 0 | 207: 206 / 0 / 1 / 0 |
| TABLESTYLE | 37: 0 / 0 / 37 / 0 | 37: 0 / 0 / 37 / 0 |
| VERTEX | 948: 0 / 0 / 0 / 948 | 948: 32 / 0 / 19 / 897 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 552: 0 / 0 / 552 / 0 |
| VPORT | 23: 23 / 0 / 0 / 0 | 23: 23 / 0 / 0 / 0 |
| XRECORD | 71: 23 / 0 / 0 / 0 | 597: 437 / 0 / 0 / 0 |
