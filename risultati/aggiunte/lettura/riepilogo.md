# Lettura: riepilogo per file

Scritto dalla CI (`bench/run.py read`). Per ogni DWG di prova e per ogni libreria:

- **Letti / sconosciuti / persi / non nel DWG:** gli handle del DXF gemello di AutoCAD che la libreria ha decodificato, tenuto come oggetto sconosciuto o non ha nel documento letto (ACadSharp: oggetti del `CadDocument`; LibreDWG: `dwgread -O JSON`, «parz.» = decodificati con bit avanzati). «Non nel DWG» = nessuna delle due librerie trova l'handle nel DWG: AutoCAD scrive quegli oggetti solo nel DXF, o nel DWG con altri handle (gli «oggetti in più» del confronto).
- **DXF:** il DXF scritto dalla libreria (ACadSharp `DxfWriter`, LibreDWG `dwg2dxf`) confrontato per handle con il gemello: uguali / quasi (solo numeri entro 1e-6) / con codici in più (la libreria aggiunge solo valori facoltativi che AutoCAD non scrive) / diversi / assenti / oggetti in più. Tolleranza 1e-9, ADR 0018 di Tecnigrafo, punto 6.
- **Controllo DXF→DXF:** la stessa libreria legge il gemello di AutoCAD e lo riscrive in DXF (ACadSharp `DxfReader` + `DxfWriter`, LibreDWG `dxfwrite`); stesse colonne, senza gli oggetti in più.
- **Dal DWG: ok / solo in più / con differenze / sconosciuti / persi:** per ogni oggetto del gemello, le differenze del DXF che il controllo non ha (codice di gruppo e genere): quelle sono della lettura del DWG, le altre della via DXF. «Solo in più» = dal DWG arrivano solo codici che AutoCAD non scrive (o numeri entro 1e-6); «sconosciuti» e «persi» = l'oggetto non è decodificato o non c'è nel documento letto (esclusi quelli non nel DWG).
- **HEADER:** variabili uguali / diverse / assenti.
- **ezdxf:** il DXF della libreria aperto con `ezdxf.recover`: errori e correzioni dell'auditor.

| File | Versione | Oggetti AutoCAD | Libreria | Esito | ms | Letti / sconosciuti / persi / non nel DWG | DXF: uguali / quasi / codici in più / diversi / assenti / oggetti in più | Controllo DXF→DXF | Dal DWG: ok / solo in più / con differenze / sconosciuti / persi | HEADER | ezdxf |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dwg-polilinee | 2010 | 371 | ACadSharp | ok | 2442 | 305 / 2 / 0 / 64 | 48 / 0 / 146 / 58 / 119 / 11 | 55 / 0 / 147 / 58 / 111 | 194 / 106 / 5 / 2 / 0 | 220 / 13 / 19 | 0 err., 0 corr. |
| dwg-polilinee | 2010 | 371 | LibreDWG | ok | 10 | 306 (+1 parz.) / 0 / 0 / 64 | 145 / 0 / 124 / 38 / 64 / 64 | 231 / 0 / 92 / 48 / 0 | 154 / 118 / 35 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-polilinee | 2013 | 321 | ACadSharp | ok | 2439 | 305 / 2 / 0 / 14 | 47 / 0 / 146 / 59 / 69 / 7 | 52 / 0 / 146 / 60 / 63 | 195 / 106 / 4 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-polilinee | 2013 | 321 | LibreDWG | ok | 6 | 306 (+1 parz.) / 0 / 0 / 14 | 159 / 0 / 112 / 36 / 14 / 12 | 183 / 0 / 92 / 46 / 0 | 172 / 102 / 33 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-polilinee | 2018 | 309 | ACadSharp | ok | 2255 | 305 / 2 / 0 / 2 | 47 / 0 / 146 / 59 / 57 / 0 | 47 / 0 / 145 / 59 / 58 | 195 / 106 / 4 / 2 / 0 | 218 / 15 / 20 | 0 err., 0 corr. |
| dwg-polilinee | 2018 | 309 | LibreDWG | ok | 5 | 306 (+1 parz.) / 0 / 0 / 2 | 160 / 0 / 112 / 35 / 2 / 0 | 176 / 0 / 91 / 42 / 0 | 174 / 102 / 31 / 0 / 0 | 239 / 12 / 2 | 0 err., 0 corr. |
