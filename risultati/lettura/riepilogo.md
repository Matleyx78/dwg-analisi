# Lettura: riepilogo per file

Scritto dalla CI (`bench/run.py read`). Per ogni DWG di prova e per ogni libreria:

- **Letti / sconosciuti / persi:** gli handle del DXF gemello di AutoCAD che la libreria ha decodificato, tenuto come oggetto sconosciuto o non ha nel documento letto (ACadSharp: oggetti del `CadDocument`; LibreDWG: `dwgread -O JSON`, «parz.» = decodificati con bit avanzati).
- **DXF:** il DXF scritto dalla libreria (ACadSharp `DxfWriter`, LibreDWG `dwg2dxf`) confrontato per handle con il gemello: uguali / quasi (solo numeri entro 1e-6) / con codici in più (la libreria aggiunge solo valori facoltativi che AutoCAD non scrive) / diversi / assenti / oggetti in più. Tolleranza 1e-9, ADR 0018 di Tecnigrafo, punto 6.
- **Controllo DXF→DXF:** la stessa libreria legge il gemello di AutoCAD e lo riscrive in DXF (ACadSharp `DxfReader` + `DxfWriter`, LibreDWG `dxfwrite`); stesse colonne, senza gli oggetti in più.
- **Dal DWG: ok / con differenze / persi:** per ogni oggetto del gemello, le differenze del DXF che il controllo non ha (codice di gruppo e genere): quelle sono della lettura del DWG, le altre della via DXF. «Persi» = l'oggetto manca solo nella via DWG.
- **HEADER:** variabili uguali / diverse / assenti.
- **ezdxf:** il DXF della libreria aperto con `ezdxf.recover`: errori e correzioni dell'auditor.

