# Lettura: tabella per tipo di oggetto

Scritto dalla CI. Somme su tutti i DWG di prova nelle versioni 2010, 2013, 2018; i tipi sono quelli del DXF gemello di AutoCAD. Le colonne sono spiegate in [riepilogo.md](riepilogo.md); «codici» sono i codici di gruppo che più spesso non tornano, con il genere di differenza e il numero di oggetti.

## Confronto

| Tipo | AutoCAD | ACadSharp letti/sconosc./persi | LibreDWG letti/sconosc./persi | non nel DWG | ACadSharp dal DWG ok/in più/diff./persi | LibreDWG dal DWG ok/in più/diff./persi |
|---|---|---|---|---|---|---|
| 3DFACE | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 2/1/0/0 |
| 3DSOLID | 24 | 24/0/0 | 24/0/0 | 0 | 16/0/8/0 | 5/0/19/0 |
| ACAD_EVALUATION_GRAPH | 24 | 0/0/24 | 24/0/0 | 0 | 24/0/0/0 | 24/0/0/0 |
| ACAD_TABLE | 3 | 3/0/0 | 3/0/0 | 0 | 0/0/3/0 | 0/0/3/0 |
| ACDBASSOCPERSSUBENTMANAGER | 3 | 0/3/0 | 0/3/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACDBDETAILVIEWSTYLE | 52 | 0/52/0 | 52/0/0 | 0 | 52/0/0/0 | 18/0/34/0 |
| ACDBDICTIONARYWDFLT | 52 | 52/0/0 | 52/0/0 | 0 | 0/52/0/0 | 52/0/0/0 |
| ACDBPERSSUBENTMANAGER | 3 | 0/3/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACDBPLACEHOLDER | 52 | 52/0/0 | 52/0/0 | 0 | 52/0/0/0 | 52/0/0/0 |
| ACDBSECTIONVIEWSTYLE | 52 | 0/52/0 | 52/0/0 | 0 | 52/0/0/0 | 18/0/34/0 |
| ACDB_TEXTOBJECTCONTEXTDATA_CLASS | 6 | 0/6/0 | 6/0/0 | 0 | 6/0/0/0 | 6/0/0/0 |
| ACSH_BOX_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACSH_CONE_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 0/0/3/0 |
| ACSH_CYLINDER_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACSH_EXTRUSION_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACSH_HISTORY_CLASS | 24 | 0/0/24 | 24/0/0 | 0 | 24/0/0/0 | 24/0/0/0 |
| ACSH_REVOLVE_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| ACSH_SPHERE_CLASS | 3 | 0/0/3 | 3/0/0 | 0 | 3/0/0/0 | 0/0/3/0 |
| APPID | 194 | 193/0/0 | 193/0/0 | 1 | 193/0/0/0 | 193/0/0/0 |
| ARC | 50 | 50/0/0 | 50/0/0 | 0 | 50/0/0/0 | 34/16/0/0 |
| ARC_DIMENSION | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 2/0/1/0 |
| ATTDEF | 32 | 30/0/0 | 30/0/0 | 2 | 28/0/2/0 | 16/8/6/0 |
| ATTRIB | 49 | 45/0/0 | 45/0/0 | 4 | 41/0/4/0 | 26/13/6/0 |
| BLOCK | 291 | 291/0/0 | 291/0/0 | 0 | 0/270/21/0 | 195/96/0/0 |
| BLOCK_RECORD | 291 | 291/0/0 | 291/0/0 | 0 | 291/0/0/0 | 291/0/0/0 |
| CELLSTYLEMAP | 52 | 0/0/0 | 0/0/0 | 52 | 0/0/0/0 | 0/0/0/0 |
| CIRCLE | 98 | 98/0/0 | 98/0/0 | 0 | 95/3/0/0 | 66/32/0/0 |
| DICTIONARY | 1746 | 1133/0/0 | 1133/0/0 | 613 | 1133/0/0/0 | 1029/0/104/0 |
| DICTIONARYVAR | 376 | 376/0/0 | 376/0/0 | 0 | 376/0/0/0 | 376/0/0/0 |
| DIMASSOC | 42 | 42/0/0 | 42/0/0 | 0 | 42/0/0/0 | 42/0/0/0 |
| DIMENSION | 75 | 75/0/0 | 75/0/0 | 0 | 75/0/0/0 | 51/21/3/0 |
| DIMSTYLE | 110 | 110/0/0 | 110/0/0 | 0 | 110/0/0/0 | 0/0/110/0 |
| ENDBLK | 291 | 291/0/0 | 291/0/0 | 0 | 291/0/0/0 | 195/96/0/0 |
| FIELD | 12 | 12/0/0 | 12/0/0 | 0 | 12/0/0/0 | 12/0/0/0 |
| FIELDLIST | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| GROUP | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| HATCH | 30 | 30/0/0 | 30/0/0 | 0 | 24/0/6/0 | 18/9/3/0 |
| INSERT | 108 | 108/0/0 | 108/0/0 | 0 | 108/0/0/0 | 72/36/0/0 |
| LARGE_RADIAL_DIMENSION | 3 | 0/3/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| LAYER | 169 | 169/0/0 | 169/0/0 | 0 | 169/0/0/0 | 150/0/19/0 |
| LAYOUT | 159 | 159/0/0 | 159/0/0 | 0 | 0/0/159/0 | 140/0/19/0 |
| LEADER | 3 | 3/0/0 | 3/0/0 | 0 | 0/0/3/0 | 0/0/3/0 |
| LINE | 300362 | 300360/0/0 | 300360/0/0 | 2 | 300351/9/0/0 | 200251/100109/0/0 |
| LTYPE | 186 | 186/0/0 | 186/0/0 | 0 | 186/0/0/0 | 180/0/6/0 |
| LWPOLYLINE | 86 | 86/0/0 | 86/0/0 | 0 | 80/6/0/0 | 58/28/0/0 |
| MATERIAL | 156 | 156/0/0 | 156/0/0 | 0 | 156/0/0/0 | 156/0/0/0 |
| MLEADERSTYLE | 52 | 52/0/0 | 52/0/0 | 0 | 35/0/17/0 | 35/0/17/0 |
| MLINE | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 2/1/0/0 |
| MLINESTYLE | 52 | 52/0/0 | 52/0/0 | 0 | 52/0/0/0 | 52/0/0/0 |
| MTEXT | 137 | 133/0/0 | 133/0/0 | 4 | 129/0/4/0 | 82/0/51/0 |
| MULTILEADER | 3 | 3/0/0 | 3/0/0 | 0 | 2/0/1/0 | 0/0/3/0 |
| POINT | 255 | 255/0/0 | 255/0/0 | 0 | 255/0/0/0 | 170/85/0/0 |
| RAY | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 2/1/0/0 |
| REGION | 9 | 9/0/0 | 9/0/0 | 0 | 6/0/3/0 | 0/0/9/0 |
| SCALE | 884 | 884/0/0 | 884/0/0 | 0 | 884/0/0/0 | 884/0/0/0 |
| SEQEND | 15 | 15/0/0 | 15/0/0 | 0 | 15/0/0/0 | 10/5/0/0 |
| SOLID | 159 | 159/0/0 | 159/0/0 | 0 | 159/0/0/0 | 106/53/0/0 |
| SORTENTSTABLE | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| STYLE | 131 | 131/0/0 | 131/0/0 | 0 | 131/0/0/0 | 131/0/0/0 |
| TABLE | 468 | 468/0/0 | 468/0/0 | 0 | 468/0/0/0 | 468/0/0/0 |
| TABLECONTENT | 3 | 0/0/0 | 0/0/0 | 3 | 0/0/0/0 | 0/0/0/0 |
| TABLEGEOMETRY | 3 | 0/0/0 | 0/0/0 | 3 | 0/0/0/0 | 0/0/0/0 |
| TABLESTYLE | 52 | 52/0/0 | 52/0/0 | 0 | 0/0/52/0 | 0/0/52/0 |
| TEXT | 106 | 106/0/0 | 106/0/0 | 0 | 106/0/0/0 | 72/34/0/0 |
| UCS | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| VIEWPORT | 24 | 24/0/0 | 24/0/0 | 0 | 24/0/0/0 | 0/0/24/0 |
| VISUALSTYLE | 1248 | 1248/0/0 | 1248/0/0 | 0 | 1248/0/0/0 | 0/0/1248/0 |
| VPORT | 52 | 52/0/0 | 52/0/0 | 0 | 52/0/0/0 | 0/0/52/0 |
| WIPEOUT | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 0/0/3/0 |
| WIPEOUTVARIABLES | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0/0 | 3/0/0/0 |
| XLINE | 6 | 6/0/0 | 6/0/0 | 0 | 6/0/0/0 | 4/2/0/0 |
| XRECORD | 1752 | 1015/0/0 | 1015/0/0 | 737 | 1015/0/0/0 | 1015/0/0/0 |

