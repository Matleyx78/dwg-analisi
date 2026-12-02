# Lettura: tabella per tipo di oggetto

Scritto dalla CI. Somme su tutti i DWG di prova nelle versioni 2010, 2013, 2018; i tipi sono quelli del DXF gemello di AutoCAD. Le colonne sono spiegate in [riepilogo.md](riepilogo.md); «codici» sono i codici di gruppo che più spesso non tornano, con il genere di differenza e il numero di oggetti.

## Confronto

| Tipo | AutoCAD | ACadSharp letti/sconosc./persi | LibreDWG letti/sconosc./persi | non nel DWG | ACadSharp dal DWG ok/in più/diff. | LibreDWG dal DWG ok/in più/diff. |
|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 3 | 0/3/0 | 3/0/0 | 0 | 0/0/0 | 1/0/2 |
| ACDBDICTIONARYWDFLT | 3 | 3/0/0 | 3/0/0 | 0 | 0/3/0 | 3/0/0 |
| ACDBPLACEHOLDER | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0 | 3/0/0 |
| ACDBSECTIONVIEWSTYLE | 3 | 0/3/0 | 3/0/0 | 0 | 0/0/0 | 1/0/2 |
| APPID | 9 | 9/0/0 | 9/0/0 | 0 | 9/0/0 | 9/0/0 |
| BLOCK | 9 | 9/0/0 | 9/0/0 | 0 | 0/9/0 | 6/3/0 |
| BLOCK_RECORD | 9 | 9/0/0 | 9/0/0 | 0 | 9/0/0 | 9/0/0 |
| CELLSTYLEMAP | 3 | 0/0/0 | 0/0/0 | 3 | 0/0/0 | 0/0/0 |
| DICTIONARY | 95 | 60/0/0 | 60/0/0 | 35 | 60/0/0 | 54/0/6 |
| DICTIONARYVAR | 21 | 21/0/0 | 21/0/0 | 0 | 21/0/0 | 21/0/0 |
| DIMSTYLE | 6 | 6/0/0 | 6/0/0 | 0 | 6/0/0 | 0/0/6 |
| ENDBLK | 9 | 9/0/0 | 9/0/0 | 0 | 9/0/0 | 6/3/0 |
| LAYER | 33 | 33/0/0 | 33/0/0 | 0 | 33/0/0 | 33/0/0 |
| LAYOUT | 9 | 9/0/0 | 9/0/0 | 0 | 0/0/9 | 8/0/1 |
| LTYPE | 12 | 12/0/0 | 12/0/0 | 0 | 12/0/0 | 12/0/0 |
| MATERIAL | 9 | 9/0/0 | 9/0/0 | 0 | 9/0/0 | 9/0/0 |
| MLEADERSTYLE | 3 | 3/0/0 | 3/0/0 | 0 | 2/0/1 | 2/0/1 |
| MLINESTYLE | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0 | 3/0/0 |
| POLYLINE | 30 | 30/0/0 | 30/0/0 | 0 | 30/0/0 | 27/0/3 |
| SCALE | 51 | 51/0/0 | 51/0/0 | 0 | 51/0/0 | 51/0/0 |
| SEQEND | 30 | 30/0/0 | 30/0/0 | 0 | 30/0/0 | 20/10/0 |
| STYLE | 6 | 6/0/0 | 6/0/0 | 0 | 6/0/0 | 6/0/0 |
| TABLE | 27 | 27/0/0 | 27/0/0 | 0 | 27/0/0 | 27/0/0 |
| TABLESTYLE | 3 | 3/0/0 | 3/0/0 | 0 | 0/0/3 | 0/0/3 |
| VERTEX | 438 | 438/0/0 | 438/0/0 | 0 | 132/306/0 | 132/306/0 |
| VISUALSTYLE | 72 | 72/0/0 | 72/0/0 | 0 | 72/0/0 | 0/0/72 |
| VPORT | 3 | 3/0/0 | 3/0/0 | 0 | 3/0/0 | 0/0/3 |
| XRECORD | 99 | 57/0/0 | 57/0/0 | 42 | 57/0/0 | 57/0/0 |

