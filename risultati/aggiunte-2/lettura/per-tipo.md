# Lettura: tabella per tipo di oggetto

Scritto dalla CI. Somme su tutti i DWG di prova nelle versioni 2010, 2013, 2018; i tipi sono quelli del DXF gemello di AutoCAD. Le colonne sono spiegate in [riepilogo.md](riepilogo.md); «codici» sono i codici di gruppo che più spesso non tornano, con il genere di differenza e il numero di oggetti.

## Confronto

| Tipo | AutoCAD | ACadSharp letti/sconosc./persi | LibreDWG letti/sconosc./persi | non nel DWG | ACadSharp dal DWG ok/in più/diff. | LibreDWG dal DWG ok/in più/diff. |
|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 23 | 0/23/0 | 23/0/0 | 0 | 0/0/0 | 15/0/8 |
| ACDBDICTIONARYWDFLT | 23 | 23/0/0 | 23/0/0 | 0 | 0/23/0 | 23/0/0 |
| ACDBPLACEHOLDER | 23 | 23/0/0 | 23/0/0 | 0 | 23/0/0 | 23/0/0 |
| ACDBSECTIONVIEWSTYLE | 23 | 0/23/0 | 23/0/0 | 0 | 0/0/0 | 15/0/8 |
| APPID | 72 | 72/0/0 | 72/0/0 | 0 | 72/0/0 | 72/0/0 |
| BLOCK | 75 | 75/0/0 | 75/0/0 | 0 | 0/75/0 | 28/47/0 |
| BLOCK_RECORD | 75 | 75/0/0 | 75/0/0 | 0 | 75/0/0 | 75/0/0 |
| CELLSTYLEMAP | 37 | 0/0/0 | 0/0/0 | 37 | 0/0/0 | 0/0/0 |
| DICTIONARY | 617 | 477/0/0 | 477/0/0 | 140 | 477/0/0 | 417/0/60 |
| DICTIONARYVAR | 161 | 161/0/0 | 161/0/0 | 0 | 161/0/0 | 161/0/0 |
| DIMSTYLE | 46 | 46/0/0 | 46/0/0 | 0 | 46/0/0 | 0/0/46 |
| ELLIPSE | 54 | 54/0/0 | 54/0/0 | 0 | 54/0/0 | 36/18/0 |
| ENDBLK | 75 | 75/0/0 | 75/0/0 | 0 | 75/0/0 | 28/47/0 |
| INSERT | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0 | 2/1/0 |
| LAYER | 113 | 113/0/0 | 113/0/0 | 0 | 113/0/0 | 104/0/9 |
| LAYOUT | 69 | 69/0/0 | 69/0/0 | 0 | 0/0/69 | 65/0/4 |
| LTYPE | 78 | 78/0/0 | 78/0/0 | 0 | 78/0/0 | 78/0/0 |
| MATERIAL | 69 | 69/0/0 | 69/0/0 | 0 | 69/0/0 | 69/0/0 |
| MLEADERSTYLE | 23 | 23/0/0 | 23/0/0 | 0 | 19/0/4 | 19/0/4 |
| MLINESTYLE | 23 | 23/0/0 | 23/0/0 | 0 | 23/0/0 | 23/0/0 |
| POLYLINE | 18 | 18/0/0 | 18/0/0 | 0 | 18/0/0 | 6/0/12 |
| SCALE | 391 | 391/0/0 | 391/0/0 | 0 | 391/0/0 | 391/0/0 |
| SEQEND | 18 | 18/0/0 | 18/0/0 | 0 | 18/0/0 | 12/6/0 |
| SORTENTSTABLE | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0 | 3/0/0 |
| SPLINE | 51 | 51/0/0 | 51/0/0 | 0 | 0/0/51 | 12/22/17 |
| STYLE | 60 | 60/0/0 | 60/0/0 | 0 | 60/0/0 | 60/0/0 |
| TABLE | 207 | 207/0/0 | 207/0/0 | 0 | 206/0/1 | 206/0/1 |
| TABLESTYLE | 37 | 37/0/0 | 37/0/0 | 0 | 0/0/37 | 0/0/37 |
| VERTEX | 948 | 948/0/0 | 948/0/0 | 0 | 948/0/0 | 34/17/897 |
| VISUALSTYLE | 552 | 552/0/0 | 552/0/0 | 0 | 552/0/0 | 0/0/552 |
| VPORT | 23 | 23/0/0 | 23/0/0 | 0 | 23/0/0 | 0/0/23 |
| XRECORD | 616 | 437/0/0 | 437/0/0 | 179 | 437/0/0 | 437/0/0 |

