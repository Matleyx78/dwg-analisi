# Scrittura: riepilogo per file

Scritto dalla CI (`bench/run.py write`). Ogni libreria riscrive ogni DWG di prova 2010, 2013 e 2018 nella stessa versione, partendo dal DWG (ACadSharp `DwgReader` + `DwgWriter`, LibreDWG `dwgrewrite`) e dal DXF gemello di AutoCAD (ACadSharp `DxfReader` + `DwgWriter`, LibreDWG `dxf2dwg`). I file scritti sono in [`dwg/`](dwg/), elencati con gli hash in [elenco.md](elenco.md).

**Riletto da:** la libreria rilegge il DWG scritto e ne fa il DXF, confrontato per handle con il DXF che la stessa libreria fa dal DWG originale di AutoCAD: uguali / quasi o con codici in più / diversi / persi / in più. Dal DXF, gli oggetti che AutoCAD ha scritto solo nel DWG o solo nel DXF, con handle diversi (i dati di round-trip dei 2010 e 2013, § 2.4 di `docs/analisi.md`), non contano né fra i persi né fra quelli in più. Ciò che cambia l'ha cambiato lo scrittore (o, dal DXF, il lettore DXF). Un file che la libreria che l'ha scritto rilegge uguale ma l'altra no è un indizio, non una prova: il giudice è AutoCAD (passo 4).