## ACadSharp

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 |  |
| ACDBDICTIONARYWDFLT | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 280 in più ×3 | 0 | 3 | 0 | 280 in più ×3 |
| ACDBPLACEHOLDER | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 |  |
| APPID | 9 | 9 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |  | 9 | 0 | 0 |  |
| BLOCK | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 1 manca ×9, 4 in più ×9, 8 manca ×9, 62 in più ×9 | 0 | 9 | 0 | 4 in più ×9 |
| BLOCK_RECORD | 9 | 9 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |  | 9 | 0 | 0 |  |
| CELLSTYLEMAP | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 |  |
| DICTIONARY | 95 | 60 | 0 | 0 | 0 | 35 | 0 | 0 | 12 | 24 | 59 | 280 in più ×30, 3 manca ×15, 3 diverso ×9, 350 manca ×9 | 60 | 0 | 0 |  |
| DICTIONARYVAR | 21 | 21 | 0 | 0 | 0 | 0 | 21 | 0 | 0 | 0 | 0 |  | 21 | 0 | 0 |  |
| DIMSTYLE | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 3 in più ×6, 4 in più ×6, 40 in più ×6, 45 in più ×6 | 6 | 0 | 0 |  |
| ENDBLK | 9 | 9 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 6 | 0 | 67 manca ×6 | 9 | 0 | 0 |  |
| LAYER | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 0 | 290 in più ×33, 347 manca ×33, 390 diverso ×33, 348 manca ×22 | 33 | 0 | 0 |  |
| LAYOUT | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 6 manca ×9, 70 numero ×9, 331 manca ×3, 102 diverso ×1 | 0 | 0 | 9 | 6 manca ×9, 360 in più ×1, 102 numero ×1, 102 diverso ×1 |
| LTYPE | 12 | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 |  | 12 | 0 | 0 |  |
| MATERIAL | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |  | 9 | 0 | 0 |  |
| MLEADERSTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 298 diverso ×2, 298 in più ×1, 360 diverso ×1 | 2 | 0 | 1 | 360 diverso ×1 |
| MLINESTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 6 diverso ×3 | 3 | 0 | 0 |  |
| POLYLINE | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 0 | 66 manca ×30, 67 in più ×30, 210 in più ×27, 220 in più ×27 | 30 | 0 | 0 |  |
| SCALE | 51 | 51 | 0 | 0 | 0 | 0 | 51 | 0 | 0 | 0 | 0 |  | 51 | 0 | 0 |  |
| SEQEND | 30 | 30 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 12 | 0 | 62 manca ×9, 420 manca ×3, 6 manca ×3, 48 manca ×3 | 30 | 0 | 0 |  |
| STYLE | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 4 manca ×6 | 6 | 0 | 0 |  |
| TABLE | 27 | 27 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 14 | 0 | 70 diverso ×9, 71 manca ×3, 1000 manca ×2, 1001 manca ×2 | 27 | 0 | 0 |  |
| TABLESTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 manca ×3, 40 diverso ×3, 41 diverso ×3, 63 diverso ×3 | 0 | 0 | 3 | 41 diverso ×3, 91 diverso ×3, 40 diverso ×3 |
| VERTEX | 438 | 438 | 0 | 0 | 0 | 0 | 0 | 0 | 423 | 15 | 0 | 50 in più ×426, 62 in più ×390, 41 in più ×306, 40 in più ×303 | 132 | 306 | 0 | 41 in più ×306, 40 in più ×303 |
| VISUALSTYLE | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 72 |  | 72 | 0 | 0 |  |
| VPORT | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 42 manca ×3, 43 manca ×3, 44 manca ×3, 50 manca ×3 | 3 | 0 | 0 |  |
| XRECORD | 99 | 57 | 0 | 0 | 0 | 42 | 3 | 0 | 0 | 0 | 96 |  | 57 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$ACADMAINTVER (manca)` ×3, `$LASTSAVEDBY (manca)` ×3, `$DIMBLK1 (manca)` ×3, `$DIMBLK2 (manca)` ×3, `$DIMTFILLCLR (manca)` ×3, `$UCSORTHOREF (manca)` ×3, `$UCSORTHOVIEW (manca)` ×3, `$PUCSORTHOREF (manca)` ×3, `$PUCSORTHOVIEW (manca)` ×3, `$OLESTARTUP (manca)` ×3, `$OBSCOLOR (manca)` ×3, `$OBSLTYPE (manca)` ×3, `$INTERSECTIONDISPLAY (manca)` ×3, `$INTERSECTIONCOLOR (manca)` ×3, `$TILEMODELIGHTSYNCH (manca)` ×3, `$CMATERIAL (manca)` ×3, `$REALWORLDSCALE (manca)` ×3, `$INTERFEREOBJVS (manca)` ×3, `$INTERFEREVPVS (manca)` ×3, `$DWGCODEPAGE (diversa)` ×3, `$DIMLTYPE (diversa)` ×3, `$DIMLTEX1 (diversa)` ×3, `$DIMLTEX2 (diversa)` ×3, `$TDUCREATE (diversa)` ×3, `$HANDSEED (diversa)` ×3, `$CELWEIGHT (diversa)` ×3, `$XEDIT (diversa)` ×3, `$VERSIONGUID (diversa)` ×3, `$EXTNAMES (diversa)` ×3, `$REQUIREDVERSIONS (manca)` ×2.

## LibreDWG

| Tipo | AutoCAD | letti | parziali | sconosciuti | persi | non nel DWG | DXF uguali | quasi | codici in più | diversi | assenti | codici | dal DWG ok | dal DWG solo in più | dal DWG diff. | codici dal DWG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACDBDETAILVIEWSTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 360 diverso ×2 | 1 | 0 | 2 | 360 diverso ×2 |
| ACDBDICTIONARYWDFLT | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 |  |
| ACDBPLACEHOLDER | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |  | 3 | 0 | 0 |  |
| ACDBSECTIONVIEWSTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 360 diverso ×2 | 1 | 0 | 2 | 360 diverso ×2 |
| APPID | 9 | 9 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |  | 9 | 0 | 0 |  |
| BLOCK | 9 | 9 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 3 | 0 | 347 in più ×3, 67 manca ×3 | 6 | 3 | 0 | 347 in più ×3 |
| BLOCK_RECORD | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 310 in più ×9 | 9 | 0 | 0 |  |
| CELLSTYLEMAP | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |  | 0 | 0 | 0 |  |
| DICTIONARY | 95 | 60 | 0 | 0 | 0 | 35 | 54 | 0 | 0 | 6 | 35 | 3 diverso ×3, 3 numero ×3, 350 diverso ×3, 350 numero ×3 | 54 | 0 | 6 | 350 numero ×3, 3 numero ×3, 3 diverso ×3, 350 diverso ×3 |
| DICTIONARYVAR | 21 | 21 | 0 | 0 | 0 | 0 | 21 | 0 | 0 | 0 | 0 |  | 21 | 0 | 0 |  |
| DIMSTYLE | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 49 in più ×6, 70 numero ×6, 144 in più ×6, 146 in più ×6 | 0 | 0 | 6 | 289 in più ×6, 49 in più ×6, 70 numero ×6, 272 in più ×3 |
| ENDBLK | 9 | 9 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 3 | 0 | 347 in più ×3, 67 manca ×3 | 6 | 3 | 0 | 347 in più ×3 |
| LAYER | 33 | 33 | 0 | 0 | 0 | 0 | 33 | 0 | 0 | 0 | 0 |  | 33 | 0 | 0 |  |
| LAYOUT | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 1 | 0 | 333 in più ×9, 102 diverso ×1, 102 numero ×1, 360 in più ×1 | 8 | 0 | 1 | 360 in più ×1, 102 numero ×1, 102 diverso ×1 |
| LTYPE | 12 | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 |  | 12 | 0 | 0 |  |
| MATERIAL | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 2 in più ×9, 40 in più ×9, 41 in più ×9, 42 in più ×9 | 9 | 0 | 0 |  |
| MLEADERSTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 341 in più ×3, 343 in più ×3, 360 diverso ×1 | 2 | 0 | 1 | 360 diverso ×1 |
| MLINESTYLE | 3 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 | 0 | 6 diverso ×1 | 3 | 0 | 0 |  |
| POLYLINE | 30 | 30 | 0 | 0 | 0 | 0 | 27 | 0 | 0 | 3 | 0 | 70 diverso ×3, 75 diverso ×3 | 27 | 0 | 3 | 70 diverso ×3, 75 diverso ×3 |
| SCALE | 51 | 51 | 0 | 0 | 0 | 0 | 51 | 0 | 0 | 0 | 0 |  | 51 | 0 | 0 |  |
| SEQEND | 30 | 30 | 0 | 0 | 0 | 0 | 20 | 0 | 10 | 0 | 0 | 347 in più ×10 | 20 | 10 | 0 | 347 in più ×10 |
| STYLE | 6 | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |  | 6 | 0 | 0 |  |
| TABLE | 27 | 27 | 0 | 0 | 0 | 0 | 24 | 0 | 0 | 3 | 0 | 70 diverso ×3 | 27 | 0 | 0 |  |
| TABLESTYLE | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 diverso ×3, 1 numero ×3, 7 manca ×3, 40 diverso ×3 | 0 | 0 | 3 | 62 diverso ×3, 300 in più ×3, 92 in più ×3, 144 in più ×3 |
| VERTEX | 438 | 438 | 0 | 0 | 0 | 0 | 132 | 0 | 306 | 0 | 0 | 41 in più ×306, 40 in più ×303, 50 in più ×234 | 132 | 306 | 0 | 41 in più ×306, 40 in più ×303 |
| VISUALSTYLE | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 72 | 0 | 176 numero ×48, 177 diverso ×48, 176 diverso ×42, 360 diverso ×24 | 0 | 0 | 72 | 177 diverso ×48, 360 diverso ×24, 67 diverso ×1 |
| VPORT | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 63 diverso ×3 | 0 | 0 | 3 | 63 diverso ×3 |
| XRECORD | 99 | 57 | 0 | 0 | 0 | 42 | 57 | 0 | 0 | 0 | 42 |  | 57 | 0 | 0 |  |

Variabili HEADER che più spesso non tornano (numero di file): `$UCSNAME (manca)` ×3, `$PUCSNAME (manca)` ×3, `$ACADMAINTVER (diversa)` ×3, `$LASTSAVEDBY (diversa)` ×3, `$CECOLOR (diversa)` ×3, `$HANDSEED (diversa)` ×3, `$CMLSTYLE (diversa)` ×3, `$VERSIONGUID (diversa)` ×3, `$INTERFERECOLOR (diversa)` ×3, `$TDINDWG (diversa)` ×1, `$TDUSRTIMER (diversa)` ×1.