## ACadSharp

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 23 | 0 | 0 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 23 |  | 0 | 0 | 0 |  |
| ACDBDICTIONARYWDFLT | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 0 | 280 in più ×23 | 0 | 23 | 0 | 280 in più ×23 |
| ACDBPLACEHOLDER | 23 | 23 | 0 | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 0 |  | 23 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 23 | 0 | 0 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 23 |  | 0 | 0 | 0 |  |
| APPID | 72 | 72 | 0 | 0 | 0 | 0 | 72 | 0 | 0 | 0 | 0 |  | 72 | 0 | 0 |  |
| BLOCK | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 75 | 0 | 1 manca ×75, 4 in più ×75, 8 manca ×75, 62 in più ×75 | 0 | 75 | 0 | 4 in più ×75 |
| BLOCK_RECORD | 75 | 75 | 0 | 0 | 0 | 0 | 69 | 0 | 0 | 6 | 0 | 340 manca ×6, 102 manca ×3, 331 manca ×3 | 75 | 0 | 0 |  |
| CELLSTYLEMAP | 37 | 0 | 0 | 0 | 0 | 37 | 0 | 0 | 0 | 0 | 37 |  | 0 | 0 | 0 |  |
| DICTIONARY | 617 | 477 | 0 | 0 | 0 | 140 | 3 | 0 | 92 | 198 | 324 | 280 in più ×230, 3 manca ×129, 3 diverso ×69, 350 manca ×69 | 477 | 0 | 0 |  |
| DICTIONARYVAR | 161 | 161 | 0 | 0 | 0 | 0 | 161 | 0 | 0 | 0 | 0 |  | 161 | 0 | 0 |  |
| DIMSTYLE | 46 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 0 | 3 in più ×46, 4 in più ×46, 40 in più ×46, 45 in più ×46 | 46 | 0 | 0 |  |
| ELLIPSE | 54 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 3 | 0 | 39 in più ×54, 67 in più ×48, 62 in più ×42, 62 manca ×3 | 54 | 0 | 0 |  |
| ENDBLK | 75 | 75 | 0 | 0 | 0 | 0 | 29 | 0 | 0 | 46 | 0 | 67 manca ×46 | 75 | 0 | 0 |  |
| INSERT | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 44 in più ×3, 45 in più ×3, 62 in più ×3, 67 in più ×3 | 3 | 0 | 0 |  |
| LAYER | 113 | 113 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 113 | 0 | 290 in più ×113, 347 manca ×113, 390 diverso ×113, 348 manca ×79 | 113 | 0 | 0 |  |
| LAYOUT | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 69 | 0 | 6 manca ×69, 70 numero ×69, 331 manca ×23, 102 diverso ×4 | 0 | 0 | 69 | 6 manca ×69, 360 in più ×4, 102 numero ×4, 102 diverso ×4 |
| LTYPE | 78 | 78 | 0 | 0 | 0 | 0 | 78 | 0 | 0 | 0 | 0 |  | 78 | 0 | 0 |  |
| MATERIAL | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 69 |  | 69 | 0 | 0 |  |
| MLEADERSTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 298 diverso ×19, 298 in più ×4, 360 diverso ×4 | 19 | 0 | 4 | 360 diverso ×4 |
| MLINESTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 6 diverso ×23 | 23 | 0 | 0 |  |
| POLYLINE | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 66 manca ×18, 67 in più ×18, 210 in più ×18, 220 in più ×18 | 18 | 0 | 0 |  |
| SCALE | 391 | 391 | 0 | 0 | 0 | 0 | 391 | 0 | 0 | 0 | 0 |  | 391 | 0 | 0 |  |
| SEQEND | 18 | 18 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 3 | 0 | 62 manca ×3 | 18 | 0 | 0 |  |
| SORTENTSTABLE | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 |  |
| SPLINE | 51 | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 0 | 67 in più ×51, 70 diverso ×51, 210 manca ×51, 220 manca ×51 | 0 | 0 | 51 | 70 diverso ×51, 230 manca ×51, 220 manca ×51, 210 manca ×51 |
| STYLE | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 | 0 | 4 manca ×60 | 60 | 0 | 0 |  |
| TABLE | 207 | 207 | 0 | 0 | 0 | 0 | 106 | 0 | 0 | 101 | 0 | 70 diverso ×70, 71 manca ×23, 1000 manca ×8, 1001 manca ×8 | 206 | 0 | 1 | 70 diverso ×1 |
| TABLESTYLE | 37 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 37 | 0 | 1 manca ×37, 40 diverso ×37, 41 diverso ×37, 63 diverso ×37 | 0 | 0 | 37 | 40 diverso ×37, 41 diverso ×37, 91 diverso ×37, 65 diverso ×1 |
| VERTEX | 948 | 948 | 0 | 0 | 0 | 0 | 0 | 0 | 945 | 3 | 0 | 50 in più ×948, 62 in più ×924, 74 in più ×6, 62 diverso ×3 | 948 | 0 | 0 |  |
| VISUALSTYLE | 552 | 552 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 552 |  | 552 | 0 | 0 |  |
| VPORT | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 42 manca ×23, 43 manca ×23, 44 manca ×23, 50 manca ×23 | 23 | 0 | 0 |  |
| XRECORD | 616 | 437 | 0 | 0 | 0 | 179 | 23 | 0 | 0 | 0 | 593 |  | 437 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$ACADMAINTVER (manca)` ×23, `$LASTSAVEDBY (manca)` ×23, `$DIMBLK1 (manca)` ×23, `$DIMBLK2 (manca)` ×23, `$DIMTFILLCLR (manca)` ×23, `$UCSORTHOREF (manca)` ×23, `$UCSORTHOVIEW (manca)` ×23, `$PUCSORTHOREF (manca)` ×23, `$PUCSORTHOVIEW (manca)` ×23, `$OLESTARTUP (manca)` ×23, `$OBSCOLOR (manca)` ×23, `$OBSLTYPE (manca)` ×23, `$INTERSECTIONDISPLAY (manca)` ×23, `$INTERSECTIONCOLOR (manca)` ×23, `$TILEMODELIGHTSYNCH (manca)` ×23, `$CMATERIAL (manca)` ×23, `$REALWORLDSCALE (manca)` ×23, `$INTERFEREOBJVS (manca)` ×23, `$INTERFEREVPVS (manca)` ×23, `$DWGCODEPAGE (diversa)` ×23, `$DIMLTYPE (diversa)` ×23, `$DIMLTEX1 (diversa)` ×23, `$DIMLTEX2 (diversa)` ×23, `$HANDSEED (diversa)` ×23, `$CELWEIGHT (diversa)` ×23, `$XEDIT (diversa)` ×23, `$EXTNAMES (diversa)` ×23, `$TDUCREATE (diversa)` ×20, `$REQUIREDVERSIONS (manca)` ×19, `$TDUUPDATE (diversa)` ×13.

## LibreDWG

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 8 | 0 | 360 diverso ×8 | 15 | 0 | 8 | 360 diverso ×8 |
| ACDBDICTIONARYWDFLT | 23 | 23 | 0 | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 0 |  | 23 | 0 | 0 |  |
| ACDBPLACEHOLDER | 23 | 23 | 0 | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 0 |  | 23 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 8 | 0 | 360 diverso ×8 | 15 | 0 | 8 | 360 diverso ×8 |
| APPID | 72 | 72 | 0 | 0 | 0 | 0 | 72 | 0 | 0 | 0 | 0 |  | 72 | 0 | 0 |  |
| BLOCK | 75 | 75 | 0 | 0 | 0 | 0 | 20 | 0 | 32 | 23 | 0 | 347 in più ×47, 67 manca ×23 | 28 | 47 | 0 | 347 in più ×47 |
| BLOCK_RECORD | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 75 | 0 | 0 | 310 in più ×75 | 75 | 0 | 0 |  |
| CELLSTYLEMAP | 37 | 0 | 0 | 0 | 0 | 37 | 0 | 0 | 0 | 0 | 37 |  | 0 | 0 | 0 |  |
| DICTIONARY | 617 | 477 | 0 | 0 | 0 | 140 | 417 | 0 | 0 | 60 | 140 | 3 manca ×37, 360 manca ×37, 3 diverso ×23, 3 numero ×23 | 417 | 0 | 60 | 3 manca ×37, 360 manca ×37, 3 numero ×23, 350 numero ×23 |
| DICTIONARYVAR | 161 | 161 | 0 | 0 | 0 | 0 | 161 | 0 | 0 | 0 | 0 |  | 161 | 0 | 0 |  |
| DIMSTYLE | 46 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 0 | 49 in più ×46, 70 numero ×46, 144 in più ×46, 146 in più ×46 | 0 | 0 | 46 | 49 in più ×46, 289 in più ×46, 70 numero ×46, 272 in più ×23 |
| ELLIPSE | 54 | 54 | 0 | 0 | 0 | 0 | 36 | 0 | 18 | 0 | 0 | 347 in più ×18 | 36 | 18 | 0 | 347 in più ×18 |
| ENDBLK | 75 | 75 | 0 | 0 | 0 | 0 | 20 | 0 | 32 | 23 | 0 | 347 in più ×47, 67 manca ×23 | 28 | 47 | 0 | 347 in più ×47 |
| INSERT | 3 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 347 in più ×1 | 2 | 1 | 0 | 347 in più ×1 |
| LAYER | 113 | 113 | 0 | 0 | 0 | 0 | 104 | 0 | 0 | 9 | 0 | 62 diverso ×9 | 104 | 0 | 9 | 62 diverso ×9 |
| LAYOUT | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 65 | 4 | 0 | 333 in più ×69, 102 diverso ×4, 102 numero ×4, 360 in più ×4 | 65 | 0 | 4 | 102 numero ×4, 360 in più ×4, 102 diverso ×4 |
| LTYPE | 78 | 78 | 0 | 0 | 0 | 0 | 78 | 0 | 0 | 0 | 0 |  | 78 | 0 | 0 |  |
| MATERIAL | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 69 | 0 | 0 | 2 in più ×69, 40 in più ×69, 41 in più ×69, 42 in più ×69 | 69 | 0 | 0 |  |
| MLEADERSTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 4 | 0 | 341 in più ×23, 343 in più ×23, 360 diverso ×4 | 19 | 0 | 4 | 360 diverso ×4 |
| MLINESTYLE | 23 | 23 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 15 | 0 | 6 diverso ×15 | 23 | 0 | 0 |  |
| POLYLINE | 18 | 18 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 12 | 0 | 66 diverso ×12, 73 in più ×3, 74 in più ×3, 75 in più ×3 | 6 | 0 | 12 | 66 diverso ×12 |
| SCALE | 391 | 391 | 0 | 0 | 0 | 0 | 391 | 0 | 0 | 0 | 0 |  | 391 | 0 | 0 |  |
| SEQEND | 18 | 18 | 0 | 0 | 0 | 0 | 12 | 0 | 6 | 0 | 0 | 347 in più ×6 | 12 | 6 | 0 | 347 in più ×6 |
| SORTENTSTABLE | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 |  |
| SPLINE | 51 | 51 | 0 | 0 | 0 | 0 | 12 | 0 | 7 | 32 | 0 | 70 diverso ×32, 42 quasi ×18, 43 quasi ×18, 347 in più ×15 | 12 | 22 | 17 | 42 quasi ×18, 43 quasi ×18, 347 in più ×15, 70 diverso ×11 |
| STYLE | 60 | 60 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |  | 60 | 0 | 0 |  |
| TABLE | 207 | 207 | 0 | 0 | 0 | 0 | 183 | 0 | 0 | 24 | 0 | 70 diverso ×24 | 206 | 0 | 1 | 70 diverso ×1 |
| TABLESTYLE | 37 | 0 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 37 | 0 | 1 diverso ×37, 1 numero ×37, 7 manca ×37, 40 diverso ×37 | 0 | 0 | 37 | 340 in più ×37, 40 numero ×37, 62 numero ×37, 94 in più ×37 |
| VERTEX | 948 | 948 | 0 | 0 | 0 | 0 | 34 | 0 | 17 | 897 | 0 | 100 diverso ×897, 347 in più ×17 | 34 | 17 | 897 | 100 diverso ×897, 347 in più ×17 |
| VISUALSTYLE | 552 | 552 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 552 | 0 | 176 numero ×456, 177 diverso ×456, 176 diverso ×399, 360 diverso ×96 | 0 | 0 | 552 | 177 diverso ×456, 360 diverso ×96, 67 diverso ×4 |
| VPORT | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 63 diverso ×23 | 0 | 0 | 23 | 63 diverso ×23 |
| XRECORD | 616 | 437 | 0 | 0 | 0 | 179 | 437 | 0 | 0 | 0 | 179 |  | 437 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$UCSNAME (manca)` ×23, `$PUCSNAME (manca)` ×23, `$ACADMAINTVER (diversa)` ×23, `$LASTSAVEDBY (diversa)` ×23, `$CECOLOR (diversa)` ×23, `$HANDSEED (diversa)` ×23, `$CMLSTYLE (diversa)` ×23, `$INTERFERECOLOR (diversa)` ×23, `$VERSIONGUID (diversa)` ×13, `$TDINDWG (diversa)` ×2, `$TDUSRTIMER (diversa)` ×2.