## ACadSharp

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | dal DWG persi | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3DFACE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 62 in più ×3, 67 in più ×3 | 3 | 0 | 0 | 0 |  |
| 3DSOLID | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 62 in più ×24, 67 in più ×24, 350 diverso ×24, 1 manca ×8 | 16 | 0 | 8 | 0 | 1 manca ×8 |
| ACAD_EVALUATION_GRAPH | 24 | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 24 |  | 24 | 0 | 0 | 0 |  |
| ACAD_TABLE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 manca ×3, 62 in più ×3, 67 in più ×3, 90 diverso ×3 | 0 | 0 | 3 | 0 | 175 diverso ×3, 176 diverso ×3, 171 diverso ×3, 90 diverso ×3 |
| ACDBASSOCPERSSUBENTMANAGER | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACDBDETAILVIEWSTYLE | 52 | 0 | 0 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 52 |  | 52 | 0 | 0 | 0 |  |
| ACDBDICTIONARYWDFLT | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 280 in più ×52 | 0 | 52 | 0 | 0 | 280 in più ×52 |
| ACDBPERSSUBENTMANAGER | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACDBPLACEHOLDER | 52 | 52 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 |  | 52 | 0 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 52 | 0 | 0 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 52 |  | 52 | 0 | 0 | 0 |  |
| ACDB_TEXTOBJECTCONTEXTDATA_CLASS | 6 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |  | 6 | 0 | 0 | 0 |  |
| ACSH_BOX_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACSH_CONE_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACSH_CYLINDER_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACSH_EXTRUSION_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACSH_HISTORY_CLASS | 24 | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 24 |  | 24 | 0 | 0 | 0 |  |
| ACSH_REVOLVE_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACSH_SPHERE_CLASS | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| APPID | 194 | 193 | 0 | 0 | 0 | 1 | 193 | 0 | 0 | 0 | 1 |  | 193 | 0 | 0 | 0 |  |
| ARC | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 47 | 3 | 0 | 39 in più ×50, 210 in più ×47, 220 in più ×47, 230 in più ×47 | 50 | 0 | 0 | 0 |  |
| ARC_DIMENSION | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 12 in più ×3, 16 manca ×3, 17 manca ×3, 22 in più ×3 | 3 | 0 | 0 | 0 |  |
| ATTDEF | 32 | 30 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 30 | 2 | 62 in più ×30, 210 in più ×30, 73 in più ×29, 220 in più ×27 | 28 | 0 | 2 | 0 | 360 diverso ×2 |
| ATTRIB | 49 | 45 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 45 | 4 | 62 in più ×45, 210 in più ×45, 220 in più ×45, 73 in più ×43 | 41 | 0 | 4 | 0 | 360 diverso ×4 |
| BLOCK | 291 | 291 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 291 | 0 | 4 in più ×291, 8 manca ×291, 62 in più ×291, 1 manca ×285 | 0 | 270 | 21 | 0 | 4 in più ×291, 70 diverso ×21 |
| BLOCK_RECORD | 291 | 291 | 0 | 0 | 0 | 0 | 159 | 0 | 0 | 132 | 0 | 340 manca ×132, 102 manca ×51, 331 manca ×51 | 291 | 0 | 0 | 0 |  |
| CELLSTYLEMAP | 52 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 | 52 |  | 0 | 0 | 0 | 0 |  |
| CIRCLE | 98 | 98 | 0 | 0 | 0 | 0 | 0 | 0 | 68 | 30 | 0 | 39 in più ×92, 62 in più ×88, 210 in più ×86, 220 in più ×86 | 95 | 3 | 0 | 0 | 440 in più ×3 |
| DICTIONARY | 1746 | 1133 | 0 | 0 | 0 | 613 | 45 | 0 | 214 | 458 | 1029 | 280 in più ×529, 3 manca ×302, 350 manca ×159, 3 diverso ×156 | 1133 | 0 | 0 | 0 |  |
| DICTIONARYVAR | 376 | 376 | 0 | 0 | 0 | 0 | 376 | 0 | 0 | 0 | 0 |  | 376 | 0 | 0 | 0 |  |
| DIMASSOC | 42 | 42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 42 |  | 42 | 0 | 0 | 0 |  |
| DIMENSION | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 75 | 0 | 12 in più ×75, 22 in più ×75, 32 in più ×75, 41 in più ×75 | 75 | 0 | 0 | 0 |  |
| DIMSTYLE | 110 | 110 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 | 0 | 3 in più ×110, 4 in più ×110, 45 in più ×110, 46 in più ×110 | 110 | 0 | 0 | 0 |  |
| ENDBLK | 291 | 291 | 0 | 0 | 0 | 0 | 184 | 0 | 0 | 107 | 0 | 67 manca ×107 | 291 | 0 | 0 | 0 |  |
| FIELD | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 94 numero ×12, 300 numero ×12, 302 manca ×12, 91 numero ×6 | 12 | 0 | 0 | 0 |  |
| FIELDLIST | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| GROUP | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| HATCH | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 6 | 0 | 67 in più ×30, 62 in più ×27, 63 diverso ×6, 421 diverso ×6 | 24 | 0 | 6 | 0 | 421 diverso ×6, 63 diverso ×6 |
| INSERT | 108 | 108 | 0 | 0 | 0 | 0 | 0 | 0 | 93 | 15 | 0 | 210 in più ×108, 44 in più ×105, 45 in più ×105, 70 in più ×105 | 108 | 0 | 0 | 0 |  |
| LARGE_RADIAL_DIMENSION | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| LAYER | 169 | 169 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 157 | 12 | 347 manca ×157, 390 diverso ×157, 290 in più ×151, 348 manca ×106 | 169 | 0 | 0 | 0 |  |
| LAYOUT | 159 | 159 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 159 | 0 | 6 manca ×159, 70 numero ×159, 331 manca ×58, 102 diverso ×19 | 0 | 0 | 159 | 0 | 6 manca ×159, 360 in più ×19, 102 numero ×19, 102 diverso ×19 |
| LEADER | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 40 diverso ×3, 41 diverso ×3, 62 in più ×3, 67 in più ×3 | 0 | 0 | 3 | 0 | 41 diverso ×3, 40 diverso ×3 |
| LINE | 300362 | 300360 | 0 | 0 | 0 | 2 | 0 | 0 | 335 | 300025 | 2 | 210 in più ×300360, 220 in più ×300360, 230 in più ×300360, 39 in più ×300357 | 300351 | 9 | 0 | 0 | 440 in più ×9 |
| LTYPE | 186 | 186 | 0 | 0 | 0 | 0 | 180 | 0 | 0 | 0 | 6 |  | 186 | 0 | 0 | 0 |  |
| LWPOLYLINE | 86 | 86 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 86 | 0 | 62 in più ×80, 38 in più ×77, 39 in più ×77, 40 in più ×75 | 80 | 6 | 0 | 0 | 440 in più ×6 |
| MATERIAL | 156 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 156 |  | 156 | 0 | 0 | 0 |  |
| MLEADERSTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 298 diverso ×35, 298 in più ×17, 360 diverso ×17 | 35 | 0 | 17 | 0 | 360 diverso ×17 |
| MLINE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 62 in più ×3, 67 in più ×3 | 3 | 0 | 0 | 0 |  |
| MLINESTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 6 diverso ×52 | 52 | 0 | 0 | 0 |  |
| MTEXT | 137 | 133 | 0 | 0 | 0 | 4 | 0 | 0 | 128 | 5 | 4 | 210 in più ×133, 220 in più ×133, 230 in più ×129, 7 in più ×115 | 129 | 0 | 4 | 0 | 360 diverso ×2, 1005 diverso ×2 |
| MULTILEADER | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 62 in più ×3, 67 in più ×3, 90 diverso ×3, 91 diverso ×3 | 2 | 0 | 1 | 0 | 360 diverso ×1 |
| POINT | 255 | 255 | 0 | 0 | 0 | 0 | 0 | 0 | 255 | 0 | 0 | 39 in più ×255, 50 in più ×255, 210 in più ×255, 220 in più ×255 | 255 | 0 | 0 | 0 |  |
| RAY | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 62 in più ×3, 67 in più ×3 | 3 | 0 | 0 | 0 |  |
| REGION | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 3 | 0 | 62 in più ×9, 67 in più ×9, 1 manca ×3 | 6 | 0 | 3 | 0 | 1 manca ×3 |
| SCALE | 884 | 884 | 0 | 0 | 0 | 0 | 884 | 0 | 0 | 0 | 0 |  | 884 | 0 | 0 | 0 |  |
| SEQEND | 15 | 15 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 0 | 0 |  | 15 | 0 | 0 | 0 |  |
| SOLID | 159 | 159 | 0 | 0 | 0 | 0 | 0 | 0 | 129 | 30 | 0 | 39 in più ×156, 210 in più ×156, 220 in più ×156, 230 in più ×156 | 159 | 0 | 0 | 0 |  |
| SORTENTSTABLE | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| STYLE | 131 | 131 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 125 | 0 | 4 manca ×125 | 131 | 0 | 0 | 0 |  |
| TABLE | 468 | 468 | 0 | 0 | 0 | 0 | 226 | 0 | 0 | 242 | 0 | 70 diverso ×165, 71 manca ×52, 1000 manca ×34, 1001 manca ×34 | 468 | 0 | 0 | 0 |  |
| TABLECONTENT | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 | 0 |  |
| TABLEGEOMETRY | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 | 0 |  |
| TABLESTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 1 manca ×52, 40 diverso ×52, 41 diverso ×52, 63 diverso ×52 | 0 | 0 | 52 | 0 | 41 diverso ×52, 91 diverso ×52, 40 diverso ×52 |
| TEXT | 106 | 106 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 3 | 0 | 62 in più ×106, 210 in più ×100, 220 in più ×100, 67 in più ×97 | 106 | 0 | 0 | 0 |  |
| UCS | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 71 in più ×3 | 3 | 0 | 0 | 0 |  |
| VIEWPORT | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 1 manca ×24, 8 manca ×24, 61 manca ×24, 62 in più ×24 | 24 | 0 | 0 | 0 |  |
| VISUALSTYLE | 1248 | 1248 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1248 |  | 1248 | 0 | 0 | 0 |  |
| VPORT | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 42 manca ×52, 43 manca ×52, 44 manca ×52, 50 manca ×52 | 52 | 0 | 0 | 0 |  |
| WIPEOUT | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 62 in più ×3, 67 in più ×3, 160 manca ×3, 290 manca ×3 | 3 | 0 | 0 | 0 |  |
| WIPEOUTVARIABLES | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| XLINE | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 62 in più ×6, 67 in più ×6 | 6 | 0 | 0 | 0 |  |
| XRECORD | 1752 | 1015 | 0 | 0 | 0 | 737 | 79 | 0 | 0 | 0 | 1673 |  | 1015 | 0 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$ACADMAINTVER (manca)` ×52, `$LASTSAVEDBY (manca)` ×52, `$DIMBLK1 (manca)` ×52, `$DIMBLK2 (manca)` ×52, `$DIMTFILLCLR (manca)` ×52, `$UCSORTHOREF (manca)` ×52, `$UCSORTHOVIEW (manca)` ×52, `$PUCSORTHOREF (manca)` ×52, `$PUCSORTHOVIEW (manca)` ×52, `$OLESTARTUP (manca)` ×52, `$OBSCOLOR (manca)` ×52, `$OBSLTYPE (manca)` ×52, `$INTERSECTIONDISPLAY (manca)` ×52, `$INTERSECTIONCOLOR (manca)` ×52, `$TILEMODELIGHTSYNCH (manca)` ×52, `$CMATERIAL (manca)` ×52, `$REALWORLDSCALE (manca)` ×52, `$INTERFEREOBJVS (manca)` ×52, `$INTERFEREVPVS (manca)` ×52, `$DWGCODEPAGE (diversa)` ×52, `$DIMLTYPE (diversa)` ×52, `$DIMLTEX1 (diversa)` ×52, `$DIMLTEX2 (diversa)` ×52, `$TDUCREATE (diversa)` ×52, `$HANDSEED (diversa)` ×52, `$CELWEIGHT (diversa)` ×52, `$XEDIT (diversa)` ×52, `$EXTNAMES (diversa)` ×52, `$REQUIREDVERSIONS (manca)` ×35, `$TDUUPDATE (diversa)` ×24.

## LibreDWG

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | dal DWG persi | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3DFACE | 3 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 347 in più ×1 | 2 | 1 | 0 | 0 | 347 in più ×1 |
| 3DSOLID | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 2 diverso ×16, 290 manca ×16, 1 diverso ×8, 1 numero ×8 | 5 | 0 | 19 | 0 | 2 diverso ×16, 1 numero ×3 |
| ACAD_EVALUATION_GRAPH | 24 | 0 | 24 | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 |  | 24 | 0 | 0 | 0 |  |
| ACAD_TABLE | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 diverso ×3, 1 numero ×3, 11 numero ×3, 21 numero ×3 | 0 | 0 | 3 | 0 | 93 diverso ×3, 1 diverso ×3, 93 numero ×3, 1 numero ×3 |
| ACDBASSOCPERSSUBENTMANAGER | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACDBDETAILVIEWSTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 34 | 0 | 360 diverso ×34 | 18 | 0 | 34 | 0 | 360 diverso ×34 |
| ACDBDICTIONARYWDFLT | 52 | 52 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 |  | 52 | 0 | 0 | 0 |  |
| ACDBPERSSUBENTMANAGER | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| ACDBPLACEHOLDER | 52 | 52 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 |  | 52 | 0 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 34 | 0 | 360 diverso ×34 | 18 | 0 | 34 | 0 | 360 diverso ×34 |
| ACDB_TEXTOBJECTCONTEXTDATA_CLASS | 6 | 0 | 6 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |  | 6 | 0 | 0 | 0 |  |
| ACSH_BOX_CLASS | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| ACSH_CONE_CLASS | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 100 diverso ×3, 100 numero ×3 | 0 | 0 | 3 | 0 | 100 diverso ×3, 100 numero ×3 |
| ACSH_CYLINDER_CLASS | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| ACSH_EXTRUSION_CLASS | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 310 diverso ×3 | 3 | 0 | 0 | 0 |  |
| ACSH_HISTORY_CLASS | 24 | 24 | 0 | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 |  | 24 | 0 | 0 | 0 |  |
| ACSH_REVOLVE_CLASS | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 310 diverso ×3 | 3 | 0 | 0 | 0 |  |
| ACSH_SPHERE_CLASS | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 100 diverso ×3 | 0 | 0 | 3 | 0 | 100 diverso ×3 |
| APPID | 194 | 193 | 0 | 0 | 0 | 1 | 193 | 0 | 0 | 0 | 1 |  | 193 | 0 | 0 | 0 |  |
| ARC | 50 | 50 | 0 | 0 | 0 | 0 | 34 | 0 | 16 | 0 | 0 | 347 in più ×16 | 34 | 16 | 0 | 0 | 347 in più ×16 |
| ARC_DIMENSION | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 in più ×3, 102 diverso ×3, 310 diverso ×1, 347 in più ×1 | 2 | 0 | 1 | 0 | 310 diverso ×1, 347 in più ×1 |
| ATTDEF | 32 | 30 | 0 | 0 | 0 | 2 | 0 | 0 | 24 | 6 | 2 | 7 in più ×27, 11 in più ×26, 21 in più ×26, 31 in più ×26 | 16 | 8 | 6 | 0 | 347 in più ×9, 360 diverso ×2, 280 diverso ×2, 20 numero ×1 |
| ATTRIB | 49 | 45 | 0 | 0 | 0 | 4 | 0 | 0 | 39 | 6 | 4 | 7 in più ×39, 11 in più ×37, 21 in più ×37, 31 in più ×37 | 26 | 13 | 6 | 0 | 347 in più ×13, 360 diverso ×4, 20 numero ×2, 10 numero ×2 |
| BLOCK | 291 | 291 | 0 | 0 | 0 | 0 | 154 | 0 | 76 | 61 | 0 | 347 in più ×96, 67 manca ×55, 70 diverso ×6 | 195 | 96 | 0 | 0 | 347 in più ×96 |
| BLOCK_RECORD | 291 | 291 | 0 | 0 | 0 | 0 | 0 | 0 | 291 | 0 | 0 | 310 in più ×291 | 291 | 0 | 0 | 0 |  |
| CELLSTYLEMAP | 52 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 | 52 |  | 0 | 0 | 0 | 0 |  |
| CIRCLE | 98 | 98 | 0 | 0 | 0 | 0 | 66 | 0 | 32 | 0 | 0 | 347 in più ×32 | 66 | 32 | 0 | 0 | 347 in più ×32 |
| DICTIONARY | 1746 | 1133 | 0 | 0 | 0 | 613 | 1029 | 0 | 0 | 104 | 613 | 350 diverso ×52, 3 manca ×52, 360 manca ×52, 3 diverso ×45 | 1029 | 0 | 104 | 0 | 350 diverso ×52, 3 manca ×52, 360 manca ×52, 3 diverso ×45 |
| DICTIONARYVAR | 376 | 376 | 0 | 0 | 0 | 0 | 376 | 0 | 0 | 0 | 0 |  | 376 | 0 | 0 | 0 |  |
| DIMASSOC | 42 | 42 | 0 | 0 | 0 | 0 | 42 | 0 | 0 | 0 | 0 |  | 42 | 0 | 0 | 0 |  |
| DIMENSION | 75 | 75 | 0 | 0 | 0 | 0 | 2 | 0 | 37 | 36 | 0 | 1 in più ×72, 102 diverso ×36, 347 in più ×22, 50 in più ×9 | 51 | 21 | 3 | 0 | 347 in più ×22, 70 diverso ×3 |
| DIMSTYLE | 110 | 110 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 | 0 | 49 in più ×110, 70 numero ×110, 146 in più ×110, 273 in più ×110 | 0 | 0 | 110 | 0 | 70 numero ×110, 49 in più ×110, 289 in più ×110, 140 in più ×52 |
| ENDBLK | 291 | 291 | 0 | 0 | 0 | 0 | 158 | 0 | 78 | 55 | 0 | 347 in più ×96, 67 manca ×55 | 195 | 96 | 0 | 0 | 347 in più ×96 |
| FIELD | 12 | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 |  | 12 | 0 | 0 | 0 |  |
| FIELDLIST | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| GROUP | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| HATCH | 30 | 30 | 0 | 0 | 0 | 0 | 16 | 0 | 8 | 6 | 0 | 347 in più ×10, 63 manca ×3, 421 manca ×3, 450 manca ×3 | 18 | 9 | 3 | 0 | 347 in più ×10, 63 diverso ×3 |
| INSERT | 108 | 108 | 0 | 0 | 0 | 0 | 70 | 0 | 38 | 0 | 0 | 347 in più ×36, 42 in più ×3, 43 in più ×3 | 72 | 36 | 0 | 0 | 347 in più ×36 |
| LARGE_RADIAL_DIMENSION | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 3 | 0 | 0 | 0 |  |
| LAYER | 169 | 169 | 0 | 0 | 0 | 0 | 138 | 0 | 0 | 31 | 0 | 62 diverso ×19, 70 diverso ×12 | 150 | 0 | 19 | 0 | 62 diverso ×19 |
| LAYOUT | 159 | 159 | 0 | 0 | 0 | 0 | 0 | 0 | 140 | 19 | 0 | 333 in più ×159, 102 diverso ×19, 102 numero ×19, 360 in più ×19 | 140 | 0 | 19 | 0 | 360 in più ×19, 102 numero ×19, 102 diverso ×19 |
| LEADER | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 40 diverso ×3, 41 diverso ×3, 71 in più ×3, 72 in più ×3 | 0 | 0 | 3 | 0 | 41 diverso ×3, 40 diverso ×3, 347 in più ×1 |
| LINE | 300362 | 300360 | 0 | 0 | 0 | 2 | 200251 | 0 | 100109 | 0 | 2 | 347 in più ×100109 | 200251 | 100109 | 0 | 0 | 347 in più ×100109 |
| LTYPE | 186 | 186 | 0 | 0 | 0 | 0 | 180 | 0 | 0 | 6 | 0 | 70 diverso ×6 | 180 | 0 | 6 | 0 | 70 diverso ×6 |
| LWPOLYLINE | 86 | 86 | 0 | 0 | 0 | 0 | 38 | 0 | 19 | 29 | 0 | 42 diverso ×29, 42 numero ×29, 347 in più ×28, 43 in più ×7 | 58 | 28 | 0 | 0 | 347 in più ×28 |
| MATERIAL | 156 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 156 | 0 | 0 | 2 in più ×156, 40 in più ×156, 41 in più ×156, 42 in più ×156 | 156 | 0 | 0 | 0 |  |
| MLEADERSTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 17 | 0 | 341 in più ×52, 343 in più ×52, 360 diverso ×17 | 35 | 0 | 17 | 0 | 360 diverso ×17 |
| MLINE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 2 manca ×3, 347 in più ×1 | 2 | 1 | 0 | 0 | 347 in più ×1 |
| MLINESTYLE | 52 | 52 | 0 | 0 | 0 | 0 | 34 | 0 | 0 | 18 | 0 | 6 diverso ×18 | 52 | 0 | 0 | 0 |  |
| MTEXT | 137 | 133 | 0 | 0 | 0 | 4 | 0 | 0 | 82 | 51 | 4 | 210 in più ×92, 220 in più ×92, 230 in più ×92, 7 in più ×90 | 82 | 0 | 51 | 0 | 20 numero ×44, 43 in più ×44, 10 numero ×44, 42 in più ×44 |
| MULTILEADER | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 40 numero ×3, 92 numero ×3, 93 diverso ×3, 93 numero ×3 | 0 | 0 | 3 | 0 | 310 diverso ×2, 360 diverso ×1 |
| POINT | 255 | 255 | 0 | 0 | 0 | 0 | 0 | 0 | 255 | 0 | 0 | 50 in più ×255, 347 in più ×85 | 170 | 85 | 0 | 0 | 347 in più ×85 |
| RAY | 3 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 347 in più ×1 | 2 | 1 | 0 | 0 | 347 in più ×1 |
| REGION | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 100 numero ×9, 350 in più ×9, 2 diverso ×6, 290 manca ×6 | 0 | 0 | 9 | 0 | 2 diverso ×6, 1 numero ×3 |
| SCALE | 884 | 884 | 0 | 0 | 0 | 0 | 884 | 0 | 0 | 0 | 0 |  | 884 | 0 | 0 | 0 |  |
| SEQEND | 15 | 15 | 0 | 0 | 0 | 0 | 10 | 0 | 5 | 0 | 0 | 347 in più ×5 | 10 | 5 | 0 | 0 | 347 in più ×5 |
| SOLID | 159 | 159 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 159 | 0 | 30 manca ×159, 31 manca ×159, 32 manca ×159, 33 manca ×159 | 106 | 53 | 0 | 0 | 347 in più ×53 |
| SORTENTSTABLE | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| STYLE | 131 | 131 | 0 | 0 | 0 | 0 | 131 | 0 | 0 | 0 | 0 |  | 131 | 0 | 0 | 0 |  |
| TABLE | 468 | 468 | 0 | 0 | 0 | 0 | 410 | 0 | 0 | 58 | 0 | 70 diverso ×58 | 468 | 0 | 0 | 0 |  |
| TABLECONTENT | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 | 0 |  |
| TABLEGEOMETRY | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 | 0 |  |
| TABLESTYLE | 52 | 0 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 1 diverso ×52, 1 numero ×52, 7 manca ×52, 40 diverso ×52 | 0 | 0 | 52 | 0 | 140 numero ×52, 93 in più ×52, 91 diverso ×52, 62 numero ×52 |
| TEXT | 106 | 106 | 0 | 0 | 0 | 0 | 30 | 0 | 76 | 0 | 0 | 11 in più ×55, 21 in più ×55, 31 in più ×55, 7 in più ×43 | 72 | 34 | 0 | 0 | 347 in più ×34 |
| UCS | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| VIEWPORT | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 63 diverso ×24, 332 in più ×24, 333 in più ×24, 345 in più ×24 | 0 | 0 | 24 | 0 | 63 diverso ×24, 348 numero ×9, 347 in più ×2 |
| VISUALSTYLE | 1248 | 1248 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1248 | 0 | 176 numero ×840, 177 diverso ×840, 176 diverso ×735, 360 diverso ×408 | 0 | 0 | 1248 | 0 | 177 diverso ×840, 360 diverso ×408, 67 diverso ×17 |
| VPORT | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 63 diverso ×52 | 0 | 0 | 52 | 0 | 63 diverso ×52 |
| WIPEOUT | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 14 numero ×3, 24 numero ×3, 91 diverso ×3, 347 in più ×1 | 0 | 0 | 3 | 0 | 14 numero ×3, 24 numero ×3, 91 diverso ×3, 347 in più ×1 |
| WIPEOUTVARIABLES | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 | 0 |  |
| XLINE | 6 | 6 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 0 | 0 | 347 in più ×2 | 4 | 2 | 0 | 0 | 347 in più ×2 |
| XRECORD | 1752 | 1015 | 0 | 0 | 0 | 737 | 1012 | 0 | 0 | 3 | 737 | 420 diverso ×3 | 1015 | 0 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$UCSNAME (manca)` ×52, `$PUCSNAME (manca)` ×52, `$ACADMAINTVER (diversa)` ×52, `$LASTSAVEDBY (diversa)` ×52, `$CECOLOR (diversa)` ×52, `$HANDSEED (diversa)` ×52, `$CMLSTYLE (diversa)` ×52, `$INTERFERECOLOR (diversa)` ×52, `$TDINDWG (diversa)` ×13, `$TDUSRTIMER (diversa)` ×13.
