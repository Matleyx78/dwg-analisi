# Riferimenti a handle che non ci sono

Scritto dalla CI. LibreDWG (`dwg2dxf`) legge ogni DWG riscritto e il suo originale; un riferimento (codici 330–369, 390–399, 480–481) a un handle che nel DXF non c'è è «pendente». Qui solo quelli **nuovi**, che l'originale non ha: oggetto, codice e tipo che l'handle ha nell'originale. Un riferimento nuovo vuol dire che lo scrittore ha perso l'oggetto puntato, o che LibreDWG non riesce più a leggerlo.

| Disegno | Versione | Scrittore | Da | Nuovi | Oggetto, codice → tipo puntato |
|---|---|---|---|---|---|
| dwg-quote | 2010 | ACadSharp | DWG | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-quote | 2013 | ACadSharp | DWG | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-quote | 2018 | ACadSharp | DWG | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-quote | 2010 | ACadSharp | DXF | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-quote | 2013 | ACadSharp | DXF | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-quote | 2018 | ACadSharp | DXF | 28 | DIMENSION 330 → DIMASSOC ×12; LINE 330 → DIMASSOC ×8; CIRCLE 330 → DIMASSOC ×4; ARC 330 → DIMASSOC ×3; ARC_DIMENSION 330 → DIMASSOC ×1 |
| dwg-non-gestiti | 2010 | LibreDWG | DXF | 3 | DICTIONARY 360 → FIELD ×2; XRECORD 360 → ? ×1 |
| dwg-non-gestiti | 2013 | LibreDWG | DXF | 3 | DICTIONARY 360 → FIELD ×2; XRECORD 360 → ? ×1 |
| dwg-non-gestiti | 2018 | LibreDWG | DXF | 3 | DICTIONARY 360 → FIELD ×2; XRECORD 360 → ? ×1 |


| Scrittore | Da | File | Con riferimenti nuovi |
|---|---|---|---|
| ACadSharp | DWG | 52 | 3 |
| ACadSharp | DXF | 52 | 3 |
| LibreDWG | DWG | 52 | 0 |
| LibreDWG | DXF | 52 | 3 |

