# Scrittura: tabella per tipo di oggetto

Scritto dalla CI. Per ogni scrittore e fonte, la somma su tutti i file riscritti: per tipo, gli oggetti del DXF che il lettore fa dal DWG originale e come tornano dopo la riscrittura (uguali / quasi o con codici in più / diversi / persi), riletti con ciascuna libreria.

## ACadSharp, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| ACDBDICTIONARYWDFLT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| APPID | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| BLOCK | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| BLOCK_RECORD | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| DICTIONARY | 42: 33 / 0 / 3 / 6 | 96: 77 / 0 / 15 / 4 |
| DICTIONARYVAR | 21: 21 / 0 / 0 / 0 | 21: 21 / 0 / 0 / 0 |
| DIMSTYLE | 6: 6 / 0 / 0 / 0 | 6: 0 / 0 / 6 / 0 |
| ENDBLK | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| LAYER | 33: 33 / 0 / 0 / 0 | 33: 0 / 0 / 33 / 0 |
| LAYOUT | 9: 0 / 0 / 9 / 0 | 9: 0 / 0 / 9 / 0 |
| LTYPE | 12: 12 / 0 / 0 / 0 | 12: 12 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| MLEADERSTYLE | 3: 3 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| MLINESTYLE | 3: 1 / 0 / 2 / 0 | 3: 1 / 0 / 2 / 0 |
| POLYLINE | 30: 30 / 0 / 0 / 0 | 30: 27 / 0 / 3 / 0 |
| SCALE | 51: 51 / 0 / 0 / 0 | 51: 51 / 0 / 0 / 0 |
| SEQEND | 30: 30 / 0 / 0 / 0 | 30: 27 / 0 / 3 / 0 |
| STYLE | 6: 6 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| TABLE | 27: 27 / 0 / 0 / 0 | 27: 27 / 0 / 0 / 0 |
| TABLESTYLE | 3: 3 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| VERTEX | 438: 423 / 0 / 15 / 0 | 438: 423 / 0 / 15 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 72: 2 / 0 / 70 / 0 |
| VPORT | 3: 3 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| XRECORD | 15: 15 / 0 / 0 / 0 | 97: 93 / 0 / 0 / 4 |

## ACadSharp, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| ACDBDICTIONARYWDFLT | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 3 / 0 |
| ACDBPLACEHOLDER | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 0 / 3 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| APPID | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| BLOCK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| BLOCK_RECORD | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| DICTIONARY | 42: 27 / 0 / 3 / 6 | 96: 45 / 0 / 15 / 0 |
| DICTIONARYVAR | 21: 21 / 0 / 0 / 0 | 21: 21 / 0 / 0 / 0 |
| DIMSTYLE | 6: 3 / 0 / 3 / 0 | 6: 0 / 0 / 6 / 0 |
| ENDBLK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| LAYER | 33: 33 / 0 / 0 / 0 | 33: 0 / 0 / 33 / 0 |
| LAYOUT | 9: 0 / 0 / 9 / 0 | 9: 0 / 0 / 9 / 0 |
| LTYPE | 12: 12 / 0 / 0 / 0 | 12: 12 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 9: 0 / 0 / 9 / 0 |
| MLEADERSTYLE | 3: 2 / 0 / 1 / 0 | 3: 0 / 0 / 3 / 0 |
| MLINESTYLE | 3: 1 / 0 / 2 / 0 | 3: 1 / 0 / 2 / 0 |
| POLYLINE | 30: 30 / 0 / 0 / 0 | 30: 27 / 0 / 3 / 0 |
| SCALE | 51: 51 / 0 / 0 / 0 | 51: 51 / 0 / 0 / 0 |
| SEQEND | 30: 30 / 0 / 0 / 0 | 30: 18 / 0 / 12 / 0 |
| STYLE | 6: 6 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| TABLE | 27: 27 / 0 / 0 / 0 | 27: 27 / 0 / 0 / 0 |
| TABLESTYLE | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| VERTEX | 438: 132 / 0 / 306 / 0 | 438: 132 / 0 / 306 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 72: 0 / 0 / 72 / 0 |
| VPORT | 3: 3 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| XRECORD | 15: 3 / 0 / 0 / 0 | 97: 57 / 0 / 0 / 0 |

## LibreDWG, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBDICTIONARYWDFLT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| APPID | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| BLOCK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| BLOCK_RECORD | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| DICTIONARY | 42: 42 / 0 / 0 / 0 | 96: 96 / 0 / 0 / 0 |
| DICTIONARYVAR | 21: 21 / 0 / 0 / 0 | 21: 21 / 0 / 0 / 0 |
| DIMSTYLE | 6: 6 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| ENDBLK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| LAYER | 33: 33 / 0 / 0 / 0 | 33: 33 / 0 / 0 / 0 |
| LAYOUT | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| LTYPE | 12: 12 / 0 / 0 / 0 | 12: 12 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| MLEADERSTYLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| MLINESTYLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| POLYLINE | 30: 30 / 0 / 0 / 0 | 30: 30 / 0 / 0 / 0 |
| SCALE | 51: 51 / 0 / 0 / 0 | 51: 51 / 0 / 0 / 0 |
| SEQEND | 30: 30 / 0 / 0 / 0 | 30: 20 / 0 / 10 / 0 |
| STYLE | 6: 6 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| TABLE | 27: 27 / 0 / 0 / 0 | 27: 27 / 0 / 0 / 0 |
| TABLESTYLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| VERTEX | 438: 438 / 0 / 0 / 0 | 438: 438 / 0 / 0 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 72: 72 / 0 / 0 / 0 |
| VPORT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| XRECORD | 15: 15 / 0 / 0 / 0 | 97: 97 / 0 / 0 / 0 |

## LibreDWG, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| ACDBDICTIONARYWDFLT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 3 / 0 |
| APPID | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| BLOCK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| BLOCK_RECORD | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| DICTIONARY | 42: 33 / 0 / 3 / 0 | 96: 54 / 3 / 3 / 0 |
| DICTIONARYVAR | 21: 21 / 0 / 0 / 0 | 21: 21 / 0 / 0 / 0 |
| DIMSTYLE | 6: 0 / 0 / 3 / 3 | 6: 0 / 0 / 6 / 0 |
| ENDBLK | 9: 9 / 0 / 0 / 0 | 9: 6 / 0 / 3 / 0 |
| LAYER | 33: 33 / 0 / 0 / 0 | 33: 33 / 0 / 0 / 0 |
| LAYOUT | 9: 8 / 0 / 1 / 0 | 9: 8 / 0 / 1 / 0 |
| LTYPE | 12: 12 / 0 / 0 / 0 | 12: 12 / 0 / 0 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| MLEADERSTYLE | 3: 2 / 0 / 1 / 0 | 3: 2 / 0 / 1 / 0 |
| MLINESTYLE | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| POLYLINE | 30: 30 / 0 / 0 / 0 | 30: 27 / 0 / 3 / 0 |
| SCALE | 51: 51 / 0 / 0 / 0 | 51: 51 / 0 / 0 / 0 |
| SEQEND | 30: 30 / 0 / 0 / 0 | 30: 20 / 0 / 10 / 0 |
| STYLE | 6: 6 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| TABLE | 27: 24 / 0 / 3 / 0 | 27: 27 / 0 / 0 / 0 |
| TABLESTYLE | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| VERTEX | 438: 132 / 0 / 306 / 0 | 438: 132 / 0 / 306 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 72: 0 / 0 / 72 / 0 |
| VPORT | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| XRECORD | 15: 3 / 0 / 0 / 0 | 97: 57 / 0 / 0 / 0 |
