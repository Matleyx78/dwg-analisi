# Lettura: riepilogo per file

Scritto dalla CI (`bench/run.py read`). Per ogni DWG di prova e per ogni libreria:

- **Letti / sconosciuti / persi:** gli handle del DXF gemello di AutoCAD che la libreria ha decodificato, tenuto come oggetto sconosciuto o non ha nel documento letto (ACadSharp: oggetti del `CadDocument`; LibreDWG: `dwgread -O JSON`, «parz.» = decodificati con bit avanzati).
- **DXF:** il DXF scritto dalla libreria (ACadSharp `DxfWriter`, LibreDWG `dwg2dxf`) confrontato per handle con il gemello: uguali / quasi (solo numeri entro 1e-6) / con codici in più (la libreria aggiunge solo valori facoltativi che AutoCAD non scrive) / diversi / assenti / oggetti in più. Tolleranza 1e-9, ADR 0018 di Tecnigrafo, punto 6.
- **HEADER:** variabili uguali / diverse / assenti.
- **ezdxf:** il DXF della libreria aperto con `ezdxf.recover`: errori e correzioni dell'auditor.

| File | Versione | Oggetti AutoCAD | Libreria | Esito | ms | Letti / sconosciuti / persi | DXF: uguali / quasi / codici in più / diversi / assenti / oggetti in più | HEADER | ezdxf |
|---|---|---|---|---|---|---|---|---|---|
| dwg-acis | 2010 | 233 | ACadSharp | ok | 372 | 141 / 4 / 88 | 41 / 0 / 5 / 42 / 145 / 13 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-acis | 2010 | 233 | LibreDWG | ok | 15 | 155 (+11 parz.) / 1 / 66 | 100 / 0 / 12 / 53 / 68 / 66 | 240 / 10 / 2 | 0 err., 2 corr. |
| dwg-acis | 2013 | 182 | ACadSharp | ok | 424 | 141 / 4 / 37 | 40 / 0 / 8 / 40 / 94 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-acis | 2013 | 182 | LibreDWG | ok | 13 | 155 (+11 parz.) / 1 / 15 | 104 / 0 / 10 / 51 / 17 / 13 | 243 / 8 / 2 | 0 err., 2 corr. |
| dwg-acis | 2018 | 169 | ACadSharp | ok | 418 | 141 / 4 / 24 | 40 / 0 / 8 / 40 / 81 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-acis | 2018 | 169 | LibreDWG | ok | 16 | 155 (+11 parz.) / 1 / 2 | 105 / 0 / 10 / 50 / 4 / 0 | 240 / 11 / 2 | 0 err., 2 corr. |
| dwg-blocchi | 2010 | 285 | ACadSharp | ok | 401 | 204 / 2 / 79 | 52 / 0 / 16 / 83 / 134 / 27 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-blocchi | 2010 | 285 | LibreDWG | ok | 11 | 205 (+1 parz.) / 0 / 79 | 86 / 0 / 79 / 41 / 79 / 80 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | ACadSharp | ok | 410 | 204 / 2 / 29 | 51 / 0 / 16 / 84 / 84 / 23 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | LibreDWG | ok | 7 | 205 (+1 parz.) / 0 / 29 | 133 / 0 / 34 / 39 / 29 / 28 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | ACadSharp | ok | 413 | 204 / 2 / 2 | 51 / 0 / 16 / 84 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | LibreDWG | ok | 6 | 205 (+1 parz.) / 0 / 2 | 134 / 0 / 34 / 38 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | ACadSharp | ok | 393 | 146 / 2 / 64 | 45 / 0 / 13 / 35 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | LibreDWG | ok | 10 | 147 (+1 parz.) / 0 / 64 | 87 / 0 / 21 / 40 / 64 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | ACadSharp | ok | 399 | 146 / 2 / 14 | 44 / 0 / 13 / 36 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | LibreDWG | ok | 6 | 147 (+1 parz.) / 0 / 14 | 98 / 0 / 12 / 38 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | ACadSharp | ok | 431 | 146 / 2 / 2 | 44 / 0 / 13 / 36 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | LibreDWG | ok | 10 | 147 (+1 parz.) / 0 / 2 | 99 / 0 / 11 / 38 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | ACadSharp | ok | 5537 | 100128 / 2 / 64 | 41 / 0 / 5 / 100029 / 119 / 11 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | LibreDWG | ok | 372 | 100129 (+1 parz.) / 0 / 64 | 81 / 0 / 100012 / 37 / 64 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | ACadSharp | ok | 5497 | 100128 / 2 / 14 | 40 / 0 / 5 / 100030 / 69 / 7 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | LibreDWG | ok | 357 | 100129 (+1 parz.) / 0 / 14 | 100085 / 0 / 10 / 35 / 14 / 12 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | ACadSharp | ok | 3528 | 100128 / 2 / 2 | 40 / 0 / 5 / 100030 / 57 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | LibreDWG | ok | 621 | 100129 (+1 parz.) / 0 / 2 | 100086 / 0 / 10 / 34 / 2 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | ACadSharp | ok | 448 | 172 / 2 / 64 | 61 / 0 / 12 / 46 / 119 / 15 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | LibreDWG | ok | 16 | 173 (+1 parz.) / 0 / 64 | 102 / 0 / 22 / 50 / 64 / 68 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | ACadSharp | ok | 393 | 172 / 2 / 14 | 60 / 0 / 12 / 47 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | LibreDWG | ok | 9 | 173 (+1 parz.) / 0 / 14 | 114 / 0 / 14 / 46 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | ACadSharp | ok | 390 | 172 / 2 / 2 | 60 / 0 / 12 / 47 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | LibreDWG | ok | 7 | 173 (+1 parz.) / 0 / 2 | 115 / 0 / 14 / 45 / 2 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | ACadSharp | ok | 444 | 191 / 4 / 70 | 55 / 0 / 39 / 45 / 126 / 17 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | LibreDWG | ok | 13 | 189 (+6 parz.) / 0 / 70 | 115 / 0 / 38 / 42 / 70 / 70 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | ACadSharp | ok | 422 | 191 / 4 / 18 | 54 / 0 / 39 / 46 / 74 / 11 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | LibreDWG | ok | 10 | 189 (+6 parz.) / 0 / 18 | 129 / 0 / 26 / 40 / 18 / 16 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | ACadSharp | ok | 440 | 191 / 4 / 6 | 54 / 0 / 39 / 46 / 62 / 4 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | LibreDWG | ok | 7 | 189 (+6 parz.) / 0 / 6 | 130 / 0 / 14 / 51 / 6 / 4 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | ACadSharp | ok | 413 | 531 / 3 / 64 | 72 / 0 / 256 / 135 / 135 / 12 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | LibreDWG | ok | 14 | 532 (+2 parz.) / 0 / 64 | 115 / 0 / 323 / 95 / 65 / 64 | 242 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2013 | 548 | ACadSharp | ok | 411 | 531 / 3 / 14 | 71 / 0 / 256 / 136 / 85 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2013 | 548 | LibreDWG | ok | 8 | 532 (+2 parz.) / 0 / 14 | 279 / 0 / 161 / 93 / 15 / 12 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2018 | 536 | ACadSharp | ok | 436 | 531 / 3 / 2 | 71 / 0 / 256 / 136 / 73 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2018 | 536 | LibreDWG | ok | 9 | 532 (+2 parz.) / 0 / 2 | 280 / 0 / 135 / 118 / 3 / 0 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote-z | 2010 | 208 | ACadSharp | ok | 385 | 142 / 2 / 64 | 41 / 0 / 14 / 34 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote-z | 2010 | 208 | LibreDWG | ok | 11 | 143 (+1 parz.) / 0 / 64 | 83 / 0 / 22 / 39 / 64 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | ACadSharp | ok | 355 | 142 / 2 / 14 | 40 / 0 / 14 / 35 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | LibreDWG | ok | 7 | 143 (+1 parz.) / 0 / 14 | 96 / 0 / 11 / 37 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | ACadSharp | ok | 401 | 142 / 2 / 2 | 40 / 0 / 14 / 35 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | LibreDWG | ok | 5 | 143 (+1 parz.) / 0 / 2 | 97 / 0 / 11 / 36 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | ACadSharp | ok | 395 | 161 / 2 / 64 | 44 / 0 / 21 / 43 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | LibreDWG | ok | 12 | 162 (+1 parz.) / 0 / 64 | 86 / 0 / 36 / 41 / 64 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | ACadSharp | ok | 401 | 161 / 2 / 14 | 43 / 0 / 21 / 44 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | LibreDWG | ok | 6 | 162 (+1 parz.) / 0 / 14 | 114 / 0 / 10 / 39 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | ACadSharp | ok | 405 | 161 / 2 / 2 | 43 / 0 / 21 / 44 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | LibreDWG | ok | 7 | 162 (+1 parz.) / 0 / 2 | 115 / 0 / 10 / 38 / 2 / 0 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | ACadSharp | ok | 392 | 163 / 2 / 64 | 48 / 0 / 18 / 44 / 119 / 11 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | LibreDWG | ok | 11 | 164 (+1 parz.) / 0 / 64 | 84 / 0 / 44 / 37 / 64 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | ACadSharp | ok | 389 | 163 / 2 / 14 | 47 / 0 / 18 / 45 / 69 / 7 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | LibreDWG | ok | 7 | 164 (+1 parz.) / 0 / 14 | 112 / 0 / 18 / 35 / 14 / 12 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | ACadSharp | ok | 391 | 163 / 2 / 2 | 47 / 0 / 18 / 45 / 57 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | LibreDWG | ok | 7 | 164 (+1 parz.) / 0 / 2 | 113 / 0 / 18 / 34 / 2 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | ACadSharp | ok | 402 | 141 / 2 / 64 | 43 / 0 / 10 / 35 / 119 / 11 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | LibreDWG | ok | 10 | 142 (+1 parz.) / 0 / 64 | 83 / 0 / 23 / 37 / 64 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | ACadSharp | ok | 350 | 141 / 2 / 14 | 42 / 0 / 10 / 36 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | LibreDWG | ok | 9 | 142 (+1 parz.) / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | ACadSharp | ok | 401 | 141 / 2 / 2 | 42 / 0 / 10 / 36 / 57 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | ACadSharp | ok | 393 | 141 / 2 / 64 | 41 / 0 / 7 / 40 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | LibreDWG | ok | 11 | 142 (+1 parz.) / 0 / 64 | 82 / 0 / 12 / 49 / 64 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | ACadSharp | ok | 386 | 141 / 2 / 14 | 40 / 0 / 7 / 41 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | LibreDWG | ok | 13 | 142 (+1 parz.) / 0 / 14 | 86 / 0 / 10 / 47 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | ACadSharp | ok | 402 | 141 / 2 / 2 | 40 / 0 / 7 / 41 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | LibreDWG | ok | 8 | 142 (+1 parz.) / 0 / 2 | 87 / 0 / 10 / 46 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | ACadSharp | ok | 396 | 148 / 2 / 64 | 41 / 0 / 18 / 36 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | LibreDWG | ok | 8 | 149 (+1 parz.) / 0 / 64 | 84 / 0 / 25 / 41 / 64 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | ACadSharp | ok | 392 | 148 / 2 / 14 | 40 / 0 / 18 / 37 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 14 | 95 / 0 / 16 / 39 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | ACadSharp | ok | 382 | 148 / 2 / 2 | 40 / 0 / 18 / 37 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 2 | 96 / 0 / 16 / 38 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | ACadSharp | ok | 379 | 161 / 2 / 70 | 43 / 0 / 27 / 38 / 125 / 18 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | LibreDWG | ok | 11 | 162 (+1 parz.) / 0 / 70 | 89 / 0 / 34 / 40 / 70 / 71 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | ACadSharp | ok | 376 | 161 / 2 / 20 | 42 / 0 / 27 / 39 / 75 / 14 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | LibreDWG | ok | 7 | 162 (+1 parz.) / 0 / 20 | 108 / 0 / 17 / 38 / 20 / 19 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | ACadSharp | ok | 427 | 161 / 2 / 2 | 42 / 0 / 28 / 38 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | LibreDWG | ok | 8 | 162 (+1 parz.) / 0 / 2 | 109 / 0 / 15 / 39 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | ACadSharp | ok | 359 | 158 / 2 / 79 | 44 / 0 / 19 / 42 / 134 / 27 | 180 / 11 / 8 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | LibreDWG | ok | 19 | 159 (+1 parz.) / 0 / 79 | 97 / 0 / 23 / 40 / 79 / 84 | 189 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | ACadSharp | ok | 377 | 158 / 2 / 72 | 43 / 0 / 18 / 44 / 127 / 19 | 186 / 12 / 13 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | LibreDWG | ok | 11 | 159 (+1 parz.) / 0 / 72 | 110 / 0 / 11 / 39 / 72 / 76 | 197 / 12 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | ACadSharp | ok | 380 | 158 / 2 / 65 | 57 / 0 / 13 / 35 / 120 / 13 | 219 / 13 / 19 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | LibreDWG | ok | 12 | 159 (+1 parz.) / 0 / 65 | 111 / 0 / 10 / 39 / 65 / 67 | 239 / 10 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | ACadSharp | ok | 394 | 158 / 2 / 2 | 57 / 0 / 13 / 35 / 57 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | LibreDWG | ok | 6 | 159 (+1 parz.) / 0 / 2 | 111 / 0 / 11 / 38 / 2 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | ACadSharp | ok | 408 | 128 / 2 / 64 | 41 / 0 / 5 / 29 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | LibreDWG | ok | 11 | 129 (+1 parz.) / 0 / 64 | 81 / 0 / 12 / 37 / 64 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | ACadSharp | ok | 431 | 128 / 2 / 14 | 40 / 0 / 5 / 30 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | LibreDWG | ok | 6 | 129 (+1 parz.) / 0 / 14 | 85 / 0 / 10 / 35 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | ACadSharp | ok | 350 | 128 / 2 / 2 | 40 / 0 / 5 / 30 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | LibreDWG | ok | 5 | 129 (+1 parz.) / 0 / 2 | 86 / 0 / 10 / 34 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | ACadSharp | ok | 381 | 148 / 2 / 64 | 44 / 0 / 9 / 36 / 125 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | LibreDWG | ok | 11 | 149 (+1 parz.) / 0 / 64 | 81 / 0 / 21 / 48 / 64 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | ACadSharp | ok | 394 | 148 / 2 / 14 | 43 / 0 / 9 / 37 / 75 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 14 | 91 / 0 / 13 / 46 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | ACadSharp | ok | 374 | 148 / 2 / 2 | 43 / 0 / 9 / 37 / 63 / 0 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | LibreDWG | ok | 6 | 149 (+1 parz.) / 0 / 2 | 92 / 0 / 13 / 45 / 2 / 0 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | ACadSharp | ok | 393 | 141 / 2 / 64 | 43 / 0 / 9 / 36 / 119 / 11 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | LibreDWG | ok | 10 | 142 (+1 parz.) / 0 / 64 | 84 / 0 / 22 / 37 / 64 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | ACadSharp | ok | 403 | 141 / 2 / 14 | 42 / 0 / 9 / 37 / 69 / 7 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | LibreDWG | ok | 6 | 142 (+1 parz.) / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | ACadSharp | ok | 383 | 141 / 2 / 2 | 42 / 0 / 9 / 37 / 57 / 0 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 243 / 8 / 2 | 0 err., 0 corr. |