| File | Versione | Scrittore | Da | Esito | Byte | ms | Riletto da ACadSharp | Riletto da LibreDWG |
|---|---|---|---|---|---|---|---|---|
| dwg-acis | 2010 | LibreDWG | DWG | ok | 81657 | 13 | ok: 101 / 0 / 0 / 0 / 0 | ok: 225 / 0 / 6 / 0 / 0 |
| dwg-acis | 2010 | LibreDWG | DXF | ok | 35177 | 10 | ok: 69 / 0 / 7 / 12 / 0 | ok: 110 / 1 / 52 / 2 / 0 |
| dwg-acis | 2013 | LibreDWG | DWG | ok | 37625 | 8 | ok: 96 / 0 / 0 / 0 / 0 | ok: 178 / 0 / 0 / 0 / 0 |
| dwg-acis | 2013 | LibreDWG | DXF | ok | 30457 | 8 | ok: 71 / 0 / 5 / 12 / 0 | ok: 129 / 1 / 33 / 2 / 0 |
| dwg-acis | 2018 | LibreDWG | DWG | ok | 36633 | 9 | ok: 88 / 0 / 0 / 0 / 0 | ok: 165 / 0 / 0 / 0 / 0 |
| dwg-acis | 2018 | LibreDWG | DXF | ok | 29433 | 8 | ok: 71 / 0 / 5 / 12 / 0 | ok: 129 / 1 / 33 / 2 / 0 |
| dwg-acis | AC1024 | ACadSharp | DWG | ok | 42007 | 424 | — | — |
| dwg-acis | AC1024 | ACadSharp | DXF | ok | 33550 | 482 | — | — |
| dwg-acis | AC1027 | ACadSharp | DWG | ok | 31871 | 466 | — | — |
| dwg-acis | AC1027 | ACadSharp | DXF | ok | 28607 | 516 | — | — |
| dwg-acis | AC1032 | ACadSharp | DWG | ok | 30976 | 526 | — | — |
| dwg-acis | AC1032 | ACadSharp | DXF | ok | 27711 | 478 | — | — |
| dwg-blocchi | 2010 | LibreDWG | DWG | ok | 67113 | 12 | ok: 178 / 0 / 0 / 0 / 0 | ok: 219 / 0 / 67 / 0 / 0 |
| dwg-blocchi | 2010 | LibreDWG | DXF | ok | 20385 | 9 | ok: 118 / 0 / 18 / 15 / 0 | ok: 94 / 1 / 111 / 0 / 0 |
| dwg-blocchi | 2013 | LibreDWG | DWG | ok | 24369 | 7 | ok: 174 / 0 / 0 / 0 / 0 | ok: 234 / 0 / 0 / 0 / 0 |
| dwg-blocchi | 2013 | LibreDWG | DXF | ok | 19153 | 7 | ok: 122 / 0 / 16 / 13 / 0 | ok: 160 / 1 / 45 / 0 / 0 |
| dwg-blocchi | 2018 | LibreDWG | DWG | ok | 23025 | 8 | ok: 151 / 0 / 0 / 0 / 0 | ok: 206 / 0 / 0 / 0 / 0 |
| dwg-blocchi | 2018 | LibreDWG | DXF | ok | 17649 | 7 | ok: 120 / 0 / 16 / 15 / 0 | ok: 160 / 1 / 45 / 0 / 0 |
| dwg-blocchi | AC1024 | ACadSharp | DWG | ok | 27373 | 444 | — | — |
| dwg-blocchi | AC1024 | ACadSharp | DXF | ok | 21443 | 436 | — | — |
| dwg-blocchi | AC1027 | ACadSharp | DWG | ok | 17389 | 411 | — | — |
| dwg-blocchi | AC1027 | ACadSharp | DXF | ok | 16618 | 403 | — | — |
| dwg-blocchi | AC1032 | ACadSharp | DWG | ok | 16079 | 396 | — | — |
| dwg-blocchi | AC1032 | ACadSharp | DXF | ok | 15309 | 430 | — | — |
| dwg-entita-base | 2010 | LibreDWG | DWG | ok | 61673 | 12 | ok: 104 / 0 / 0 / 0 / 0 | ok: 196 / 0 / 16 / 0 / 0 |
| dwg-entita-base | 2010 | LibreDWG | DXF | ok | 17025 | 8 | ok: 83 / 0 / 9 / 1 / 0 | ok: 98 / 1 / 49 / 0 / 0 |
| dwg-entita-base | 2013 | LibreDWG | DWG | ok | 19761 | 7 | ok: 100 / 0 / 0 / 0 / 0 | ok: 160 / 0 / 0 / 0 / 0 |
| dwg-entita-base | 2013 | LibreDWG | DXF | ok | 15281 | 7 | ok: 85 / 0 / 7 / 1 / 0 | ok: 114 / 1 / 33 / 0 / 0 |
| dwg-entita-base | 2018 | LibreDWG | DWG | ok | 18897 | 7 | ok: 93 / 0 / 0 / 0 / 0 | ok: 148 / 0 / 0 / 0 / 0 |
| dwg-entita-base | 2018 | LibreDWG | DXF | ok | 14353 | 9 | ok: 85 / 0 / 7 / 1 / 0 | ok: 113 / 1 / 34 / 0 / 0 |
| dwg-entita-base | AC1024 | ACadSharp | DWG | ok | 22698 | 382 | — | — |
| dwg-entita-base | AC1024 | ACadSharp | DXF | ok | 17988 | 404 | — | — |
| dwg-entita-base | AC1027 | ACadSharp | DWG | ok | 14256 | 421 | — | — |
| dwg-entita-base | AC1027 | ACadSharp | DXF | ok | 13549 | 399 | — | — |
| dwg-entita-base | AC1032 | ACadSharp | DWG | ok | 13488 | 412 | — | — |
| dwg-entita-base | AC1032 | ACadSharp | DXF | ok | 12813 | 404 | — | — |
| dwg-grande | 2010 | LibreDWG | DWG | ok | 1969102 | 977 | ok: 81 / 0 / 2 / 100003 / 0 | ok: 187 / 0 / 7 / 100000 / 0 |
| dwg-grande | 2010 | LibreDWG | DXF | ok | 1944390 | 880 | ok: 63 / 0 / 8 / 100004 / 0 | ok: 89 / 1 / 40 / 100000 / 0 |
| dwg-grande | 2013 | LibreDWG | DWG | ok | 1953430 | 618 | ok: 77 / 0 / 2 / 100003 / 0 | ok: 141 / 0 / 1 / 100000 / 0 |
| dwg-grande | 2013 | LibreDWG | DXF | ok | 1968150 | 991 | ok: 64 / 0 / 7 / 100004 / 0 | ok: 97 / 1 / 32 / 100000 / 0 |
| dwg-grande | 2018 | LibreDWG | DWG | ok | 1953206 | 598 | ok: 70 / 0 / 2 / 100003 / 0 | ok: 129 / 0 / 1 / 100000 / 0 |
| dwg-grande | 2018 | LibreDWG | DXF | ok | 1966710 | 822 | ok: 64 / 0 / 7 / 100004 / 0 | ok: 97 / 1 / 32 / 100000 / 0 |
| dwg-grande | AC1024 | ACadSharp | DWG | ok | 2250375 | 2405 | — | — |
| dwg-grande | AC1024 | ACadSharp | DXF | ok | 2248005 | 3315 | — | — |
| dwg-grande | AC1027 | ACadSharp | DWG | ok | 2251674 | 2253 | — | — |
| dwg-grande | AC1027 | ACadSharp | DXF | ok | 2268781 | 3379 | — | — |
| dwg-grande | AC1032 | ACadSharp | DWG | ok | 2250714 | 2519 | — | — |
| dwg-grande | AC1032 | ACadSharp | DXF | ok | 2268138 | 3172 | — | — |
| dwg-layout | 2010 | LibreDWG | DWG | ok | 74465 | 19 | ok: 134 / 0 / 0 / 0 / 0 | ok: 222 / 0 / 20 / 0 / 0 |
| dwg-layout | 2010 | LibreDWG | DXF | ok | 18401 | 9 | ok: 107 / 0 / 11 / 1 / 0 | ok: 111 / 1 / 62 / 0 / 0 |
| dwg-layout | 2013 | LibreDWG | DWG | ok | 23217 | 14 | ok: 126 / 0 / 0 / 0 / 0 | ok: 186 / 0 / 0 / 0 / 0 |
| dwg-layout | 2013 | LibreDWG | DXF | ok | 17713 | 7 | ok: 111 / 0 / 7 / 1 / 0 | ok: 133 / 1 / 40 / 0 / 0 |
| dwg-layout | 2018 | LibreDWG | DWG | ok | 22257 | 7 | ok: 119 / 0 / 0 / 0 / 0 | ok: 174 / 0 / 0 / 0 / 0 |
| dwg-layout | 2018 | LibreDWG | DXF | ok | 16849 | 7 | ok: 111 / 0 / 7 / 1 / 0 | ok: 133 / 1 / 40 / 0 / 0 |
| dwg-layout | AC1024 | ACadSharp | DWG | ok | 34629 | 400 | — | — |
| dwg-layout | AC1024 | ACadSharp | DXF | ok | 19556 | 447 | — | — |
| dwg-layout | AC1027 | ACadSharp | DWG | ok | 15345 | 420 | — | — |
| dwg-layout | AC1027 | ACadSharp | DXF | ok | 14637 | 436 | — | — |
| dwg-layout | AC1032 | ACadSharp | DWG | ok | 14576 | 398 | — | — |
| dwg-layout | AC1032 | ACadSharp | DXF | ok | 13805 | 431 | — | — |
| dwg-non-gestiti | 2010 | LibreDWG | DWG | ok | 71665 | 15 | ok: 156 / 0 / 0 / 0 / 0 | ok: 244 / 0 / 21 / 0 / 0 |
| dwg-non-gestiti | 2010 | LibreDWG | DXF | ok | 21505 | 13 | eccezione | ok: 111 / 1 / 79 / 4 / 1 |
| dwg-non-gestiti | 2013 | LibreDWG | DWG | ok | 28921 | 9 | ok: 150 / 0 / 0 / 0 / 0 | ok: 211 / 0 / 0 / 0 / 0 |
| dwg-non-gestiti | 2013 | LibreDWG | DXF | ok | 20145 | 15 | eccezione | ok: 130 / 1 / 60 / 4 / 1 |
| dwg-non-gestiti | 2018 | LibreDWG | DWG | ok | 28185 | 11 | ok: 143 / 0 / 0 / 0 / 0 | ok: 199 / 0 / 0 / 0 / 0 |
| dwg-non-gestiti | 2018 | LibreDWG | DXF | ok | 19249 | 20 | eccezione | ok: 128 / 1 / 62 / 4 / 1 |
| dwg-non-gestiti | AC1024 | ACadSharp | DWG | ok | 28589 | 422 | — | — |
| dwg-non-gestiti | AC1024 | ACadSharp | DXF | ok | 21924 | 567 | — | — |
| dwg-non-gestiti | AC1027 | ACadSharp | DWG | ok | 18767 | 458 | — | — |
| dwg-non-gestiti | AC1027 | ACadSharp | DXF | ok | 17037 | 506 | — | — |
| dwg-non-gestiti | AC1032 | ACadSharp | DWG | ok | 18095 | 448 | — | — |
| dwg-non-gestiti | AC1032 | ACadSharp | DXF | ok | 16398 | 565 | — | — |
| dwg-quote | 2010 | LibreDWG | DWG | ok | 79953 | 18 | ok: 474 / 0 / 1 / 0 / 0 | ok: 283 / 0 / 314 / 0 / 0 |
| dwg-quote | 2010 | LibreDWG | DXF | ok | 34185 | 12 | ok: 159 / 0 / 303 / 1 / 1 | ok: 152 / 4 / 377 / 0 / 0 |
| dwg-quote | 2013 | LibreDWG | DWG | ok | 37689 | 19 | ok: 471 / 0 / 0 / 0 / 0 | ok: 545 / 0 / 0 / 0 / 0 |
| dwg-quote | 2013 | LibreDWG | DXF | ok | 32985 | 13 | ok: 161 / 0 / 301 / 1 / 1 | ok: 205 / 23 / 305 / 0 / 0 |
| dwg-quote | 2018 | LibreDWG | DWG | ok | 37817 | 10 | ok: 464 / 0 / 0 / 0 / 0 | ok: 533 / 0 / 0 / 0 / 0 |
| dwg-quote | 2018 | LibreDWG | DXF | ok | 32089 | 12 | ok: 161 / 0 / 301 / 1 / 1 | ok: 205 / 23 / 305 / 0 / 0 |
| dwg-quote | AC1024 | ACadSharp | DWG | ok | 39094 | 432 | — | — |
| dwg-quote | AC1024 | ACadSharp | DXF | ok | 32617 | 434 | — | — |
| dwg-quote | AC1027 | ACadSharp | DWG | ok | 28954 | 408 | — | — |
| dwg-quote | AC1027 | ACadSharp | DXF | ok | 28315 | 527 | — | — |
| dwg-quote | AC1032 | ACadSharp | DWG | ok | 28855 | 428 | — | — |
| dwg-quote | AC1032 | ACadSharp | DXF | ok | 28056 | 455 | — | — |
| dwg-quote-z | 2010 | LibreDWG | DWG | ok | 60457 | 11 | ok: 100 / 0 / 0 / 0 / 0 | ok: 190 / 0 / 18 / 0 / 0 |
| dwg-quote-z | 2010 | LibreDWG | DXF | ok | 16609 | 8 | ok: 80 / 0 / 8 / 1 / 0 | ok: 92 / 1 / 51 / 0 / 0 |
| dwg-quote-z | 2013 | LibreDWG | DWG | ok | 18801 | 6 | ok: 96 / 0 / 0 / 0 / 0 | ok: 156 / 0 / 0 / 0 / 0 |
| dwg-quote-z | 2013 | LibreDWG | DXF | ok | 14609 | 7 | ok: 82 / 0 / 6 / 1 / 0 | ok: 112 / 1 / 31 / 0 / 0 |
| dwg-quote-z | 2018 | LibreDWG | DWG | ok | 17873 | 14 | ok: 89 / 0 / 0 / 0 / 0 | ok: 144 / 0 / 0 / 0 / 0 |
| dwg-quote-z | 2018 | LibreDWG | DXF | ok | 13681 | 7 | ok: 82 / 0 / 6 / 1 / 0 | ok: 112 / 1 / 31 / 0 / 0 |
| dwg-quote-z | AC1024 | ACadSharp | DWG | ok | 21645 | 401 | — | — |
| dwg-quote-z | AC1024 | ACadSharp | DXF | ok | 17797 | 405 | — | — |
| dwg-quote-z | AC1027 | ACadSharp | DWG | ok | 13872 | 395 | — | — |
| dwg-quote-z | AC1027 | ACadSharp | DXF | ok | 13165 | 413 | — | — |
| dwg-quote-z | AC1032 | ACadSharp | DWG | ok | 13072 | 411 | — | — |
| dwg-quote-z | AC1032 | ACadSharp | DXF | ok | 12365 | 417 | — | — |
| dwg-retini | 2010 | LibreDWG | DWG | ok | 69545 | 13 | ok: 119 / 0 / 0 / 0 / 0 | ok: 194 / 0 / 33 / 0 / 0 |
| dwg-retini | 2010 | LibreDWG | DXF | ok | 19777 | 8 | ok: 91 / 0 / 16 / 1 / 0 | ok: 96 / 1 / 66 / 0 / 0 |
| dwg-retini | 2013 | LibreDWG | DWG | ok | 26545 | 7 | ok: 115 / 0 / 0 / 0 / 0 | ok: 175 / 0 / 0 / 0 / 0 |
| dwg-retini | 2013 | LibreDWG | DXF | ok | 19857 | 8 | ok: 93 / 0 / 14 / 1 / 0 | ok: 128 / 1 / 34 / 0 / 0 |
| dwg-retini | 2018 | LibreDWG | DWG | ok | 25649 | 7 | ok: 108 / 0 / 0 / 0 / 0 | ok: 163 / 0 / 0 / 0 / 0 |
| dwg-retini | 2018 | LibreDWG | DXF | ok | 18961 | 7 | ok: 93 / 0 / 14 / 1 / 0 | ok: 128 / 1 / 34 / 0 / 0 |
| dwg-retini | AC1024 | ACadSharp | DWG | ok | 29801 | 412 | — | — |
| dwg-retini | AC1024 | ACadSharp | DXF | ok | 20770 | 491 | — | — |
| dwg-retini | AC1027 | ACadSharp | DWG | ok | 16656 | 456 | — | — |
| dwg-retini | AC1027 | ACadSharp | DXF | ok | 15949 | 443 | — | — |
| dwg-retini | AC1032 | ACadSharp | DWG | ok | 15856 | 413 | — | — |
| dwg-retini | AC1032 | ACadSharp | DXF | ok | 15149 | 419 | — | — |
| dwg-simbolo | 2010 | LibreDWG | DWG | ok | 60553 | 12 | ok: 121 / 0 / 0 / 0 / 0 | ok: 194 / 0 / 35 / 0 / 0 |
| dwg-simbolo | 2010 | LibreDWG | DXF | ok | 17249 | 8 | ok: 90 / 0 / 13 / 7 / 0 | ok: 93 / 1 / 71 / 0 / 0 |
| dwg-simbolo | 2013 | LibreDWG | DWG | ok | 19121 | 8 | ok: 117 / 0 / 0 / 0 / 0 | ok: 177 / 0 / 0 / 0 / 0 |
| dwg-simbolo | 2013 | LibreDWG | DXF | ok | 15025 | 13 | ok: 92 / 0 / 11 / 7 / 0 | ok: 128 / 1 / 36 / 0 / 0 |
| dwg-simbolo | 2018 | LibreDWG | DWG | ok | 18225 | 7 | ok: 110 / 0 / 0 / 0 / 0 | ok: 165 / 0 / 0 / 0 / 0 |
| dwg-simbolo | 2018 | LibreDWG | DXF | ok | 14097 | 7 | ok: 92 / 0 / 11 / 7 / 0 | ok: 128 / 1 / 36 / 0 / 0 |
| dwg-simbolo | AC1024 | ACadSharp | DWG | ok | 21420 | 416 | — | — |
| dwg-simbolo | AC1024 | ACadSharp | DXF | ok | 18309 | 420 | — | — |
| dwg-simbolo | AC1027 | ACadSharp | DWG | ok | 14352 | 393 | — | — |
| dwg-simbolo | AC1027 | ACadSharp | DXF | ok | 13645 | 457 | — | — |
| dwg-simbolo | AC1032 | ACadSharp | DWG | ok | 13552 | 413 | — | — |
| dwg-simbolo | AC1032 | ACadSharp | DXF | ok | 12845 | 425 | — | — |
| dwg-simbolo-contatto | 2010 | LibreDWG | DWG | ok | 60553 | 12 | ok: 99 / 0 / 0 / 0 / 0 | ok: 191 / 0 / 16 / 0 / 0 |
| dwg-simbolo-contatto | 2010 | LibreDWG | DXF | ok | 16289 | 8 | ok: 79 / 0 / 8 / 1 / 0 | ok: 92 / 1 / 50 / 0 / 0 |
| dwg-simbolo-contatto | 2013 | LibreDWG | DWG | ok | 18673 | 7 | ok: 95 / 0 / 0 / 0 / 0 | ok: 155 / 0 / 0 / 0 / 0 |
| dwg-simbolo-contatto | 2013 | LibreDWG | DXF | ok | 14417 | 7 | ok: 81 / 0 / 6 / 1 / 0 | ok: 109 / 1 / 33 / 0 / 0 |
| dwg-simbolo-contatto | 2018 | LibreDWG | DWG | ok | 17745 | 11 | ok: 88 / 0 / 0 / 0 / 0 | ok: 143 / 0 / 0 / 0 / 0 |
| dwg-simbolo-contatto | 2018 | LibreDWG | DXF | ok | 13489 | 7 | ok: 81 / 0 / 6 / 1 / 0 | ok: 109 / 1 / 33 / 0 / 0 |
| dwg-simbolo-contatto | AC1024 | ACadSharp | DWG | ok | 21931 | 424 | — | — |
| dwg-simbolo-contatto | AC1024 | ACadSharp | DXF | ok | 17381 | 408 | — | — |
| dwg-simbolo-contatto | AC1027 | ACadSharp | DWG | ok | 13616 | 418 | — | — |
| dwg-simbolo-contatto | AC1027 | ACadSharp | DXF | ok | 12877 | 415 | — | — |
| dwg-simbolo-contatto | AC1032 | ACadSharp | DWG | ok | 12816 | 407 | — | — |
| dwg-simbolo-contatto | AC1032 | ACadSharp | DXF | ok | 12074 | 408 | — | — |
| dwg-solid | 2010 | LibreDWG | DWG | ok | 61513 | 17 | ok: 99 / 0 / 0 / 0 / 0 | ok: 190 / 0 / 17 / 0 / 0 |
| dwg-solid | 2010 | LibreDWG | DXF | ok | 16481 | 8 | ok: 79 / 0 / 8 / 1 / 0 | ok: 92 / 1 / 50 / 0 / 0 |
| dwg-solid | 2013 | LibreDWG | DWG | ok | 18897 | 8 | ok: 95 / 0 / 0 / 0 / 0 | ok: 155 / 0 / 0 / 0 / 0 |
| dwg-solid | 2013 | LibreDWG | DXF | ok | 14577 | 9 | ok: 81 / 0 / 6 / 1 / 0 | ok: 110 / 1 / 32 / 0 / 0 |
| dwg-solid | 2018 | LibreDWG | DWG | ok | 17937 | 6 | ok: 88 / 0 / 0 / 0 / 0 | ok: 143 / 0 / 0 / 0 / 0 |
| dwg-solid | 2018 | LibreDWG | DXF | ok | 13681 | 7 | ok: 81 / 0 / 6 / 1 / 0 | ok: 110 / 1 / 32 / 0 / 0 |
| dwg-solid | AC1024 | ACadSharp | DWG | ok | 22697 | 401 | — | — |
| dwg-solid | AC1024 | ACadSharp | DXF | ok | 17573 | 401 | — | — |
| dwg-solid | AC1027 | ACadSharp | DWG | ok | 13744 | 413 | — | — |
| dwg-solid | AC1027 | ACadSharp | DXF | ok | 13069 | 394 | — | — |
| dwg-solid | AC1032 | ACadSharp | DWG | ok | 13008 | 418 | — | — |
| dwg-solid | AC1032 | ACadSharp | DXF | ok | 12266 | 411 | — | — |
| dwg-specchiati | 2010 | LibreDWG | DWG | ok | 60361 | 11 | ok: 106 / 0 / 0 / 0 / 0 | ok: 191 / 0 / 23 / 0 / 0 |
| dwg-specchiati | 2010 | LibreDWG | DXF | ok | 17153 | 8 | ok: 87 / 0 / 7 / 1 / 0 | ok: 93 / 1 / 56 / 0 / 0 |
| dwg-specchiati | 2013 | LibreDWG | DWG | ok | 19057 | 7 | ok: 102 / 0 / 0 / 0 / 0 | ok: 162 / 0 / 0 / 0 / 0 |
| dwg-specchiati | 2013 | LibreDWG | DXF | ok | 14929 | 7 | ok: 89 / 0 / 5 / 1 / 0 | ok: 118 / 1 / 31 / 0 / 0 |
| dwg-specchiati | 2018 | LibreDWG | DWG | ok | 18161 | 9 | ok: 95 / 0 / 0 / 0 / 0 | ok: 150 / 0 / 0 / 0 / 0 |
| dwg-specchiati | 2018 | LibreDWG | DXF | ok | 14033 | 8 | ok: 89 / 0 / 5 / 1 / 0 | ok: 118 / 1 / 31 / 0 / 0 |
| dwg-specchiati | AC1024 | ACadSharp | DWG | ok | 21520 | 433 | — | — |
| dwg-specchiati | AC1024 | ACadSharp | DXF | ok | 18116 | 426 | — | — |
| dwg-specchiati | AC1027 | ACadSharp | DWG | ok | 14288 | 393 | — | — |
| dwg-specchiati | AC1027 | ACadSharp | DXF | ok | 13549 | 423 | — | — |
| dwg-specchiati | AC1032 | ACadSharp | DWG | ok | 13488 | 382 | — | — |
| dwg-specchiati | AC1032 | ACadSharp | DXF | ok | 12749 | 431 | — | — |
| dwg-testi | 2010 | LibreDWG | DWG | ok | 66185 | 22 | ok: 126 / 0 / 0 / 0 / 0 | ok: 208 / 0 / 26 / 0 / 0 |
| dwg-testi | 2010 | LibreDWG | DXF | ok | 20161 | 15 | ok: 94 / 0 / 13 / 1 / 0 | ok: 97 / 1 / 65 / 0 / 0 |
| dwg-testi | 2013 | LibreDWG | DWG | ok | 23505 | 9 | ok: 122 / 0 / 0 / 0 / 0 | ok: 182 / 0 / 0 / 0 / 0 |
| dwg-testi | 2013 | LibreDWG | DXF | ok | 18513 | 7 | ok: 96 / 0 / 11 / 1 / 0 | ok: 125 / 1 / 37 / 0 / 0 |
| dwg-testi | 2018 | LibreDWG | DWG | ok | 21841 | 7 | ok: 108 / 0 / 0 / 0 / 0 | ok: 163 / 0 / 0 / 0 / 0 |
| dwg-testi | 2018 | LibreDWG | DXF | ok | 16753 | 7 | ok: 96 / 0 / 11 / 1 / 0 | ok: 123 / 1 / 39 / 0 / 0 |
| dwg-testi | AC1024 | ACadSharp | DWG | ok | 26667 | 421 | — | — |
| dwg-testi | AC1024 | ACadSharp | DXF | ok | 21282 | 406 | — | — |
| dwg-testi | AC1027 | ACadSharp | DWG | ok | 17168 | 419 | — | — |
| dwg-testi | AC1027 | ACadSharp | DXF | ok | 16397 | 446 | — | — |
| dwg-testi | AC1032 | ACadSharp | DWG | ok | 15600 | 404 | — | — |
| dwg-testi | AC1032 | ACadSharp | DXF | ok | 14893 | 416 | — | — |
| dwg-versioni-rifiutate | 2018 | LibreDWG | DWG | ok | 19313 | 9 | ok: 105 / 0 / 0 / 0 / 0 | ok: 160 / 0 / 0 / 0 / 0 |
| dwg-versioni-rifiutate | 2018 | LibreDWG | DXF | ok | 14769 | 8 | ok: 97 / 0 / 7 / 1 / 0 | ok: 125 / 1 / 34 / 0 / 0 |
| dwg-versioni-rifiutate | AC1032 | ACadSharp | DWG | ok | 13872 | 391 | — | — |
| dwg-versioni-rifiutate | AC1032 | ACadSharp | DXF | ok | 13197 | 450 | — | — |
| dwg-vuoto | 2010 | LibreDWG | DWG | ok | 57481 | 11 | ok: 86 / 0 / 0 / 0 / 0 | ok: 188 / 0 / 6 / 0 / 0 |
| dwg-vuoto | 2010 | LibreDWG | DXF | ok | 15553 | 9 | ok: 67 / 0 / 7 / 1 / 0 | ok: 90 / 1 / 39 / 0 / 0 |
| dwg-vuoto | 2013 | LibreDWG | DWG | ok | 17009 | 6 | ok: 82 / 0 / 0 / 0 / 0 | ok: 142 / 0 / 0 / 0 / 0 |
| dwg-vuoto | 2013 | LibreDWG | DXF | ok | 13265 | 6 | ok: 69 / 0 / 5 / 1 / 0 | ok: 98 / 1 / 31 / 0 / 0 |
| dwg-vuoto | 2018 | LibreDWG | DWG | ok | 16113 | 7 | ok: 75 / 0 / 0 / 0 / 0 | ok: 130 / 0 / 0 / 0 / 0 |
| dwg-vuoto | 2018 | LibreDWG | DXF | ok | 12337 | 12 | ok: 69 / 0 / 5 / 1 / 0 | ok: 98 / 1 / 31 / 0 / 0 |
| dwg-vuoto | AC1024 | ACadSharp | DWG | ok | 18764 | 350 | — | — |
| dwg-vuoto | AC1024 | ACadSharp | DXF | ok | 16447 | 424 | — | — |
| dwg-vuoto | AC1027 | ACadSharp | DWG | ok | 13008 | 367 | — | — |
| dwg-vuoto | AC1027 | ACadSharp | DXF | ok | 12267 | 406 | — | — |
| dwg-vuoto | AC1032 | ACadSharp | DWG | ok | 12205 | 345 | — | — |
| dwg-vuoto | AC1032 | ACadSharp | DXF | ok | 11501 | 285 | — | — |
| dwg-xref | 2010 | LibreDWG | DWG | ok | 62217 | 11 | ok: 100 / 0 / 0 / 0 / 0 | ok: 199 / 0 / 15 / 0 / 0 |
| dwg-xref | 2010 | LibreDWG | DXF | ok | 16897 | 8 | ok: 79 / 0 / 9 / 1 / 0 | ok: 96 / 1 / 53 / 0 / 0 |
| dwg-xref | 2013 | LibreDWG | DWG | ok | 19825 | 7 | ok: 96 / 0 / 0 / 0 / 0 | ok: 162 / 0 / 0 / 0 / 0 |
| dwg-xref | 2013 | LibreDWG | DXF | ok | 15185 | 6 | ok: 81 / 0 / 7 / 1 / 0 | ok: 113 / 1 / 36 / 0 / 0 |
| dwg-xref | 2018 | LibreDWG | DWG | ok | 18929 | 6 | ok: 89 / 0 / 0 / 0 / 0 | ok: 150 / 0 / 0 / 0 / 0 |
| dwg-xref | 2018 | LibreDWG | DXF | ok | 14257 | 7 | ok: 81 / 0 / 7 / 1 / 0 | ok: 113 / 1 / 36 / 0 / 0 |
| dwg-xref | AC1024 | ACadSharp | DWG | ok | 22986 | 391 | — | — |
| dwg-xref | AC1024 | ACadSharp | DXF | ok | 17987 | 436 | — | — |
| dwg-xref | AC1027 | ACadSharp | DWG | ok | 14000 | 404 | — | — |
| dwg-xref | AC1027 | ACadSharp | DXF | ok | 13325 | 408 | — | — |
| dwg-xref | AC1032 | ACadSharp | DWG | ok | 13200 | 403 | — | — |
| dwg-xref | AC1032 | ACadSharp | DXF | ok | 12525 | 412 | — | — |
| dwg-xref-parte | 2010 | LibreDWG | DWG | ok | 60457 | 11 | ok: 99 / 0 / 0 / 0 / 0 | ok: 192 / 0 / 15 / 0 / 0 |
| dwg-xref-parte | 2010 | LibreDWG | DXF | ok | 16321 | 8 | ok: 79 / 0 / 8 / 1 / 0 | ok: 93 / 1 / 49 / 0 / 0 |
| dwg-xref-parte | 2013 | LibreDWG | DWG | ok | 18481 | 7 | ok: 95 / 0 / 0 / 0 / 0 | ok: 155 / 0 / 0 / 0 / 0 |
| dwg-xref-parte | 2013 | LibreDWG | DXF | ok | 14321 | 7 | ok: 81 / 0 / 6 / 1 / 0 | ok: 110 / 1 / 32 / 0 / 0 |
| dwg-xref-parte | 2018 | LibreDWG | DWG | ok | 17585 | 6 | ok: 88 / 0 / 0 / 0 / 0 | ok: 143 / 0 / 0 / 0 / 0 |
| dwg-xref-parte | 2018 | LibreDWG | DXF | ok | 13393 | 7 | ok: 81 / 0 / 6 / 1 / 0 | ok: 110 / 1 / 32 / 0 / 0 |
| dwg-xref-parte | AC1024 | ACadSharp | DWG | ok | 21835 | 427 | — | — |
| dwg-xref-parte | AC1024 | ACadSharp | DXF | ok | 17510 | 423 | — | — |
| dwg-xref-parte | AC1027 | ACadSharp | DWG | ok | 13648 | 403 | — | — |
| dwg-xref-parte | AC1027 | ACadSharp | DXF | ok | 12941 | 432 | — | — |
| dwg-xref-parte | AC1032 | ACadSharp | DWG | ok | 12848 | 377 | — | — |
| dwg-xref-parte | AC1032 | ACadSharp | DXF | ok | 12138 | 381 | — | — |
