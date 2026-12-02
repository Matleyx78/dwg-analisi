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
| dwg-acis | 2010 | 233 | ACadSharp | ok | 429 | 141 / 4 / 22 / 66 | 41 / 0 / 5 / 42 / 145 / 13 | 50 / 0 / 9 / 39 / 135 | 121 / 4 / 16 / 4 / 22 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-acis | 2010 | 233 | LibreDWG | ok | 12 | 155 (+11 parz.) / 1 / 0 / 66 | 100 / 0 / 12 / 53 / 68 / 66 | 161 / 0 / 14 / 54 / 4 | 117 / 6 / 43 / 1 / 0 | 240 / 10 / 2 | 0 err., 2 corr. |
| dwg-acis | 2013 | 182 | ACadSharp | ok | 433 | 141 / 4 / 22 / 15 | 40 / 0 / 8 / 40 / 94 / 8 | 46 / 0 / 8 / 41 / 87 | 133 / 4 / 4 / 4 / 22 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-acis | 2013 | 182 | LibreDWG | ok | 11 | 155 (+11 parz.) / 1 / 0 / 15 | 104 / 0 / 10 / 51 / 17 / 13 | 112 / 0 / 14 / 52 / 4 | 120 / 0 / 46 / 1 / 0 | 243 / 8 / 2 | 0 err., 2 corr. |
| dwg-acis | 2018 | 169 | ACadSharp | ok | 361 | 141 / 4 / 22 / 2 | 40 / 0 / 8 / 40 / 81 / 0 | 40 / 0 / 7 / 40 / 82 | 133 / 4 / 4 / 4 / 22 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-acis | 2018 | 169 | LibreDWG | ok | 9 | 155 (+11 parz.) / 1 / 0 / 2 | 105 / 0 / 10 / 50 / 4 / 0 | 105 / 0 / 13 / 47 / 4 | 122 / 0 / 44 / 1 / 0 | 240 / 11 / 2 | 0 err., 2 corr. |
| dwg-blocchi | 2010 | 285 | ACadSharp | ok | 407 | 204 / 2 / 0 / 79 | 52 / 0 / 16 / 83 / 134 / 27 | 69 / 0 / 17 / 86 / 113 | 182 / 12 / 10 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-blocchi | 2010 | 285 | LibreDWG | ok | 10 | 205 (+1 parz.) / 0 / 0 / 79 | 86 / 0 / 79 / 41 / 79 / 80 | 176 / 0 / 34 / 75 / 0 | 102 / 66 / 38 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | ACadSharp | ok | 455 | 204 / 2 / 0 / 29 | 51 / 0 / 16 / 84 / 84 / 23 | 66 / 0 / 16 / 88 / 65 | 183 / 12 / 9 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | LibreDWG | ok | 9 | 205 (+1 parz.) / 0 / 0 / 29 | 133 / 0 / 34 / 39 / 29 / 28 | 128 / 0 / 34 / 73 / 0 | 170 / 0 / 36 / 0 / 0 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | ACadSharp | ok | 407 | 204 / 2 / 0 / 2 | 51 / 0 / 16 / 84 / 57 / 0 | 49 / 0 / 15 / 84 / 60 | 186 / 12 / 6 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | LibreDWG | ok | 9 | 205 (+1 parz.) / 0 / 0 / 2 | 134 / 0 / 34 / 38 / 2 / 0 | 109 / 0 / 27 / 72 / 0 | 172 / 0 / 34 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | ACadSharp | ok | 408 | 146 / 2 / 0 / 64 | 45 / 0 / 13 / 35 / 119 / 11 | 52 / 0 / 14 / 35 / 111 | 137 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | LibreDWG | ok | 10 | 147 (+1 parz.) / 0 / 0 / 64 | 87 / 0 / 21 / 40 / 64 / 64 | 151 / 0 / 16 / 45 / 0 | 97 / 16 / 35 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | ACadSharp | ok | 376 | 146 / 2 / 0 / 14 | 44 / 0 / 13 / 36 / 69 / 7 | 49 / 0 / 13 / 37 / 63 | 138 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | LibreDWG | ok | 9 | 147 (+1 parz.) / 0 / 0 / 14 | 98 / 0 / 12 / 38 / 14 / 12 | 103 / 0 / 16 / 43 / 0 | 115 / 0 / 33 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | ACadSharp | ok | 386 | 146 / 2 / 0 / 2 | 44 / 0 / 13 / 36 / 57 / 0 | 44 / 0 / 12 / 36 / 58 | 138 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | LibreDWG | ok | 7 | 147 (+1 parz.) / 0 / 0 / 2 | 99 / 0 / 11 / 38 / 2 / 0 | 96 / 0 / 15 / 39 / 0 | 116 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | ACadSharp | ok | 4448 | 100128 / 2 / 0 / 64 | 41 / 0 / 5 / 100029 / 119 / 11 | 48 / 0 / 6 / 100029 / 111 | 100119 / 4 / 5 / 2 / 0 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | LibreDWG | ok | 381 | 100129 (+1 parz.) / 0 / 0 / 64 | 81 / 0 / 100012 / 37 / 64 / 64 | 100142 / 0 / 14 / 38 / 0 | 90 / 100006 / 34 / 0 / 0 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | ACadSharp | ok | 4305 | 100128 / 2 / 0 / 14 | 40 / 0 / 5 / 100030 / 69 / 7 | 45 / 0 / 5 / 100031 / 63 | 100120 / 4 / 4 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | LibreDWG | ok | 392 | 100129 (+1 parz.) / 0 / 0 / 14 | 100085 / 0 / 10 / 35 / 14 / 12 | 100094 / 0 / 14 / 36 / 0 | 100098 / 0 / 32 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | ACadSharp | ok | 3789 | 100128 / 2 / 0 / 2 | 40 / 0 / 5 / 100030 / 57 / 0 | 40 / 0 / 4 / 100030 / 58 | 100120 / 4 / 4 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | LibreDWG | ok | 536 | 100129 (+1 parz.) / 0 / 0 / 2 | 100086 / 0 / 10 / 34 / 2 / 0 | 100087 / 0 / 13 / 32 / 0 | 100100 / 0 / 30 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | ACadSharp | ok | 418 | 172 / 2 / 0 / 64 | 61 / 0 / 12 / 46 / 119 / 15 | 68 / 0 / 13 / 46 / 111 | 161 / 5 / 6 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | LibreDWG | ok | 20 | 173 (+1 parz.) / 0 / 0 / 64 | 102 / 0 / 22 / 50 / 64 / 68 | 168 / 0 / 18 / 52 / 0 | 112 / 18 / 44 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | ACadSharp | ok | 409 | 172 / 2 / 0 / 14 | 60 / 0 / 12 / 47 / 69 / 7 | 65 / 0 / 12 / 48 / 63 | 162 / 5 / 5 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | LibreDWG | ok | 7 | 173 (+1 parz.) / 0 / 0 / 14 | 114 / 0 / 14 / 46 / 14 / 12 | 120 / 0 / 18 / 50 / 0 | 134 / 0 / 40 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | ACadSharp | ok | 358 | 172 / 2 / 0 / 2 | 60 / 0 / 12 / 47 / 57 / 0 | 60 / 0 / 11 / 47 / 58 | 162 / 5 / 5 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | LibreDWG | ok | 6 | 173 (+1 parz.) / 0 / 0 / 2 | 115 / 0 / 14 / 45 / 2 / 0 | 113 / 0 / 17 / 46 / 0 | 136 / 0 / 38 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | ACadSharp | ok | 472 | 191 / 4 / 0 / 70 | 55 / 0 / 39 / 45 / 126 / 17 | 66 / 0 / 40 / 45 / 114 | 178 / 5 / 8 / 4 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | LibreDWG | ok | 12 | 189 (+6 parz.) / 0 / 0 / 70 | 115 / 0 / 38 / 42 / 70 / 70 | 172 / 0 / 20 / 68 / 5 | 138 / 19 / 38 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | ACadSharp | ok | 450 | 191 / 4 / 0 / 18 | 54 / 0 / 39 / 46 / 74 / 11 | 61 / 0 / 39 / 47 / 66 | 180 / 5 / 6 / 4 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | LibreDWG | ok | 7 | 189 (+6 parz.) / 0 / 0 / 18 | 129 / 0 / 26 / 40 / 18 / 16 | 122 / 0 / 20 / 66 / 5 | 159 / 0 / 36 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | ACadSharp | ok | 384 | 191 / 4 / 0 / 6 | 54 / 0 / 39 / 46 / 62 / 4 | 56 / 0 / 38 / 46 / 61 | 180 / 5 / 6 / 4 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | LibreDWG | ok | 8 | 189 (+6 parz.) / 0 / 0 / 6 | 130 / 0 / 14 / 51 / 6 / 4 | 115 / 0 / 19 / 62 / 5 | 149 / 0 / 46 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | ACadSharp | ok | 462 | 531 / 3 / 0 / 64 | 72 / 0 / 256 / 135 / 135 / 12 | 79 / 0 / 257 / 135 / 127 | 490 / 36 / 5 / 3 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | LibreDWG | ok | 13 | 532 (+2 parz.) / 0 / 0 / 64 | 115 / 0 / 323 / 95 / 65 / 64 | 217 / 0 / 56 / 324 / 1 | 183 / 312 / 39 / 0 / 0 | 242 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2013 | 548 | ACadSharp | ok | 420 | 531 / 3 / 0 / 14 | 71 / 0 / 256 / 136 / 85 / 8 | 76 / 0 / 256 / 137 / 79 | 491 / 36 / 4 / 3 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2013 | 548 | LibreDWG | ok | 9 | 532 (+2 parz.) / 0 / 0 / 14 | 279 / 0 / 161 / 93 / 15 / 12 | 169 / 0 / 56 / 322 / 1 | 498 / 0 / 36 / 0 / 0 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2018 | 536 | ACadSharp | ok | 402 | 531 / 3 / 0 / 2 | 71 / 0 / 256 / 136 / 73 / 1 | 71 / 0 / 255 / 136 / 74 | 491 / 36 / 4 / 3 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2018 | 536 | LibreDWG | ok | 9 | 532 (+2 parz.) / 0 / 0 / 2 | 280 / 0 / 135 / 118 / 3 / 0 | 162 / 0 / 55 / 318 / 1 | 474 / 0 / 60 / 0 / 0 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote-z | 2010 | 208 | ACadSharp | ok | 415 | 142 / 2 / 0 / 64 | 41 / 0 / 14 / 34 / 119 / 11 | 48 / 0 / 15 / 34 / 111 | 133 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote-z | 2010 | 208 | LibreDWG | ok | 10 | 143 (+1 parz.) / 0 / 0 / 64 | 83 / 0 / 22 / 39 / 64 / 64 | 151 / 0 / 15 / 42 / 0 | 92 / 18 / 34 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | ACadSharp | ok | 395 | 142 / 2 / 0 / 14 | 40 / 0 / 14 / 35 / 69 / 7 | 45 / 0 / 14 / 36 / 63 | 134 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | LibreDWG | ok | 6 | 143 (+1 parz.) / 0 / 0 / 14 | 96 / 0 / 11 / 37 / 14 / 12 | 103 / 0 / 15 / 40 / 0 | 112 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | ACadSharp | ok | 408 | 142 / 2 / 0 / 2 | 40 / 0 / 14 / 35 / 57 / 0 | 40 / 0 / 13 / 35 / 58 | 134 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | LibreDWG | ok | 6 | 143 (+1 parz.) / 0 / 0 / 2 | 97 / 0 / 11 / 36 / 2 / 0 | 96 / 0 / 14 / 36 / 0 | 114 / 0 / 30 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | ACadSharp | ok | 397 | 161 / 2 / 0 / 64 | 44 / 0 / 21 / 43 / 119 / 11 | 51 / 0 / 14 / 51 / 111 | 150 / 4 / 7 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | LibreDWG | ok | 11 | 162 (+1 parz.) / 0 / 0 / 64 | 86 / 0 / 36 / 41 / 64 / 64 | 168 / 0 / 14 / 45 / 0 | 95 / 32 / 36 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | ACadSharp | ok | 357 | 161 / 2 / 0 / 14 | 43 / 0 / 21 / 44 / 69 / 7 | 48 / 0 / 13 / 53 / 63 | 151 / 4 / 6 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | LibreDWG | ok | 8 | 162 (+1 parz.) / 0 / 0 / 14 | 114 / 0 / 10 / 39 / 14 / 12 | 120 / 0 / 14 / 43 / 0 | 129 / 0 / 34 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | ACadSharp | ok | 403 | 161 / 2 / 0 / 2 | 43 / 0 / 21 / 44 / 57 / 0 | 43 / 0 / 12 / 52 / 58 | 151 / 4 / 6 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | LibreDWG | ok | 6 | 162 (+1 parz.) / 0 / 0 / 2 | 115 / 0 / 10 / 38 / 2 / 0 | 113 / 0 / 13 / 39 / 0 | 131 / 0 / 32 / 0 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | ACadSharp | ok | 386 | 163 / 2 / 0 / 64 | 48 / 0 / 18 / 44 / 119 / 11 | 52 / 0 / 19 / 44 / 114 | 151 / 5 / 7 / 2 / 0 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | LibreDWG | ok | 10 | 164 (+1 parz.) / 0 / 0 / 64 | 84 / 0 / 44 / 37 / 64 / 64 | 157 / 0 / 19 / 53 / 0 | 96 / 35 / 34 / 0 / 0 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | ACadSharp | ok | 402 | 163 / 2 / 0 / 14 | 47 / 0 / 18 / 45 / 69 / 7 | 49 / 0 / 18 / 46 / 66 | 152 / 5 / 6 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | LibreDWG | ok | 6 | 164 (+1 parz.) / 0 / 0 / 14 | 112 / 0 / 18 / 35 / 14 / 12 | 109 / 0 / 19 / 51 / 0 | 133 / 0 / 32 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | ACadSharp | ok | 405 | 163 / 2 / 0 / 2 | 47 / 0 / 18 / 45 / 57 / 0 | 44 / 0 / 17 / 45 / 61 | 152 / 5 / 6 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | LibreDWG | ok | 5 | 164 (+1 parz.) / 0 / 0 / 2 | 113 / 0 / 18 / 34 / 2 / 0 | 102 / 0 / 18 / 47 / 0 | 135 / 0 / 30 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | ACadSharp | ok | 393 | 141 / 2 / 0 / 64 | 43 / 0 / 10 / 35 / 119 / 11 | 50 / 0 / 11 / 35 / 111 | 131 / 4 / 6 / 2 / 0 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | LibreDWG | ok | 10 | 142 (+1 parz.) / 0 / 0 / 64 | 83 / 0 / 23 / 37 / 64 / 64 | 148 / 0 / 15 / 44 / 0 | 93 / 16 / 34 / 0 / 0 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | ACadSharp | ok | 427 | 141 / 2 / 0 / 14 | 42 / 0 / 10 / 36 / 69 / 7 | 47 / 0 / 10 / 37 / 63 | 132 / 4 / 5 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | LibreDWG | ok | 6 | 142 (+1 parz.) / 0 / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 100 / 0 / 15 / 42 / 0 | 111 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | ACadSharp | ok | 383 | 141 / 2 / 0 / 2 | 42 / 0 / 10 / 36 / 57 / 0 | 42 / 0 / 9 / 36 / 58 | 132 / 4 / 5 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 93 / 0 / 14 / 38 / 0 | 113 / 0 / 30 / 0 / 0 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | ACadSharp | ok | 430 | 141 / 2 / 0 / 64 | 41 / 0 / 7 / 40 / 119 / 11 | 48 / 0 / 8 / 40 / 111 | 132 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | LibreDWG | ok | 9 | 142 (+1 parz.) / 0 / 0 / 64 | 82 / 0 / 12 / 49 / 64 / 64 | 143 / 0 / 14 / 50 / 0 | 91 / 17 / 35 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | ACadSharp | ok | 378 | 141 / 2 / 0 / 14 | 40 / 0 / 7 / 41 / 69 / 7 | 45 / 0 / 7 / 42 / 63 | 133 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 0 / 14 | 86 / 0 / 10 / 47 / 14 / 12 | 95 / 0 / 14 / 48 / 0 | 110 / 0 / 33 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | ACadSharp | ok | 391 | 141 / 2 / 0 / 2 | 40 / 0 / 7 / 41 / 57 / 0 | 40 / 0 / 6 / 41 / 58 | 133 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | LibreDWG | ok | 5 | 142 (+1 parz.) / 0 / 0 / 2 | 87 / 0 / 10 / 46 / 2 / 0 | 88 / 0 / 13 / 44 / 0 | 112 / 0 / 31 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | ACadSharp | ok | 426 | 148 / 2 / 0 / 64 | 41 / 0 / 18 / 36 / 119 / 11 | 48 / 0 / 19 / 36 / 111 | 139 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | LibreDWG | ok | 10 | 149 (+1 parz.) / 0 / 0 / 64 | 84 / 0 / 25 / 41 / 64 / 64 | 149 / 0 / 17 / 48 / 0 | 93 / 23 / 34 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | ACadSharp | ok | 369 | 148 / 2 / 0 / 14 | 40 / 0 / 18 / 37 / 69 / 7 | 45 / 0 / 18 / 38 / 63 | 140 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | LibreDWG | ok | 5 | 149 (+1 parz.) / 0 / 0 / 14 | 95 / 0 / 16 / 39 / 14 / 12 | 101 / 0 / 17 / 46 / 0 | 118 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | ACadSharp | ok | 380 | 148 / 2 / 0 / 2 | 40 / 0 / 18 / 37 / 57 / 0 | 40 / 0 / 17 / 37 / 58 | 140 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 0 / 2 | 96 / 0 / 16 / 38 / 2 / 0 | 94 / 0 / 16 / 42 / 0 | 120 / 0 / 30 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | ACadSharp | ok | 401 | 161 / 2 / 0 / 70 | 43 / 0 / 27 / 38 / 125 / 18 | 52 / 0 / 33 / 37 / 111 | 150 / 4 / 7 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | LibreDWG | ok | 10 | 162 (+1 parz.) / 0 / 0 / 70 | 89 / 0 / 34 / 40 / 70 / 71 | 149 / 0 / 27 / 57 / 0 | 100 / 26 / 37 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | ACadSharp | ok | 419 | 161 / 2 / 0 / 20 | 42 / 0 / 27 / 39 / 75 / 14 | 49 / 0 / 32 / 39 / 63 | 151 / 4 / 6 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | LibreDWG | ok | 6 | 162 (+1 parz.) / 0 / 0 / 20 | 108 / 0 / 17 / 38 / 20 / 19 | 101 / 0 / 27 / 55 / 0 | 128 / 0 / 35 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | ACadSharp | ok | 361 | 161 / 2 / 0 / 2 | 42 / 0 / 28 / 38 / 57 / 0 | 42 / 0 / 27 / 38 / 58 | 153 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | LibreDWG | ok | 10 | 162 (+1 parz.) / 0 / 0 / 2 | 109 / 0 / 15 / 39 / 2 / 0 | 90 / 0 / 23 / 52 / 0 | 128 / 0 / 35 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | ACadSharp | ok | 374 | 158 / 2 / 0 / 79 | 44 / 0 / 19 / 42 / 134 / 27 | 73 / 0 / 19 / 33 / 114 | 120 / 15 / 23 / 2 / 0 | 180 / 11 / 8 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | LibreDWG | ok | 15 | 159 (+1 parz.) / 0 / 0 / 79 | 97 / 0 / 23 / 40 / 79 / 84 | 162 / 0 / 10 / 67 / 0 | 104 / 20 / 36 / 0 / 0 | 189 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | ACadSharp | ok | 392 | 158 / 2 / 0 / 72 | 43 / 0 / 18 / 44 / 127 / 19 | 65 / 0 / 18 / 35 / 114 | 130 / 5 / 23 / 2 / 0 | 186 / 12 / 13 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | LibreDWG | ok | 10 | 159 (+1 parz.) / 0 / 0 / 72 | 110 / 0 / 11 / 39 / 72 / 76 | 153 / 0 / 13 / 66 / 0 | 123 / 3 / 34 / 0 / 0 | 197 / 12 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | ACadSharp | ok | 407 | 158 / 2 / 0 / 65 | 57 / 0 / 13 / 35 / 120 / 13 | 65 / 0 / 14 / 35 / 111 | 149 / 4 / 5 / 2 / 0 | 219 / 13 / 19 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | LibreDWG | ok | 22 | 159 (+1 parz.) / 0 / 0 / 65 | 111 / 0 / 10 / 39 / 65 / 67 | 165 / 0 / 16 / 44 / 0 | 126 / 0 / 34 / 0 / 0 | 239 / 10 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | ACadSharp | ok | 389 | 158 / 2 / 0 / 2 | 57 / 0 / 13 / 35 / 57 / 0 | 57 / 0 / 12 / 35 / 58 | 150 / 4 / 4 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | LibreDWG | ok | 5 | 159 (+1 parz.) / 0 / 0 / 2 | 111 / 0 / 11 / 38 / 2 / 0 | 108 / 0 / 15 / 39 / 0 | 128 / 0 / 32 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | ACadSharp | ok | 396 | 128 / 2 / 0 / 64 | 41 / 0 / 5 / 29 / 119 / 11 | 48 / 0 / 6 / 29 / 111 | 119 / 4 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | LibreDWG | ok | 10 | 129 (+1 parz.) / 0 / 0 / 64 | 81 / 0 / 12 / 37 / 64 / 64 | 142 / 0 / 14 / 38 / 0 | 90 / 6 / 34 / 0 / 0 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | ACadSharp | ok | 384 | 128 / 2 / 0 / 14 | 40 / 0 / 5 / 30 / 69 / 7 | 45 / 0 / 5 / 31 / 63 | 120 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | LibreDWG | ok | 5 | 129 (+1 parz.) / 0 / 0 / 14 | 85 / 0 / 10 / 35 / 14 / 12 | 94 / 0 / 14 / 36 / 0 | 98 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | ACadSharp | ok | 386 | 128 / 2 / 0 / 2 | 40 / 0 / 5 / 30 / 57 / 0 | 40 / 0 / 4 / 30 / 58 | 120 / 4 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | LibreDWG | ok | 6 | 129 (+1 parz.) / 0 / 0 / 2 | 86 / 0 / 10 / 34 / 2 / 0 | 87 / 0 / 13 / 32 / 0 | 100 / 0 / 30 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | ACadSharp | ok | 386 | 148 / 2 / 0 / 64 | 44 / 0 / 9 / 36 / 125 / 11 | 51 / 0 / 10 / 36 / 117 | 137 / 4 / 7 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | LibreDWG | ok | 11 | 149 (+1 parz.) / 0 / 0 / 64 | 81 / 0 / 21 / 48 / 64 / 64 | 145 / 0 / 15 / 54 / 0 | 98 / 15 / 37 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | ACadSharp | ok | 396 | 148 / 2 / 0 / 14 | 43 / 0 / 9 / 37 / 75 / 7 | 48 / 0 / 9 / 38 / 69 | 138 / 4 / 6 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | LibreDWG | ok | 8 | 149 (+1 parz.) / 0 / 0 / 14 | 91 / 0 / 13 / 46 / 14 / 12 | 97 / 0 / 15 / 52 / 0 | 115 / 0 / 35 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | ACadSharp | ok | 374 | 148 / 2 / 0 / 2 | 43 / 0 / 9 / 37 / 63 / 0 | 43 / 0 / 8 / 37 / 64 | 138 / 4 / 6 / 2 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 0 / 2 | 92 / 0 / 13 / 45 / 2 / 0 | 90 / 0 / 14 / 48 / 0 | 117 / 0 / 33 / 0 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | ACadSharp | ok | 368 | 141 / 2 / 0 / 64 | 43 / 0 / 9 / 36 / 119 / 11 | 50 / 0 / 10 / 36 / 111 | 131 / 5 / 5 / 2 / 0 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | LibreDWG | ok | 10 | 142 (+1 parz.) / 0 / 0 / 64 | 84 / 0 / 22 / 37 / 64 / 64 | 148 / 0 / 15 / 44 / 0 | 94 / 15 / 34 / 0 / 0 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | ACadSharp | ok | 382 | 141 / 2 / 0 / 14 | 42 / 0 / 9 / 37 / 69 / 7 | 47 / 0 / 9 / 38 / 63 | 132 / 5 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | LibreDWG | ok | 6 | 142 (+1 parz.) / 0 / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 100 / 0 / 15 / 42 / 0 | 111 / 0 / 32 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | ACadSharp | ok | 375 | 141 / 2 / 0 / 2 | 42 / 0 / 9 / 37 / 57 / 0 | 42 / 0 / 8 / 37 / 58 | 132 / 5 / 4 / 2 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 93 / 0 / 14 / 38 / 0 | 113 / 0 / 30 / 0 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
