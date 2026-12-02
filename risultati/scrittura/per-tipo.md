# Scrittura: tabella per tipo di oggetto

Scritto dalla CI. Per ogni scrittore e fonte, la somma su tutti i file riscritti: per tipo, gli oggetti del DXF che il lettore fa dal DWG originale e come tornano dopo la riscrittura (uguali / quasi o con codici in più / diversi / persi), riletti con ciascuna libreria.

## ACadSharp, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|

## ACadSharp, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|

## LibreDWG, da DWG

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| 3DFACE | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| 3DSOLID | 24: 24 / 0 / 0 / 0 | 24: 24 / 0 / 0 / 0 |
| ACAD_EVALUATION_GRAPH | 0: 0 / 0 / 0 / 0 | 24: 24 / 0 / 0 / 0 |
| ACAD_TABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| ACDBDICTIONARYWDFLT | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| ACDB_TEXTOBJECTCONTEXTDATA_CLASS | 0: 0 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| ACSH_BOX_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_CONE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_CYLINDER_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_EXTRUSION_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_HISTORY_CLASS | 0: 0 / 0 / 0 / 0 | 24: 24 / 0 / 0 / 0 |
| ACSH_REVOLVE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_SPHERE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| APPID | 194: 194 / 0 / 0 / 0 | 194: 194 / 0 / 0 / 0 |
| ARC | 50: 50 / 0 / 0 / 0 | 50: 34 / 0 / 16 / 0 |
| ARC_DIMENSION | 3: 2 / 0 / 1 / 0 | 3: 2 / 0 / 1 / 0 |
| ATTDEF | 32: 32 / 0 / 0 / 0 | 32: 23 / 0 / 9 / 0 |
| ATTRIB | 49: 49 / 0 / 0 / 0 | 49: 36 / 0 / 13 / 0 |
| BLOCK | 291: 288 / 0 / 0 / 3 | 291: 195 / 0 / 96 / 0 |
| BLOCK_RECORD | 291: 288 / 0 / 0 / 3 | 291: 288 / 0 / 3 / 0 |
| CIRCLE | 98: 98 / 0 / 0 / 0 | 98: 66 / 0 / 32 / 0 |
| DICTIONARY | 839: 839 / 0 / 0 / 0 | 1765: 1765 / 0 / 0 / 0 |
| DICTIONARYVAR | 376: 376 / 0 / 0 / 0 | 376: 376 / 0 / 0 / 0 |
| DIMASSOC | 0: 0 / 0 / 0 / 0 | 42: 42 / 0 / 0 / 0 |
| DIMENSION | 75: 75 / 0 / 0 / 0 | 75: 53 / 0 / 22 / 0 |
| DIMSTYLE | 116: 116 / 0 / 0 / 0 | 110: 110 / 0 / 0 / 0 |
| ENDBLK | 291: 288 / 0 / 0 / 3 | 291: 195 / 0 / 96 / 0 |
| FIELD | 12: 12 / 0 / 0 / 0 | 12: 12 / 0 / 0 / 0 |
| FIELDLIST | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| GROUP | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| HATCH | 30: 30 / 0 / 0 / 0 | 30: 20 / 0 / 10 / 0 |
| INSERT | 108: 108 / 0 / 0 / 0 | 108: 72 / 0 / 36 / 0 |
| LAYER | 157: 157 / 0 / 0 / 0 | 169: 169 / 0 / 0 / 0 |
| LAYOUT | 159: 156 / 0 / 3 / 0 | 159: 159 / 0 / 0 / 0 |
| LEADER | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| LINE | 300362: 362 / 0 / 0 / 300000 | 300362: 253 / 0 / 109 / 300000 |
| LTYPE | 180: 180 / 0 / 0 / 0 | 186: 186 / 0 / 0 / 0 |
| LWPOLYLINE | 86: 86 / 0 / 0 / 0 | 86: 58 / 0 / 28 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 156: 156 / 0 / 0 / 0 |
| MLEADERSTYLE | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| MLINE | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| MLINESTYLE | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| MTEXT | 137: 137 / 0 / 0 / 0 | 137: 137 / 0 / 0 / 0 |
| MULTILEADER | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| POINT | 255: 255 / 0 / 0 / 0 | 255: 170 / 0 / 85 / 0 |
| RAY | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| REGION | 9: 9 / 0 / 0 / 0 | 9: 9 / 0 / 0 / 0 |
| SCALE | 884: 884 / 0 / 0 / 0 | 884: 884 / 0 / 0 / 0 |
| SEQEND | 15: 15 / 0 / 0 / 0 | 15: 10 / 0 / 5 / 0 |
| SOLID | 159: 159 / 0 / 0 / 0 | 159: 106 / 0 / 53 / 0 |
| SORTENTSTABLE | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| STYLE | 131: 131 / 0 / 0 / 0 | 131: 131 / 0 / 0 / 0 |
| TABLE | 468: 465 / 0 / 3 / 0 | 468: 468 / 0 / 0 / 0 |
| TABLEGEOMETRY | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| TABLESTYLE | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| TEXT | 106: 106 / 0 / 0 / 0 | 106: 72 / 0 / 34 / 0 |
| UCS | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| VIEWPORT | 24: 24 / 0 / 0 / 0 | 24: 22 / 0 / 2 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 1248: 1248 / 0 / 0 / 0 |
| VPORT | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| WIPEOUT | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| WIPEOUTVARIABLES | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| XLINE | 6: 6 / 0 / 0 / 0 | 6: 4 / 0 / 2 / 0 |
| XRECORD | 314: 314 / 0 / 0 / 0 | 1726: 1726 / 0 / 0 / 0 |

