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
| dwg-ellissi | 2010 | 230 | ACadSharp | ok | 2146 | 164 / 2 / 0 / 64 | 46 / 0 / 22 / 43 / 119 / 11 | 53 / 0 / 23 / 43 / 111 | 153 / 6 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-ellissi | 2010 | 230 | LibreDWG | ok | 5 | 165 (+1 parz.) / 0 / 0 / 64 | 92 / 0 / 36 / 38 / 64 / 64 | 163 / 0 / 14 / 53 / 0 | 103 / 28 / 35 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-ellissi | 2013 | 180 | ACadSharp | ok | 396 | 164 / 2 / 0 / 14 | 45 / 0 / 22 / 44 / 69 / 7 | 50 / 0 / 22 / 45 / 63 | 154 / 6 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-ellissi | 2013 | 180 | LibreDWG | ok | 6 | 165 (+1 parz.) / 0 / 0 / 14 | 118 / 0 / 12 / 36 / 14 / 12 | 115 / 0 / 14 / 51 / 0 | 133 / 0 / 33 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-ellissi | 2018 | 168 | ACadSharp | ok | 365 | 164 / 2 / 0 / 2 | 45 / 0 / 22 / 44 / 57 / 0 | 45 / 0 / 21 / 44 / 58 | 154 / 6 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-ellissi | 2018 | 168 | LibreDWG | ok | 5 | 165 (+1 parz.) / 0 / 0 / 2 | 119 / 0 / 12 / 35 / 2 / 0 | 108 / 0 / 13 / 47 / 0 | 135 / 0 / 31 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2010 | 529 | ACadSharp | ok | 2365 | 463 / 2 / 0 / 64 | 46 / 0 / 320 / 44 / 119 / 11 | 53 / 0 / 320 / 45 / 111 | 454 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2010 | 529 | LibreDWG | ok | 9 | 464 (+1 parz.) / 0 / 0 / 64 | 89 / 0 / 35 / 341 / 64 / 64 | 165 / 0 / 15 / 46 / 303 | 98 / 29 / 338 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2013 | 479 | ACadSharp | ok | 467 | 463 / 2 / 0 / 14 | 45 / 0 / 320 / 45 / 69 / 7 | 50 / 0 / 319 / 47 / 63 | 455 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2013 | 479 | LibreDWG | ok | 7 | 464 (+1 parz.) / 0 / 0 / 14 | 116 / 0 / 10 / 339 / 14 / 12 | 117 / 0 / 15 / 44 / 303 | 129 / 0 / 336 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2018 | 467 | ACadSharp | ok | 477 | 463 / 2 / 0 / 2 | 45 / 0 / 320 / 45 / 57 / 0 | 45 / 0 / 318 / 46 / 58 | 455 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-polilinee-reti | 2018 | 467 | LibreDWG | ok | 6 | 464 (+1 parz.) / 0 / 0 / 2 | 117 / 0 / 10 / 338 / 2 / 0 | 110 / 0 / 14 / 40 / 303 | 131 / 0 / 334 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-spline | 2010 | 229 | ACadSharp | ok | 2360 | 163 / 2 / 0 / 64 | 43 / 0 / 6 / 61 / 119 / 13 | 51 / 0 / 10 / 57 / 111 | 136 / 4 / 23 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-spline | 2010 | 229 | LibreDWG | ok | 9 | 164 (+1 parz.) / 0 / 0 / 64 | 96 / 0 / 20 / 49 / 64 / 66 | 153 / 0 / 14 / 62 / 0 | 105 / 21 / 39 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-spline | 2013 | 179 | ACadSharp | ok | 415 | 163 / 2 / 0 / 14 | 43 / 0 / 6 / 61 / 69 / 7 | 48 / 0 / 9 / 59 / 63 | 138 / 4 / 21 / 2 / 0 | 221 / 12 / 20 | 0 err., 1 corr. |
| dwg-spline | 2013 | 179 | LibreDWG | ok | 6 | 164 (+1 parz.) / 0 / 0 / 14 | 108 / 0 / 10 / 47 / 14 / 12 | 105 / 0 / 14 / 60 / 0 | 121 / 4 / 40 / 0 / 0 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-spline | 2018 | 167 | ACadSharp | ok | 430 | 163 / 2 / 0 / 2 | 43 / 0 / 6 / 61 / 57 / 0 | 43 / 0 / 8 / 58 / 58 | 138 / 4 / 21 / 2 / 0 | 221 / 12 / 20 | 0 err., 1 corr. |
| dwg-spline | 2018 | 167 | LibreDWG | ok | 9 | 164 (+1 parz.) / 0 / 0 / 2 | 109 / 0 / 10 / 46 / 2 / 0 | 98 / 0 / 13 / 56 / 0 | 123 / 4 / 38 / 0 / 0 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-stile-tabella-allineamento | 2018 | 136 | ACadSharp | ok | 449 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-allineamento | 2018 | 136 | LibreDWG | ok | 5 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2010 | 198 | ACadSharp | ok | 2032 | 131 / 2 / 0 / 65 | 41 / 0 / 5 / 32 / 120 / 11 | 48 / 0 / 6 / 32 / 112 | 121 / 4 / 6 / 2 / 0 | 218 / 15 / 19 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2010 | 198 | LibreDWG | ok | 16 | 131 (+2 parz.) / 0 / 0 / 65 | 82 / 0 / 12 / 39 / 65 / 64 | 145 / 0 / 14 / 39 / 0 | 91 / 6 / 36 / 0 / 0 | 238 / 12 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2013 | 148 | ACadSharp | ok | 356 | 131 / 2 / 0 / 15 | 40 / 0 / 5 / 33 / 70 / 7 | 45 / 0 / 5 / 34 / 64 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2013 | 148 | LibreDWG | ok | 7 | 131 (+2 parz.) / 0 / 0 / 15 | 86 / 0 / 10 / 37 / 15 / 12 | 97 / 0 / 14 / 37 / 0 | 99 / 0 / 34 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2018 | 136 | ACadSharp | ok | 388 | 131 / 2 / 0 / 3 | 40 / 0 / 5 / 33 / 58 / 0 | 40 / 0 / 4 / 33 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-base | 2018 | 136 | LibreDWG | ok | 5 | 131 (+2 parz.) / 0 / 0 / 3 | 87 / 0 / 10 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 101 / 0 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-bordi-esterni | 2018 | 136 | ACadSharp | ok | 452 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-bordi-esterni | 2018 | 136 | LibreDWG | ok | 7 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-bordi-interni | 2018 | 136 | ACadSharp | ok | 410 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-bordi-interni | 2018 | 136 | LibreDWG | ok | 6 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-cella | 2018 | 136 | ACadSharp | ok | 391 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-cella | 2018 | 136 | LibreDWG | ok | 5 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-direzione-su | 2018 | 136 | ACadSharp | ok | 425 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-direzione-su | 2018 | 136 | LibreDWG | ok | 5 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-formato | 2018 | 136 | ACadSharp | ok | 428 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-formato | 2018 | 136 | LibreDWG | ok | 8 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-margini | 2018 | 136 | ACadSharp | ok | 497 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-margini | 2018 | 136 | LibreDWG | ok | 5 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-riempimento | 2018 | 136 | ACadSharp | ok | 436 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-riempimento | 2018 | 136 | LibreDWG | ok | 8 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-senza-intestazione | 2018 | 136 | ACadSharp | ok | 494 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-senza-intestazione | 2018 | 136 | LibreDWG | ok | 6 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-senza-titolo | 2018 | 136 | ACadSharp | ok | 488 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-senza-titolo | 2018 | 136 | LibreDWG | ok | 4 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-stile-tabella-testo-dati | 2018 | 136 | ACadSharp | ok | 441 | 131 / 2 / 0 / 3 | 41 / 0 / 5 / 32 / 58 / 0 | 41 / 0 / 4 / 32 / 59 | 122 / 4 / 5 / 2 / 0 | 220 / 13 / 20 | 0 err., 0 corr. |
| dwg-stile-tabella-testo-dati | 2018 | 136 | LibreDWG | ok | 6 | 131 (+2 parz.) / 0 / 0 / 3 | 83 / 0 / 14 / 36 / 3 / 0 | 90 / 0 / 13 / 33 / 0 | 95 / 6 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