| File | Versione | Oggetti AutoCAD | Libreria | Esito | ms | Letti / sconosciuti / persi | DXF: uguali / quasi / codici in più / diversi / assenti / oggetti in più | Controllo DXF→DXF | Dal DWG: ok / con differenze / persi | HEADER | ezdxf |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dwg-acis | 2010 | 233 | ACadSharp | ok | 627 | 141 / 4 / 88 | 41 / 0 / 5 / 42 / 145 / 13 | 50 / 0 / 9 / 39 / 135 | 201 / 20 / 12 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-acis | 2010 | 233 | LibreDWG | ok | 19 | 155 (+11 parz.) / 1 / 66 | 100 / 0 / 12 / 53 / 68 / 66 | 161 / 0 / 14 / 54 / 4 | 118 / 49 / 66 | 240 / 10 / 2 | 0 err., 2 corr. |
| dwg-acis | 2013 | 182 | ACadSharp | ok | 609 | 141 / 4 / 37 | 40 / 0 / 8 / 40 / 94 / 8 | 46 / 0 / 8 / 41 / 87 | 165 / 8 / 9 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-acis | 2013 | 182 | LibreDWG | ok | 16 | 155 (+11 parz.) / 1 / 15 | 104 / 0 / 10 / 51 / 17 / 13 | 112 / 0 / 14 / 52 / 4 | 121 / 46 / 15 | 243 / 8 / 2 | 0 err., 2 corr. |
| dwg-acis | 2018 | 169 | ACadSharp | ok | 739 | 141 / 4 / 24 | 40 / 0 / 8 / 40 / 81 / 0 | 40 / 0 / 7 / 40 / 82 | 160 / 8 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-acis | 2018 | 169 | LibreDWG | ok | 19 | 155 (+11 parz.) / 1 / 2 | 105 / 0 / 10 / 50 / 4 / 0 | 105 / 0 / 13 / 47 / 4 | 123 / 44 / 2 | 240 / 11 / 2 | 0 err., 2 corr. |
| dwg-blocchi | 2010 | 285 | ACadSharp | ok | 709 | 204 / 2 / 79 | 52 / 0 / 16 / 83 / 134 / 27 | 69 / 0 / 17 / 86 / 113 | 238 / 22 / 25 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-blocchi | 2010 | 285 | LibreDWG | ok | 16 | 205 (+1 parz.) / 0 / 79 | 86 / 0 / 79 / 41 / 79 / 80 | 176 / 0 / 34 / 75 / 0 | 102 / 104 / 79 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | ACadSharp | ok | 640 | 204 / 2 / 29 | 51 / 0 / 16 / 84 / 84 / 23 | 66 / 0 / 16 / 88 / 65 | 191 / 21 / 23 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2013 | 235 | LibreDWG | ok | 9 | 205 (+1 parz.) / 0 / 29 | 133 / 0 / 34 / 39 / 29 / 28 | 128 / 0 / 34 / 73 / 0 | 170 / 36 / 29 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | ACadSharp | ok | 638 | 204 / 2 / 2 | 51 / 0 / 16 / 84 / 57 / 0 | 49 / 0 / 15 / 84 / 60 | 189 / 18 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-blocchi | 2018 | 208 | LibreDWG | ok | 9 | 205 (+1 parz.) / 0 / 2 | 134 / 0 / 34 / 38 / 2 / 0 | 109 / 0 / 27 / 72 / 0 | 172 / 34 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | ACadSharp | ok | 663 | 146 / 2 / 64 | 45 / 0 / 13 / 35 / 119 / 11 | 52 / 0 / 14 / 35 / 111 | 193 / 9 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-entita-base | 2010 | 212 | LibreDWG | ok | 15 | 147 (+1 parz.) / 0 / 64 | 87 / 0 / 21 / 40 / 64 / 64 | 151 / 0 / 16 / 45 / 0 | 97 / 51 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | ACadSharp | ok | 665 | 146 / 2 / 14 | 44 / 0 / 13 / 36 / 69 / 7 | 49 / 0 / 13 / 37 / 63 | 146 / 8 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2013 | 162 | LibreDWG | ok | 9 | 147 (+1 parz.) / 0 / 14 | 98 / 0 / 12 / 38 / 14 / 12 | 103 / 0 / 16 / 43 / 0 | 115 / 33 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | ACadSharp | ok | 552 | 146 / 2 / 2 | 44 / 0 / 13 / 36 / 57 / 0 | 44 / 0 / 12 / 36 / 58 | 141 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-entita-base | 2018 | 150 | LibreDWG | ok | 8 | 147 (+1 parz.) / 0 / 2 | 99 / 0 / 11 / 38 / 2 / 0 | 96 / 0 / 15 / 39 / 0 | 116 / 32 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | ACadSharp | ok | 6484 | 100128 / 2 / 64 | 41 / 0 / 5 / 100029 / 119 / 11 | 48 / 0 / 6 / 100029 / 111 | 100175 / 9 / 10 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-grande | 2010 | 100194 | LibreDWG | ok | 577 | 100129 (+1 parz.) / 0 / 64 | 81 / 0 / 100012 / 37 / 64 / 64 | 100142 / 0 / 14 / 38 / 0 | 90 / 100040 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | ACadSharp | ok | 6455 | 100128 / 2 / 14 | 40 / 0 / 5 / 100030 / 69 / 7 | 45 / 0 / 5 / 100031 / 63 | 100128 / 8 / 8 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2013 | 100144 | LibreDWG | ok | 524 | 100129 (+1 parz.) / 0 / 14 | 100085 / 0 / 10 / 35 / 14 / 12 | 100094 / 0 / 14 / 36 / 0 | 100098 / 32 / 14 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | ACadSharp | ok | 4895 | 100128 / 2 / 2 | 40 / 0 / 5 / 100030 / 57 / 0 | 40 / 0 / 4 / 100030 / 58 | 100123 / 8 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-grande | 2018 | 100132 | LibreDWG | ok | 1005 | 100129 (+1 parz.) / 0 / 2 | 100086 / 0 / 10 / 34 / 2 / 0 | 100087 / 0 / 13 / 32 / 0 | 100100 / 30 / 2 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | ACadSharp | ok | 614 | 172 / 2 / 64 | 61 / 0 / 12 / 46 / 119 / 15 | 68 / 0 / 13 / 46 / 111 | 217 / 11 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-layout | 2010 | 238 | LibreDWG | ok | 29 | 173 (+1 parz.) / 0 / 64 | 102 / 0 / 22 / 50 / 64 / 68 | 168 / 0 / 18 / 52 / 0 | 112 / 62 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | ACadSharp | ok | 708 | 172 / 2 / 14 | 60 / 0 / 12 / 47 / 69 / 7 | 65 / 0 / 12 / 48 / 63 | 170 / 10 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2013 | 188 | LibreDWG | ok | 13 | 173 (+1 parz.) / 0 / 14 | 114 / 0 / 14 / 46 / 14 / 12 | 120 / 0 / 18 / 50 / 0 | 134 / 40 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | ACadSharp | ok | 667 | 172 / 2 / 2 | 60 / 0 / 12 / 47 / 57 / 0 | 60 / 0 / 11 / 47 / 58 | 165 / 10 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-layout | 2018 | 176 | LibreDWG | ok | 8 | 173 (+1 parz.) / 0 / 2 | 115 / 0 / 14 / 45 / 2 / 0 | 113 / 0 / 17 / 46 / 0 | 136 / 38 / 2 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | ACadSharp | ok | 767 | 191 / 4 / 70 | 55 / 0 / 39 / 45 / 126 / 17 | 66 / 0 / 40 / 45 / 114 | 238 / 13 / 14 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-non-gestiti | 2010 | 265 | LibreDWG | ok | 17 | 189 (+6 parz.) / 0 / 70 | 115 / 0 / 38 / 42 / 70 / 70 | 172 / 0 / 20 / 68 / 5 | 139 / 57 / 69 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | ACadSharp | ok | 788 | 191 / 4 / 18 | 54 / 0 / 39 / 46 / 74 / 11 | 61 / 0 / 39 / 47 / 66 | 192 / 11 / 10 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2013 | 213 | LibreDWG | ok | 11 | 189 (+6 parz.) / 0 / 18 | 129 / 0 / 26 / 40 / 18 / 16 | 122 / 0 / 20 / 66 / 5 | 160 / 36 / 17 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | ACadSharp | ok | 762 | 191 / 4 / 6 | 54 / 0 / 39 / 46 / 62 / 4 | 56 / 0 / 38 / 46 / 61 | 187 / 11 / 3 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-non-gestiti | 2018 | 201 | LibreDWG | ok | 9 | 189 (+6 parz.) / 0 / 6 | 130 / 0 / 14 / 51 / 6 / 4 | 115 / 0 / 19 / 62 / 5 | 150 / 46 / 5 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | ACadSharp | ok | 661 | 531 / 3 / 64 | 72 / 0 / 256 / 135 / 135 / 12 | 79 / 0 / 257 / 135 / 127 | 547 / 41 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote | 2010 | 598 | LibreDWG | ok | 20 | 532 (+2 parz.) / 0 / 64 | 115 / 0 / 323 / 95 / 65 / 64 | 217 / 0 / 56 / 324 / 1 | 183 / 351 / 64 | 242 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2013 | 548 | ACadSharp | ok | 755 | 531 / 3 / 14 | 71 / 0 / 256 / 136 / 85 / 8 | 76 / 0 / 256 / 137 / 79 | 500 / 40 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2013 | 548 | LibreDWG | ok | 13 | 532 (+2 parz.) / 0 / 14 | 279 / 0 / 161 / 93 / 15 / 12 | 169 / 0 / 56 / 322 / 1 | 498 / 36 / 14 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote | 2018 | 536 | ACadSharp | ok | 593 | 531 / 3 / 2 | 71 / 0 / 256 / 136 / 73 / 1 | 71 / 0 / 255 / 136 / 74 | 495 / 40 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote | 2018 | 536 | LibreDWG | ok | 13 | 532 (+2 parz.) / 0 / 2 | 280 / 0 / 135 / 118 / 3 / 0 | 162 / 0 / 55 / 318 / 1 | 474 / 60 / 2 | 243 / 8 / 2 | 0 err., 1 corr. |
| dwg-quote-z | 2010 | 208 | ACadSharp | ok | 693 | 142 / 2 / 64 | 41 / 0 / 14 / 34 / 119 / 11 | 48 / 0 / 15 / 34 / 111 | 189 / 9 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-quote-z | 2010 | 208 | LibreDWG | ok | 16 | 143 (+1 parz.) / 0 / 64 | 83 / 0 / 22 / 39 / 64 / 64 | 151 / 0 / 15 / 42 / 0 | 92 / 52 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | ACadSharp | ok | 582 | 142 / 2 / 14 | 40 / 0 / 14 / 35 / 69 / 7 | 45 / 0 / 14 / 36 / 63 | 142 / 8 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2013 | 158 | LibreDWG | ok | 8 | 143 (+1 parz.) / 0 / 14 | 96 / 0 / 11 / 37 / 14 / 12 | 103 / 0 / 15 / 40 / 0 | 112 / 32 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | ACadSharp | ok | 643 | 142 / 2 / 2 | 40 / 0 / 14 / 35 / 57 / 0 | 40 / 0 / 13 / 35 / 58 | 137 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-quote-z | 2018 | 146 | LibreDWG | ok | 8 | 143 (+1 parz.) / 0 / 2 | 97 / 0 / 11 / 36 / 2 / 0 | 96 / 0 / 14 / 36 / 0 | 114 / 30 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | ACadSharp | ok | 673 | 161 / 2 / 64 | 44 / 0 / 21 / 43 / 119 / 11 | 51 / 0 / 14 / 51 / 111 | 206 / 11 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-retini | 2010 | 227 | LibreDWG | ok | 18 | 162 (+1 parz.) / 0 / 64 | 86 / 0 / 36 / 41 / 64 / 64 | 168 / 0 / 14 / 45 / 0 | 95 / 68 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | ACadSharp | ok | 675 | 161 / 2 / 14 | 43 / 0 / 21 / 44 / 69 / 7 | 48 / 0 / 13 / 53 / 63 | 159 / 10 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2013 | 177 | LibreDWG | ok | 9 | 162 (+1 parz.) / 0 / 14 | 114 / 0 / 10 / 39 / 14 / 12 | 120 / 0 / 14 / 43 / 0 | 129 / 34 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | ACadSharp | ok | 669 | 161 / 2 / 2 | 43 / 0 / 21 / 44 / 57 / 0 | 43 / 0 / 12 / 52 / 58 | 154 / 10 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-retini | 2018 | 165 | LibreDWG | ok | 8 | 162 (+1 parz.) / 0 / 2 | 115 / 0 / 10 / 38 / 2 / 0 | 113 / 0 / 13 / 39 / 0 | 131 / 32 / 2 | 242 / 9 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | ACadSharp | ok | 720 | 163 / 2 / 64 | 48 / 0 / 18 / 44 / 119 / 11 | 52 / 0 / 19 / 44 / 114 | 207 / 12 / 10 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo | 2010 | 229 | LibreDWG | ok | 16 | 164 (+1 parz.) / 0 / 64 | 84 / 0 / 44 / 37 / 64 / 64 | 157 / 0 / 19 / 53 / 0 | 96 / 69 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | ACadSharp | ok | 570 | 163 / 2 / 14 | 47 / 0 / 18 / 45 / 69 / 7 | 49 / 0 / 18 / 46 / 66 | 160 / 11 / 8 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2013 | 179 | LibreDWG | ok | 12 | 164 (+1 parz.) / 0 / 14 | 112 / 0 / 18 / 35 / 14 / 12 | 109 / 0 / 19 / 51 / 0 | 133 / 32 / 14 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | ACadSharp | ok | 593 | 163 / 2 / 2 | 47 / 0 / 18 / 45 / 57 / 0 | 44 / 0 / 17 / 45 / 61 | 155 / 11 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo | 2018 | 167 | LibreDWG | ok | 11 | 164 (+1 parz.) / 0 / 2 | 113 / 0 / 18 / 34 / 2 / 0 | 102 / 0 / 18 / 47 / 0 | 135 / 30 / 2 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | ACadSharp | ok | 635 | 141 / 2 / 64 | 43 / 0 / 10 / 35 / 119 / 11 | 50 / 0 / 11 / 35 / 111 | 187 / 10 / 10 | 219 / 14 / 19 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2010 | 207 | LibreDWG | ok | 18 | 142 (+1 parz.) / 0 / 64 | 83 / 0 / 23 / 37 / 64 / 64 | 148 / 0 / 15 / 44 / 0 | 93 / 50 / 64 | 239 / 11 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | ACadSharp | ok | 626 | 141 / 2 / 14 | 42 / 0 / 10 / 36 / 69 / 7 | 47 / 0 / 10 / 37 / 63 | 140 / 9 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2013 | 157 | LibreDWG | ok | 8 | 142 (+1 parz.) / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 100 / 0 / 15 / 42 / 0 | 111 / 32 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | ACadSharp | ok | 617 | 141 / 2 / 2 | 42 / 0 / 10 / 36 / 57 / 0 | 42 / 0 / 9 / 36 / 58 | 135 / 9 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-simbolo-contatto | 2018 | 145 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 93 / 0 / 14 / 38 / 0 | 113 / 30 / 2 | 241 / 10 / 2 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | ACadSharp | ok | 636 | 141 / 2 / 64 | 41 / 0 / 7 / 40 / 119 / 11 | 48 / 0 / 8 / 40 / 111 | 188 / 9 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-solid | 2010 | 207 | LibreDWG | ok | 18 | 142 (+1 parz.) / 0 / 64 | 82 / 0 / 12 / 49 / 64 / 64 | 143 / 0 / 14 / 50 / 0 | 91 / 52 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | ACadSharp | ok | 678 | 141 / 2 / 14 | 40 / 0 / 7 / 41 / 69 / 7 | 45 / 0 / 7 / 42 / 63 | 141 / 8 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2013 | 157 | LibreDWG | ok | 7 | 142 (+1 parz.) / 0 / 14 | 86 / 0 / 10 / 47 / 14 / 12 | 95 / 0 / 14 / 48 / 0 | 110 / 33 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | ACadSharp | ok | 589 | 141 / 2 / 2 | 40 / 0 / 7 / 41 / 57 / 0 | 40 / 0 / 6 / 41 / 58 | 136 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-solid | 2018 | 145 | LibreDWG | ok | 10 | 142 (+1 parz.) / 0 / 2 | 87 / 0 / 10 / 46 / 2 / 0 | 88 / 0 / 13 / 44 / 0 | 112 / 31 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | ACadSharp | ok | 631 | 148 / 2 / 64 | 41 / 0 / 18 / 36 / 119 / 11 | 48 / 0 / 19 / 36 / 111 | 195 / 9 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-specchiati | 2010 | 214 | LibreDWG | ok | 15 | 149 (+1 parz.) / 0 / 64 | 84 / 0 / 25 / 41 / 64 / 64 | 149 / 0 / 17 / 48 / 0 | 93 / 57 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | ACadSharp | ok | 594 | 148 / 2 / 14 | 40 / 0 / 18 / 37 / 69 / 7 | 45 / 0 / 18 / 38 / 63 | 148 / 8 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2013 | 164 | LibreDWG | ok | 7 | 149 (+1 parz.) / 0 / 14 | 95 / 0 / 16 / 39 / 14 / 12 | 101 / 0 / 17 / 46 / 0 | 118 / 32 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | ACadSharp | ok | 653 | 148 / 2 / 2 | 40 / 0 / 18 / 37 / 57 / 0 | 40 / 0 / 17 / 37 / 58 | 143 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-specchiati | 2018 | 152 | LibreDWG | ok | 8 | 149 (+1 parz.) / 0 / 2 | 96 / 0 / 16 / 38 / 2 / 0 | 94 / 0 / 16 / 42 / 0 | 120 / 30 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | ACadSharp | ok | 584 | 161 / 2 / 70 | 43 / 0 / 27 / 38 / 125 / 18 | 52 / 0 / 33 / 37 / 111 | 206 / 11 / 16 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-testi | 2010 | 233 | LibreDWG | ok | 21 | 162 (+1 parz.) / 0 / 70 | 89 / 0 / 34 / 40 / 70 / 71 | 149 / 0 / 27 / 57 / 0 | 100 / 63 / 70 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | ACadSharp | ok | 656 | 161 / 2 / 20 | 42 / 0 / 27 / 39 / 75 / 14 | 49 / 0 / 32 / 39 / 63 | 159 / 10 / 14 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2013 | 183 | LibreDWG | ok | 8 | 162 (+1 parz.) / 0 / 20 | 108 / 0 / 17 / 38 / 20 / 19 | 101 / 0 / 27 / 55 / 0 | 128 / 35 / 20 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | ACadSharp | ok | 668 | 161 / 2 / 2 | 42 / 0 / 28 / 38 / 57 / 0 | 42 / 0 / 27 / 38 / 58 | 156 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-testi | 2018 | 165 | LibreDWG | ok | 13 | 162 (+1 parz.) / 0 / 2 | 109 / 0 / 15 / 39 / 2 / 0 | 90 / 0 / 23 / 52 / 0 | 128 / 35 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | ACadSharp | ok | 578 | 158 / 2 / 79 | 44 / 0 / 19 / 42 / 134 / 27 | 73 / 0 / 19 / 33 / 114 | 179 / 38 / 22 | 180 / 11 / 8 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2000 | 239 | LibreDWG | ok | 23 | 159 (+1 parz.) / 0 / 79 | 97 / 0 / 23 / 40 / 79 / 84 | 162 / 0 / 10 / 67 / 0 | 104 / 56 / 79 | 189 / 8 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | ACadSharp | ok | 617 | 158 / 2 / 72 | 43 / 0 / 18 / 44 / 127 / 19 | 65 / 0 / 18 / 35 / 114 | 189 / 28 / 15 | 186 / 12 / 13 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2004 | 232 | LibreDWG | ok | 15 | 159 (+1 parz.) / 0 / 72 | 110 / 0 / 11 / 39 / 72 / 76 | 153 / 0 / 13 / 66 / 0 | 123 / 37 / 72 | 197 / 12 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | ACadSharp | ok | 630 | 158 / 2 / 65 | 57 / 0 / 13 / 35 / 120 / 13 | 65 / 0 / 14 / 35 / 111 | 205 / 9 / 11 | 219 / 13 / 19 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2007 | 225 | LibreDWG | ok | 18 | 159 (+1 parz.) / 0 / 65 | 111 / 0 / 10 / 39 / 65 / 67 | 165 / 0 / 16 / 44 / 0 | 126 / 34 / 65 | 239 / 10 / 2 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | ACadSharp | ok | 647 | 158 / 2 / 2 | 57 / 0 / 13 / 35 / 57 / 0 | 57 / 0 / 12 / 35 / 58 | 153 / 8 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-versioni-rifiutate | 2018 | 162 | LibreDWG | ok | 11 | 159 (+1 parz.) / 0 / 2 | 111 / 0 / 11 / 38 / 2 / 0 | 108 / 0 / 15 / 39 / 0 | 128 / 32 / 2 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | ACadSharp | ok | 572 | 128 / 2 / 64 | 41 / 0 / 5 / 29 / 119 / 11 | 48 / 0 / 6 / 29 / 111 | 175 / 9 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-vuoto | 2010 | 194 | LibreDWG | ok | 20 | 129 (+1 parz.) / 0 / 64 | 81 / 0 / 12 / 37 / 64 / 64 | 142 / 0 / 14 / 38 / 0 | 90 / 40 / 64 | 242 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | ACadSharp | ok | 565 | 128 / 2 / 14 | 40 / 0 / 5 / 30 / 69 / 7 | 45 / 0 / 5 / 31 / 63 | 128 / 8 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2013 | 144 | LibreDWG | ok | 8 | 129 (+1 parz.) / 0 / 14 | 85 / 0 / 10 / 35 / 14 / 12 | 94 / 0 / 14 / 36 / 0 | 98 / 32 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | ACadSharp | ok | 616 | 128 / 2 / 2 | 40 / 0 / 5 / 30 / 57 / 0 | 40 / 0 / 4 / 30 / 58 | 123 / 8 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-vuoto | 2018 | 132 | LibreDWG | ok | 7 | 129 (+1 parz.) / 0 / 2 | 86 / 0 / 10 / 34 / 2 / 0 | 87 / 0 / 13 / 32 / 0 | 100 / 30 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | ACadSharp | ok | 630 | 148 / 2 / 64 | 44 / 0 / 9 / 36 / 125 / 11 | 51 / 0 / 10 / 36 / 117 | 193 / 11 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref | 2010 | 214 | LibreDWG | ok | 19 | 149 (+1 parz.) / 0 / 64 | 81 / 0 / 21 / 48 / 64 / 64 | 145 / 0 / 15 / 54 / 0 | 98 / 52 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | ACadSharp | ok | 634 | 148 / 2 / 14 | 43 / 0 / 9 / 37 / 75 / 7 | 48 / 0 / 9 / 38 / 69 | 146 / 10 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref | 2013 | 164 | LibreDWG | ok | 8 | 149 (+1 parz.) / 0 / 14 | 91 / 0 / 13 / 46 / 14 / 12 | 97 / 0 / 15 / 52 / 0 | 115 / 35 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | ACadSharp | ok | 628 | 148 / 2 / 2 | 43 / 0 / 9 / 37 / 63 / 0 | 43 / 0 / 8 / 37 / 64 | 141 / 10 / 1 | 219 / 14 / 20 | 0 err., 0 corr. |
| dwg-xref | 2018 | 152 | LibreDWG | ok | 10 | 149 (+1 parz.) / 0 / 2 | 92 / 0 / 13 / 45 / 2 / 0 | 90 / 0 / 14 / 48 / 0 | 117 / 33 / 2 | 240 / 11 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | ACadSharp | ok | 580 | 141 / 2 / 64 | 43 / 0 / 9 / 36 / 119 / 11 | 50 / 0 / 10 / 36 / 111 | 187 / 10 / 10 | 221 / 12 / 19 | 0 err., 0 corr. |
| dwg-xref-parte | 2010 | 207 | LibreDWG | ok | 22 | 142 (+1 parz.) / 0 / 64 | 84 / 0 / 22 / 37 / 64 / 64 | 148 / 0 / 15 / 44 / 0 | 94 / 49 / 64 | 241 / 9 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | ACadSharp | ok | 635 | 141 / 2 / 14 | 42 / 0 / 9 / 37 / 69 / 7 | 47 / 0 / 9 / 38 / 63 | 140 / 9 / 8 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2013 | 157 | LibreDWG | ok | 9 | 142 (+1 parz.) / 0 / 14 | 96 / 0 / 12 / 35 / 14 / 12 | 100 / 0 / 15 / 42 / 0 | 111 / 32 / 14 | 243 / 8 / 2 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | ACadSharp | ok | 579 | 141 / 2 / 2 | 42 / 0 / 9 / 37 / 57 / 0 | 42 / 0 / 8 / 37 / 58 | 135 / 9 / 1 | 221 / 12 / 20 | 0 err., 0 corr. |
| dwg-xref-parte | 2018 | 145 | LibreDWG | ok | 11 | 142 (+1 parz.) / 0 / 2 | 97 / 0 / 12 / 34 / 2 / 0 | 93 / 0 / 14 / 38 / 0 | 113 / 30 / 2 | 243 / 8 / 2 | 0 err., 0 corr. |