## LibreDWG, da DXF

| Tipo | Riletto da ACadSharp: oggetti: uguali / quasi / diversi / persi | Riletto da LibreDWG: oggetti: uguali / quasi / diversi / persi |
|---|---|---|
| 3DFACE | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| 3DSOLID | 24: 0 / 0 / 0 / 24 | 24: 16 / 0 / 8 / 0 |
| ACAD_EVALUATION_GRAPH | 0: 0 / 0 / 0 / 0 | 24: 18 / 0 / 6 / 0 |
| ACAD_TABLE | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 3 / 0 |
| ACDBDETAILVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 52: 0 / 0 / 52 / 0 |
| ACDBDICTIONARYWDFLT | 52: 49 / 0 / 0 / 3 | 52: 52 / 0 / 0 / 0 |
| ACDBPLACEHOLDER | 52: 49 / 0 / 0 / 3 | 52: 52 / 0 / 0 / 0 |
| ACDBSECTIONVIEWSTYLE | 0: 0 / 0 / 0 / 0 | 52: 0 / 0 / 52 / 0 |
| ACDB_TEXTOBJECTCONTEXTDATA_CLASS | 0: 0 / 0 / 0 / 0 | 6: 6 / 0 / 0 / 0 |
| ACSH_BOX_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_CONE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| ACSH_CYLINDER_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_EXTRUSION_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_HISTORY_CLASS | 0: 0 / 0 / 0 / 0 | 24: 24 / 0 / 0 / 0 |
| ACSH_REVOLVE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| ACSH_SPHERE_CLASS | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 3 |
| APPID | 194: 193 / 0 / 0 / 0 | 194: 193 / 0 / 0 / 0 |
| ARC | 50: 32 / 0 / 18 / 0 | 50: 22 / 0 / 28 / 0 |
| ARC_DIMENSION | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| ATTDEF | 32: 27 / 0 / 3 / 0 | 32: 16 / 0 / 14 / 0 |
| ATTRIB | 49: 0 / 0 / 1 / 44 | 49: 26 / 0 / 19 / 0 |
| BLOCK | 291: 204 / 0 / 84 / 3 | 291: 129 / 0 / 162 / 0 |
| BLOCK_RECORD | 291: 246 / 0 / 42 / 3 | 291: 246 / 0 / 45 / 0 |
| CIRCLE | 98: 89 / 0 / 0 / 9 | 98: 66 / 0 / 32 / 0 |
| DICTIONARY | 839: 605 / 0 / 49 / 63 | 1765: 1029 / 52 / 52 / 0 |
| DICTIONARYVAR | 376: 355 / 0 / 0 / 21 | 376: 376 / 0 / 0 / 0 |
| DIMASSOC | 0: 0 / 0 / 0 / 0 | 42: 42 / 0 / 0 / 0 |
| DIMENSION | 75: 0 / 0 / 75 / 0 | 75: 0 / 47 / 28 / 0 |
| DIMSTYLE | 116: 0 / 0 / 58 / 52 | 110: 0 / 0 / 110 / 0 |
| ENDBLK | 291: 288 / 0 / 0 / 3 | 291: 195 / 0 / 96 / 0 |
| FIELD | 12: 0 / 0 / 0 / 12 | 12: 0 / 0 / 0 / 12 |
| FIELDLIST | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 3 / 0 |
| GROUP | 3: 0 / 0 / 0 / 3 | 3: 3 / 0 / 0 / 0 |
| HATCH | 30: 3 / 0 / 27 / 0 | 30: 14 / 0 / 16 / 0 |
| INSERT | 108: 76 / 0 / 32 / 0 | 108: 60 / 0 / 48 / 0 |
| LAYER | 157: 157 / 0 / 0 / 0 | 169: 169 / 0 / 0 / 0 |
| LAYOUT | 159: 130 / 0 / 20 / 9 | 159: 140 / 0 / 19 / 0 |
| LEADER | 3: 0 / 0 / 3 / 0 | 3: 0 / 0 / 3 / 0 |
| LINE | 300362: 94 / 0 / 263 / 300003 | 300362: 65 / 0 / 295 / 300000 |
| LTYPE | 180: 180 / 0 / 0 / 0 | 186: 180 / 0 / 6 / 0 |
| LWPOLYLINE | 86: 86 / 0 / 0 / 0 | 86: 58 / 0 / 28 / 0 |
| MATERIAL | 0: 0 / 0 / 0 / 0 | 156: 156 / 0 / 0 / 0 |
| MLEADERSTYLE | 52: 33 / 0 / 16 / 3 | 52: 35 / 0 / 17 / 0 |
| MLINE | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| MLINESTYLE | 52: 0 / 0 / 49 / 3 | 52: 0 / 0 / 52 / 0 |
| MTEXT | 137: 10 / 0 / 117 / 6 | 137: 10 / 0 / 123 / 0 |
| MULTILEADER | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 3 / 0 |
| POINT | 255: 3 / 0 / 252 / 0 | 255: 2 / 0 / 253 / 0 |
| RAY | 3: 3 / 0 / 0 / 0 | 3: 2 / 0 / 1 / 0 |
| REGION | 9: 0 / 0 / 0 / 9 | 9: 6 / 0 / 3 / 0 |
| SCALE | 884: 833 / 0 / 0 / 51 | 884: 884 / 0 / 0 / 0 |
| SEQEND | 15: 1 / 0 / 0 / 14 | 15: 10 / 0 / 5 / 0 |
| SOLID | 159: 30 / 0 / 129 / 0 | 159: 20 / 0 / 139 / 0 |
| SORTENTSTABLE | 3: 0 / 0 / 0 / 3 | 3: 3 / 0 / 0 / 0 |
| STYLE | 131: 110 / 0 / 21 / 0 | 131: 110 / 0 / 21 / 0 |
| TABLE | 468: 410 / 0 / 58 / 0 | 468: 462 / 0 / 6 / 0 |
| TABLEGEOMETRY | 0: 0 / 0 / 0 / 0 | 3: 0 / 0 / 0 / 0 |
| TABLESTYLE | 52: 0 / 0 / 49 / 3 | 52: 0 / 0 / 52 / 0 |
| TEXT | 106: 97 / 0 / 3 / 6 | 106: 72 / 0 / 34 / 0 |
| UCS | 3: 3 / 0 / 0 / 0 | 3: 3 / 0 / 0 / 0 |
| VIEWPORT | 24: 21 / 0 / 3 / 0 | 24: 0 / 0 / 24 / 0 |
| VISUALSTYLE | 0: 0 / 0 / 0 / 0 | 1248: 0 / 0 / 1248 / 0 |
| VPORT | 52: 52 / 0 / 0 / 0 | 52: 52 / 0 / 0 / 0 |
| WIPEOUT | 3: 0 / 0 / 0 / 3 | 3: 0 / 0 / 3 / 0 |
| WIPEOUTVARIABLES | 3: 0 / 0 / 0 / 3 | 3: 3 / 0 / 0 / 0 |
| XLINE | 6: 6 / 0 / 0 / 0 | 6: 4 / 0 / 2 / 0 |
| XRECORD | 314: 73 / 0 / 3 / 3 | 1726: 1012 / 0 / 3 / 0 |
