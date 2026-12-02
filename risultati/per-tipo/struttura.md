# Struttura dei file riscritti: classi e intestazione del file

Scritto dalla CI. LibreDWG (`dwgread -O JSON`) legge ogni DWG riscritto e il suo originale: versione di manutenzione nell'intestazione del file, classi (quante, quante con versione 0, quali mancano o si aggiungono, quali cambiano versione), oggetti e tipi con meno oggetti dell'originale. Accanto, se AutoCAD LT 2026 l'ha aperto (passo 4).

| Disegno | Versione | Scrittore | Da | Aperto | Manutenzione (orig.) | Classi (orig.) | Classi con versione 0 | Classi mancanti / in più | Classi con versione cambiata | Oggetti (orig.); tipi con meno oggetti |
|---|---|---|---|---|---|---|---|---|---|---|
| dwg-acis | 2010 | ACadSharp | DWG | sì | 226 (174) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 205 (233); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-acis | 2013 | ACadSharp | DWG | sì | 125 (174) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 152 (180); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-acis | 2018 | ACadSharp | DWG | sì | 228 (0) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 143 (167); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-blocchi | 2010 | ACadSharp | DWG | no | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 282 (286); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-blocchi | 2013 | ACadSharp | DWG | no | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 230 (234); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-blocchi | 2018 | ACadSharp | DWG | no | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 206 (206); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-entita-base | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 208 (212); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-entita-base | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 156 (160); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-entita-base | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 148 (148); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-grande | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 100190 (100194); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-grande | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 100138 (100142); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-grande | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 100130 (100130); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-layout | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 238 (242); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-layout | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 182 (186); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-layout | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 174 (174); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-non-gestiti | 2010 | ACadSharp | DWG | sì | 226 (174) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 259 (266); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ, XRECORD |
| dwg-non-gestiti | 2013 | ACadSharp | DWG | sì | 125 (174) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 205 (212); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ, XRECORD |
| dwg-non-gestiti | 2018 | ACadSharp | DWG | sì | 228 (0) | 22 (20) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 197 (200); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ |
| dwg-quote | 2010 | ACadSharp | DWG | sì | 226 (174) | 15 (13) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 579 (598); DETAILVIEWSTYLE, DICTIONARY, DIMASSOC, LARGE_RADIAL_DIMENSION, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote | 2013 | ACadSharp | DWG | sì | 125 (174) | 15 (13) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 527 (546); DETAILVIEWSTYLE, DICTIONARY, DIMASSOC, LARGE_RADIAL_DIMENSION, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote | 2018 | ACadSharp | DWG | sì | 228 (0) | 15 (13) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 519 (534); DETAILVIEWSTYLE, DIMASSOC, LARGE_RADIAL_DIMENSION, SECTIONVIEWSTYLE |
| dwg-quote-z | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 204 (208); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote-z | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 152 (156); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote-z | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 144 (144); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-retini | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 223 (227); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-retini | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 171 (175); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-retini | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 163 (163); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-simbolo | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 225 (229); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 173 (177); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 165 (165); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-simbolo-contatto | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 203 (207); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo-contatto | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 151 (155); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo-contatto | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 143 (143); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-solid | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 203 (207); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-solid | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 151 (155); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-solid | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 143 (143); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-specchiati | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 210 (214); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-specchiati | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 158 (162); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-specchiati | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 150 (150); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-testi | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 230 (234); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-testi | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 178 (182); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-testi | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 163 (163); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-versioni-rifiutate | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 160 (160); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-vuoto | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 190 (194); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-vuoto | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 138 (142); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-vuoto | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 130 (130); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-xref | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 210 (214); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 158 (162); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 150 (150); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-xref-parte | 2010 | ACadSharp | DWG | sì | 226 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 203 (207); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref-parte | 2013 | ACadSharp | DWG | sì | 125 (174) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 151 (155); DETAILVIEWSTYLE, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref-parte | 2018 | ACadSharp | DWG | sì | 228 (0) | 12 (10) | 2 |  / +ACDBPLACEHOLDER, LAYOUT | 0 | 143 (143); DETAILVIEWSTYLE, SECTIONVIEWSTYLE |
| dwg-acis | 2010 | ACadSharp | DXF | no | 226 (174) | 21 (20) | 21 |  / +LAYOUT | 20 | 203 (233); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-acis | 2013 | ACadSharp | DXF | no | 125 (174) | 21 (20) | 21 |  / +LAYOUT | 20 | 152 (180); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-acis | 2018 | ACadSharp | DXF | no | 174 (0) | 21 (20) | 21 |  / +LAYOUT | 20 | 143 (167); ACSH_BOX_CLASS, ACSH_CONE_CLASS, ACSH_CYLINDER_CLASS, ACSH_EXTRUSION_CLASS, ACSH_HISTORY_CLASS, ACSH_REVOLVE_CLASS, ACSH_SPHERE_CLASS, DETAILVIEWSTYLE |
| dwg-blocchi | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 279 (286); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-blocchi | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 229 (234); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-blocchi | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 206 (206); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-entita-base | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 206 (212); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-entita-base | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 156 (160); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-entita-base | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 148 (148); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-grande | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 100188 (100194); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-grande | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 100138 (100142); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-grande | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 100130 (100130); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-layout | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 232 (242); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-layout | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 182 (186); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-layout | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 174 (174); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-non-gestiti | 2010 | ACadSharp | DXF | no | 226 (174) | 21 (20) | 21 |  / +LAYOUT | 20 | 256 (266); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ, XRECORD |
| dwg-non-gestiti | 2013 | ACadSharp | DXF | no | 125 (174) | 21 (20) | 21 |  / +LAYOUT | 20 | 204 (212); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ, XRECORD |
| dwg-non-gestiti | 2018 | ACadSharp | DXF | no | 174 (0) | 21 (20) | 21 |  / +LAYOUT | 20 | 196 (200); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, TABLEGEOMETRY, TEXTOBJECTCONTEXTDATA, UNKNOWN_OBJ |
| dwg-quote | 2010 | ACadSharp | DXF | no | 226 (174) | 14 (13) | 14 |  / +LAYOUT | 13 | 577 (598); DETAILVIEWSTYLE, DICTIONARY, DIMASSOC, LARGE_RADIAL_DIMENSION, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote | 2013 | ACadSharp | DXF | no | 125 (174) | 14 (13) | 14 |  / +LAYOUT | 13 | 527 (546); DETAILVIEWSTYLE, DICTIONARY, DIMASSOC, LARGE_RADIAL_DIMENSION, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote | 2018 | ACadSharp | DXF | no | 174 (0) | 14 (13) | 14 |  / +LAYOUT | 13 | 519 (534); DETAILVIEWSTYLE, DIMASSOC, LARGE_RADIAL_DIMENSION, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-quote-z | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 202 (208); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote-z | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 152 (156); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-quote-z | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 144 (144); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-retini | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 221 (227); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-retini | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 171 (175); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-retini | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 163 (163); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-simbolo | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 223 (229); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 173 (177); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 165 (165); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-simbolo-contatto | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 201 (207); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo-contatto | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 151 (155); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-simbolo-contatto | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 143 (143); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-solid | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 201 (207); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-solid | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 151 (155); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-solid | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 143 (143); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-specchiati | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 208 (214); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-specchiati | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 158 (162); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-specchiati | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 150 (150); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-testi | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 227 (234); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-testi | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 177 (182); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-testi | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 163 (163); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-versioni-rifiutate | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 160 (160); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-vuoto | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 188 (194); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-vuoto | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 138 (142); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-vuoto | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 130 (130); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-xref | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 208 (214); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 158 (162); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 150 (150); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-xref-parte | 2010 | ACadSharp | DXF | no | 226 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 201 (207); DETAILVIEWSTYLE, DICTIONARY, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref-parte | 2013 | ACadSharp | DXF | no | 125 (174) | 11 (10) | 11 |  / +LAYOUT | 10 | 151 (155); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE, XRECORD |
| dwg-xref-parte | 2018 | ACadSharp | DXF | no | 174 (0) | 11 (10) | 11 |  / +LAYOUT | 10 | 143 (143); DETAILVIEWSTYLE, PLACEHOLDER, SECTIONVIEWSTYLE |
| dwg-acis | 2010 | LibreDWG | DWG | sì | 174 (174) | 20 (20) | 0 |  | 0 | 233 (233);  |
| dwg-acis | 2013 | LibreDWG | DWG | sì | 174 (174) | 20 (20) | 0 |  | 0 | 180 (180);  |
| dwg-acis | 2018 | LibreDWG | DWG | sì | 4 (0) | 20 (20) | 0 |  | 0 | 167 (167);  |
| dwg-blocchi | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 286 (286);  |
| dwg-blocchi | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 234 (234);  |
| dwg-blocchi | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 206 (206);  |
| dwg-entita-base | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 212 (212);  |
| dwg-entita-base | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 160 (160);  |
| dwg-entita-base | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 148 (148);  |
| dwg-grande | 2010 | LibreDWG | DWG | no | 174 (174) | 10 (10) | 0 |  | 0 | 100194 (100194);  |
| dwg-grande | 2013 | LibreDWG | DWG | no | 174 (174) | 10 (10) | 0 |  | 0 | 100142 (100142);  |
| dwg-grande | 2018 | LibreDWG | DWG | no | 4 (0) | 10 (10) | 0 |  | 0 | 100130 (100130);  |
| dwg-layout | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 242 (242);  |
| dwg-layout | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 186 (186);  |
| dwg-layout | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 174 (174);  |
| dwg-non-gestiti | 2010 | LibreDWG | DWG | sì | 174 (174) | 20 (20) | 0 |  | 0 | 266 (266);  |
| dwg-non-gestiti | 2013 | LibreDWG | DWG | sì | 174 (174) | 20 (20) | 0 |  | 0 | 212 (212);  |
| dwg-non-gestiti | 2018 | LibreDWG | DWG | sì | 4 (0) | 20 (20) | 0 |  | 0 | 200 (200);  |
| dwg-quote | 2010 | LibreDWG | DWG | sì | 174 (174) | 13 (13) | 0 |  | 0 | 598 (598);  |
| dwg-quote | 2013 | LibreDWG | DWG | sì | 174 (174) | 13 (13) | 0 |  | 0 | 546 (546);  |
| dwg-quote | 2018 | LibreDWG | DWG | sì | 4 (0) | 13 (13) | 0 |  | 0 | 534 (534);  |
| dwg-quote-z | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 208 (208);  |
| dwg-quote-z | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 156 (156);  |
| dwg-quote-z | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 144 (144);  |
| dwg-retini | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 227 (227);  |
| dwg-retini | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 175 (175);  |
| dwg-retini | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 163 (163);  |
| dwg-simbolo | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 229 (229);  |
| dwg-simbolo | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 177 (177);  |
| dwg-simbolo | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 165 (165);  |
| dwg-simbolo-contatto | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 207 (207);  |
| dwg-simbolo-contatto | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 155 (155);  |
| dwg-simbolo-contatto | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 143 (143);  |
| dwg-solid | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 207 (207);  |
| dwg-solid | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 155 (155);  |
| dwg-solid | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 143 (143);  |
| dwg-specchiati | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 214 (214);  |
| dwg-specchiati | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 162 (162);  |
| dwg-specchiati | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 150 (150);  |
| dwg-testi | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 234 (234);  |
| dwg-testi | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 182 (182);  |
| dwg-testi | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 163 (163);  |
| dwg-versioni-rifiutate | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 160 (160);  |
| dwg-vuoto | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 194 (194);  |
| dwg-vuoto | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 142 (142);  |
| dwg-vuoto | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 130 (130);  |
| dwg-xref | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 214 (214);  |
| dwg-xref | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 162 (162);  |
| dwg-xref | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 150 (150);  |
| dwg-xref-parte | 2010 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 207 (207);  |
| dwg-xref-parte | 2013 | LibreDWG | DWG | sì | 174 (174) | 10 (10) | 0 |  | 0 | 155 (155);  |
| dwg-xref-parte | 2018 | LibreDWG | DWG | sì | 4 (0) | 10 (10) | 0 |  | 0 | 143 (143);  |
| dwg-acis | 2010 | LibreDWG | DXF | no | 226 (174) | 20 (20) | 0 |  | 20 | 231 (233); ACSH_CONE_CLASS, ACSH_SPHERE_CLASS, DICTIONARY |
| dwg-acis | 2013 | LibreDWG | DXF | no | 125 (174) | 20 (20) | 0 |  | 20 | 180 (180); ACSH_CONE_CLASS, ACSH_SPHERE_CLASS |
| dwg-acis | 2018 | LibreDWG | DXF | no | 174 (0) | 20 (20) | 0 |  | 17 | 167 (167); ACSH_CONE_CLASS, ACSH_SPHERE_CLASS |
| dwg-blocchi | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 285 (286); DICTIONARY, XRECORD |
| dwg-blocchi | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 235 (234);  |
| dwg-blocchi | 2018 | LibreDWG | DXF | no | 174 (0) | 10 (10) | 0 |  | 7 | 208 (206);  |
| dwg-entita-base | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 212 (212); DICTIONARY |
| dwg-entita-base | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 162 (160);  |
| dwg-entita-base | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 150 (148);  |
| dwg-grande | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 100194 (100194); DICTIONARY |
| dwg-grande | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 100144 (100142);  |
| dwg-grande | 2018 | LibreDWG | DXF | no | 174 (0) | 10 (10) | 0 |  | 7 | 100132 (100130);  |
| dwg-layout | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 238 (242); DICTIONARY, XRECORD |
| dwg-layout | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 188 (186);  |
| dwg-layout | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 176 (174);  |
| dwg-non-gestiti | 2010 | LibreDWG | DXF | no | 226 (174) | 21 (20) | 0 |  / +ACDBPLACEHOLDER | 20 | 262 (266); DICTIONARY, FIELD, TABLEGEOMETRY, XRECORD |
| dwg-non-gestiti | 2013 | LibreDWG | DXF | no | 125 (174) | 21 (20) | 0 |  / +ACDBPLACEHOLDER | 20 | 210 (212); FIELD, TABLEGEOMETRY |
| dwg-non-gestiti | 2018 | LibreDWG | DXF | sì | 174 (0) | 21 (20) | 0 |  / +ACDBPLACEHOLDER | 15 | 198 (200); FIELD, TABLEGEOMETRY |
| dwg-quote | 2010 | LibreDWG | DXF | no | 226 (174) | 13 (13) | 0 |  | 13 | 598 (598); DICTIONARY |
| dwg-quote | 2013 | LibreDWG | DXF | no | 125 (174) | 13 (13) | 0 |  | 13 | 548 (546);  |
| dwg-quote | 2018 | LibreDWG | DXF | sì | 174 (0) | 13 (13) | 0 |  | 10 | 536 (534);  |
| dwg-quote-z | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 208 (208); DICTIONARY |
| dwg-quote-z | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 158 (156);  |
| dwg-quote-z | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 146 (144);  |
| dwg-retini | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 227 (227); DICTIONARY |
| dwg-retini | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 177 (175);  |
| dwg-retini | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 165 (163);  |
| dwg-simbolo | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 229 (229); DICTIONARY |
| dwg-simbolo | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 179 (177);  |
| dwg-simbolo | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 167 (165);  |
| dwg-simbolo-contatto | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 207 (207); DICTIONARY |
| dwg-simbolo-contatto | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 157 (155);  |
| dwg-simbolo-contatto | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 145 (143);  |
| dwg-solid | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 207 (207); DICTIONARY |
| dwg-solid | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 157 (155);  |
| dwg-solid | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 145 (143);  |
| dwg-specchiati | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 214 (214); DICTIONARY |
| dwg-specchiati | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 164 (162);  |
| dwg-specchiati | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 152 (150);  |
| dwg-testi | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 233 (234); DICTIONARY, XRECORD |
| dwg-testi | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 183 (182);  |
| dwg-testi | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 165 (163);  |
| dwg-versioni-rifiutate | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 162 (160);  |
| dwg-vuoto | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 194 (194); DICTIONARY |
| dwg-vuoto | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 144 (142);  |
| dwg-vuoto | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 132 (130);  |
| dwg-xref | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 214 (214); DICTIONARY |
| dwg-xref | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 164 (162);  |
| dwg-xref | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 152 (150);  |
| dwg-xref-parte | 2010 | LibreDWG | DXF | no | 226 (174) | 10 (10) | 0 |  | 10 | 207 (207); DICTIONARY |
| dwg-xref-parte | 2013 | LibreDWG | DXF | no | 125 (174) | 10 (10) | 0 |  | 10 | 157 (155);  |
| dwg-xref-parte | 2018 | LibreDWG | DXF | sì | 174 (0) | 10 (10) | 0 |  | 7 | 145 (143);  |


| Scrittore | Da | File | Aperti | Con classi a versione 0 | Tutte le classi a versione 0 | Con classi mancanti | Con classi a versione cambiata |
|---|---|---|---|---|---|---|---|
| ACadSharp | DWG | 52 | 49 | 52 | 0 | 0 | 0 |
| ACadSharp | DXF | 52 | 0 | 52 | 52 | 0 | 52 |
| LibreDWG | DWG | 52 | 49 | 0 | 0 | 0 | 0 |
| LibreDWG | DXF | 52 | 15 | 0 | 0 | 0 | 52 |

