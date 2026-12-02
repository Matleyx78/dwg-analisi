# Scrittura: riepilogo per file

Scritto dalla CI (`bench/run.py write`). Ogni libreria riscrive ogni DWG di prova 2010, 2013 e 2018 nella stessa versione, partendo dal DWG (ACadSharp `DwgReader` + `DwgWriter`, LibreDWG `dwgrewrite`) e dal DXF gemello di AutoCAD (ACadSharp `DxfReader` + `DwgWriter`, LibreDWG `dxf2dwg`). I file scritti sono in [`dwg/`](dwg/), elencati con gli hash in [elenco.md](elenco.md).

**Riletto da:** la libreria rilegge il DWG scritto e ne fa il DXF, confrontato per handle con il DXF che la stessa libreria fa dal DWG originale di AutoCAD: uguali / quasi o con codici in più / diversi / persi / in più. Dal DXF, gli oggetti che AutoCAD ha scritto solo nel DWG o solo nel DXF, con handle diversi (i dati di round-trip dei 2010 e 2013, § 2.4 di `docs/analisi.md`), non contano né fra i persi né fra quelli in più. Ciò che cambia l'ha cambiato lo scrittore (o, dal DXF, il lettore DXF). Un file che la libreria che l'ha scritto rilegge uguale ma l'altra no è un indizio, non una prova: il giudice è AutoCAD (passo 4).

| File | Versione | Scrittore | Da | Esito | Byte | ms | Riletto da ACadSharp | Riletto da LibreDWG |
|---|---|---|---|---|---|---|---|---|
| dwg-polilinee | 2010 | ACadSharp | DWG | ok | 27313 | 719 | ok: 251 / 0 / 10 / 2 / 0 | ok: 311 / 0 / 54 / 6 / 2 |
| dwg-polilinee | 2010 | ACadSharp | DXF | ok | 22661 | 898 | ok: 138 / 0 / 110 / 4 / 0 | ok: 132 / 0 / 172 / 3 / 2 |
| dwg-polilinee | 2010 | LibreDWG | DWG | ok | 66697 | 19 | ok: 263 / 0 / 0 / 0 / 0 | ok: 355 / 0 / 16 / 0 / 0 |
| dwg-polilinee | 2010 | LibreDWG | DXF | ok | 21633 | 15 | ok: 142 / 0 / 109 / 1 / 0 | ok: 154 / 1 / 152 / 0 / 0 |
| dwg-polilinee | 2013 | ACadSharp | DWG | ok | 18515 | 808 | ok: 247 / 0 / 10 / 2 / 0 | ok: 257 / 0 / 56 / 6 / 2 |
| dwg-polilinee | 2013 | ACadSharp | DXF | ok | 17646 | 813 | ok: 139 / 0 / 109 / 4 / 0 | ok: 147 / 0 / 157 / 3 / 2 |
| dwg-polilinee | 2013 | LibreDWG | DWG | ok | 24753 | 24 | ok: 259 / 0 / 0 / 0 / 0 | ok: 319 / 0 / 0 / 0 / 0 |
| dwg-polilinee | 2013 | LibreDWG | DXF | ok | 20017 | 20 | ok: 144 / 0 / 107 / 1 / 0 | ok: 172 / 1 / 134 / 0 / 0 |
| dwg-polilinee | 2018 | ACadSharp | DWG | ok | 17679 | 511 | ok: 241 / 0 / 9 / 2 / 0 | ok: 250 / 0 / 55 / 2 / 2 |
| dwg-polilinee | 2018 | ACadSharp | DXF | ok | 16878 | 522 | ok: 140 / 0 / 108 / 4 / 0 | ok: 148 / 0 / 156 / 3 / 2 |
| dwg-polilinee | 2018 | LibreDWG | DWG | ok | 23857 | 13 | ok: 252 / 0 / 0 / 0 / 0 | ok: 307 / 0 / 0 / 0 / 0 |
| dwg-polilinee | 2018 | LibreDWG | DXF | ok | 19121 | 16 | ok: 144 / 0 / 107 / 1 / 0 | ok: 172 / 1 / 134 / 0 / 0 |
