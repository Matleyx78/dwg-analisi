# Il buco di `TABLESTYLE`: confronto dei bit

Scritto dalla CI (`bench/holes/run.py`), con il metodo dei buchi della [tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075): per ogni DWG del gruppo `dwg-stile-tabella` di dxf-test-file (commit `7cd064d`) il banco legge i bit di ogni `TABLESTYLE`, li decodifica campo per campo con la disposizione su cui ACadSharp e LibreDWG concordano (`bench/holes/tablestyle.py`), e li confronta con la base e con il DXF gemello di AutoCAD.

- **Bit avanzati:** i bit di ogni flusso dell'oggetto (dati, testi, handle) che la disposizione non legge. 0 nei dati e nei testi vuol dire che la disposizione spiega tutto l'oggetto; nel flusso degli handle restano i bit di riempimento fino al byte.
- **DXF:** i campi tradotti nei codici di `TABLESTYLE` (quelli vecchi, che AutoCAD scrive nel DXF) e nell'oggetto `CELLSTYLEMAP` (che AutoCAD scrive solo nel DXF), confrontati codice per codice con il gemello; numeri con tolleranza 1e-9.

## Per file

| File | Stile | Handle | Byte | Bit degli handle | Bit dei testi | Bit avanzati (dati/testi/handle) | DXF `TABLESTYLE`: codici diversi | DXF `CELLSTYLEMAP`: codici diversi |
|---|---|---|---:|---:|---:|---|---|---|
| `dwg-stile-tabella-allineamento-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-allineamento-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2010` | Standard | 65 | 835 | 250 | 554 | 0/0/2 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2010` | PROVA | 8D | 836 | 258 | 554 | 0/0/2 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2013` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2013` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-base-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-bordi-esterni-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-bordi-esterni-2018` | PROVA | 8D | 824 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-bordi-interni-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-bordi-interni-2018` | PROVA | 8D | 838 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-cella-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-cella-2018` | PROVA | 8D | 1068 | 373 | 742 | 0/0/5 | 0 su 89 | 0 su 421 |
| `dwg-stile-tabella-direzione-su-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-direzione-su-2018` | PROVA | 8D | 840 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-formato-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-formato-2018` | PROVA | 8D | 850 | 257 | 690 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-margini-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-margini-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-riempimento-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-riempimento-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-senza-intestazione-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-senza-intestazione-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 1 su 89 | 0 su 316 |
| `dwg-stile-tabella-senza-titolo-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-senza-titolo-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 1 su 89 | 0 su 316 |
| `dwg-stile-tabella-testo-dati-2018` | Standard | 65 | 835 | 249 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |
| `dwg-stile-tabella-testo-dati-2018` | PROVA | 8D | 836 | 257 | 554 | 0/0/1 | 0 su 89 | 0 su 316 |

## Disposizione dei campi

`dwg-stile-tabella-base-2018`, stile `PROVA` (handle 8D): lo stile di cella `Table` (`table`) e il primo dei tre stili (`style[0]`, `_TITLE`) per intero; gli altri bordi e gli altri stili hanno la stessa disposizione. Il bit è contato dall'inizio del suo flusso.

| Campo | Tipo | Flusso | Bit | Lunghezza | Codice DXF | Valore |
|---|---|---|---:|---:|---|---|
| `type` | OT | dati | 0 | 10 | 90 | 504 |
| `handle` | H | dati | 10 | 16 |  | 0.8D |
| `eed.size` | BS | dati | 26 | 2 |  | 0 |
| `reactors` | BL | dati | 28 | 10 |  | 1 |
| `xdic_missing` | B | dati | 38 | 1 |  | 0 |
| `has_ds_data` | B | dati | 39 | 1 |  | 0 |
| `owner` | H | handle | 0 | 16 |  | 12.64 |
| `reactor[0]` | H | handle | 16 | 16 |  | 4.64 |
| `xdic` | H | handle | 32 | 16 |  | 3.99 |
| `unknown_rc` | RC | dati | 40 | 8 |  | 0 |
| `description` | T | testi | 0 | 138 |  | Standard |
| `unknown_bl1` | BL | dati | 48 | 2 |  | 0 |
| `unknown_bl2` | BL | dati | 50 | 10 |  | 101 |
| `table_handle` | H | handle | 48 | 8 |  | 3.0 |
| `table.type` | BL | dati | 60 | 10 | 90 | 5 |
| `table.data` | BS | dati | 70 | 10 | 170 | 1 |
| `table.override` | BL | dati | 80 | 2 | 91 | 0 |
| `table.merge` | BL | dati | 82 | 2 | 92 | 0 |
| `table.fill.index` | BS | dati | 84 | 2 | 62 (index) | 0 |
| `table.fill.rgb` | BL | dati | 86 | 34 | 62 (rgb) | -939524096 (0xC8000000) |
| `table.fill.flag` | RC | dati | 120 | 8 | 62 (flag) | 0 |
| `table.layout` | BL | dati | 128 | 10 | 93 | 1 |
| `table.content.override` | BL | dati | 138 | 2 | 90 | 0 |
| `table.content.flags` | BL | dati | 140 | 2 | 91 | 0 |
| `table.content.data_type` | BL | dati | 142 | 34 | 92 | 512 |
| `table.content.unit_type` | BL | dati | 176 | 2 | 93 | 0 |
| `table.content.format` | T | testi | 138 | 2 | 300 |  |
| `table.content.rotation` | BD | dati | 178 | 2 | 40 | 0.0 |
| `table.content.block_scale` | BD | dati | 180 | 2 | 140 | 1.0 |
| `table.content.alignment` | BL | dati | 182 | 10 | 94 | 1 |
| `table.content.color.index` | BS | dati | 192 | 2 | 62 (index) | 0 |
| `table.content.color.rgb` | BL | dati | 194 | 34 | 62 (rgb) | -1056964608 (0xC1000000) |
| `table.content.color.flag` | RC | dati | 228 | 8 | 62 (flag) | 0 |
| `table.content.text_style` | H | handle | 56 | 8 | 340 | 5.0 |
| `table.content.text_height` | BD | dati | 236 | 66 | 144 | 0.18 |
| `table.margins` | BS | dati | 302 | 10 | 171 | 1 |
| `table.margin.vertical` | BD | dati | 312 | 66 | 40 | 1.5 |
| `table.margin.horizontal` | BD | dati | 378 | 66 | 40 | 1.5 |
| `table.margin.bottom` | BD | dati | 444 | 66 | 40 | 1.5 |
| `table.margin.right` | BD | dati | 510 | 66 | 40 | 1.5 |
| `table.margin.horizontal_spacing` | BD | dati | 576 | 66 | 40 | 0.18 |
| `table.margin.vertical_spacing` | BD | dati | 642 | 66 | 40 | 0.18 |
| `table.borders` | BL | dati | 708 | 2 | 94 | 0 |
| `table.id` | BL | dati | 710 | 10 | 90 | 4 |
| `table.class` | BL | dati | 720 | 10 | 91 | 2 |
| `table.name` | T | testi | 140 | 90 | 300 | Table |
| `styles` | BL | dati | 730 | 10 |  | 3 |
| `style[0].index` | BL | dati | 740 | 10 |  | 1 |
| `style[0].type` | BL | dati | 750 | 10 | 90 | 5 |
| `style[0].data` | BS | dati | 760 | 10 | 170 | 1 |
| `style[0].override` | BL | dati | 770 | 2 | 91 | 0 |
| `style[0].merge` | BL | dati | 772 | 34 | 92 | 32768 |
| `style[0].fill.index` | BS | dati | 806 | 2 | 62 (index) | 0 |
| `style[0].fill.rgb` | BL | dati | 808 | 34 | 62 (rgb) | -939524096 (0xC8000000) |
| `style[0].fill.flag` | RC | dati | 842 | 8 | 62 (flag) | 0 |
| `style[0].layout` | BL | dati | 850 | 10 | 93 | 1 |
| `style[0].content.override` | BL | dati | 860 | 2 | 90 | 0 |
| `style[0].content.flags` | BL | dati | 862 | 2 | 91 | 0 |
| `style[0].content.data_type` | BL | dati | 864 | 34 | 92 | 512 |
| `style[0].content.unit_type` | BL | dati | 898 | 2 | 93 | 0 |
| `style[0].content.format` | T | testi | 230 | 2 | 300 |  |
| `style[0].content.rotation` | BD | dati | 900 | 2 | 40 | 0.0 |
| `style[0].content.block_scale` | BD | dati | 902 | 2 | 140 | 1.0 |
| `style[0].content.alignment` | BL | dati | 904 | 10 | 94 | 5 |
| `style[0].content.color.index` | BS | dati | 914 | 2 | 62 (index) | 0 |
| `style[0].content.color.rgb` | BL | dati | 916 | 34 | 62 (rgb) | -1056964608 (0xC1000000) |
| `style[0].content.color.flag` | RC | dati | 950 | 8 | 62 (flag) | 0 |
| `style[0].content.text_style` | H | handle | 64 | 16 | 340 | 5.55 |
| `style[0].content.text_height` | BD | dati | 958 | 66 | 144 | 6.0 |
| `style[0].margins` | BS | dati | 1024 | 10 | 171 | 1 |
| `style[0].margin.vertical` | BD | dati | 1034 | 66 | 40 | 1.5 |
| `style[0].margin.horizontal` | BD | dati | 1100 | 66 | 40 | 1.5 |
| `style[0].margin.bottom` | BD | dati | 1166 | 66 | 40 | 1.5 |
| `style[0].margin.right` | BD | dati | 1232 | 66 | 40 | 1.5 |
| `style[0].margin.horizontal_spacing` | BD | dati | 1298 | 66 | 40 | 0.18 |
| `style[0].margin.vertical_spacing` | BD | dati | 1364 | 66 | 40 | 0.18 |
| `style[0].borders` | BL | dati | 1430 | 10 | 94 | 6 |
| `style[0].border[0].edge` | BL | dati | 1440 | 10 |  | 1 |
| `style[0].border[0].override` | BL | dati | 1450 | 2 | 90 | 0 |
| `style[0].border[0].type` | BL | dati | 1452 | 10 | 91 | 1 |
| `style[0].border[0].color.index` | BS | dati | 1462 | 2 | 62 (index) | 0 |
| `style[0].border[0].color.rgb` | BL | dati | 1464 | 34 | 62 (rgb) | -1056964608 (0xC1000000) |
| `style[0].border[0].color.flag` | RC | dati | 1498 | 8 | 62 (flag) | 0 |
| `style[0].border[0].lineweight` | BL | dati | 1506 | 34 | 92 | -2 |
| `style[0].border[0].linetype` | H | handle | 80 | 8 | 340 | 5.0 |
| `style[0].border[0].invisible` | BL | dati | 1540 | 2 | 93 | 0 |
| `style[0].border[0].double_spacing` | BD | dati | 1542 | 66 | 40 | 0.045 |
| `style[0].id` | BL | dati | 2448 | 10 | 90 | 1 |
| `style[0].class` | BL | dati | 2458 | 10 | 91 | 1 |
| `style[0].name` | T | testi | 232 | 106 | 300 | _TITLE |

## Varianti contro la base 2018

Per ogni variante, i campi di `PROVA` (8D) che hanno un valore diverso da quello della base. «Bit» è la posizione nella variante.

### `dwg-stile-tabella-allineamento-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].content.alignment` | 94 | 2 | 9 | dati | 4296 | 10 |

### `dwg-stile-tabella-bordi-esterni-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].border[0].color.rgb` | 62 (rgb) | -1056964608 (0xC1000000) | -1023410155 (0xC3000015) | dati | 4856 | 34 |
| `style[2].border[0].lineweight` | 92 | -2 | 30 | dati | 4898 | 10 |
| `style[2].border[2].color.rgb` | 62 (rgb) | -1056964608 (0xC1000000) | -1023410153 (0xC3000017) | dati | 5168 | 34 |
| `style[2].border[2].lineweight` | 92 | -2 | 50 | dati | 5210 | 10 |
| `style[2].border[3].color.rgb` | 62 (rgb) | -1056964608 (0xC1000000) | -1023410151 (0xC3000019) | dati | 5312 | 34 |
| `style[2].border[3].lineweight` | 92 | -2 | 70 | dati | 5354 | 10 |
| `style[2].border[5].color.rgb` | 62 (rgb) | -1056964608 (0xC1000000) | -1023410149 (0xC300001B) | dati | 5624 | 34 |
| `style[2].border[5].lineweight` | 92 | -2 | 90 | dati | 5666 | 10 |

### `dwg-stile-tabella-bordi-interni-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].border[1].invisible` | 93 | 0 | 1 | dati | 5100 | 10 |
| `style[2].border[4].invisible` | 93 | 0 | 1 | dati | 5612 | 10 |

### `dwg-stile-tabella-cella-2018`

95 campi diversi; i primi 40 (tutti in `tablestyle.json`):

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `xdic` |  | 3.99 | 3.AC | handle | 32 | 16 |
| `styles` |  | 3 | 4 | dati | 730 | 10 |
| `style[3].index` |  |  | 101 | dati | 5860 | 10 |
| `style[3].type` | 90 |  | 5 | dati | 5870 | 10 |
| `style[3].data` | 170 |  | 1 | dati | 5880 | 10 |
| `style[3].override` | 91 |  | 0 | dati | 5890 | 2 |
| `style[3].merge` | 92 |  | 0 | dati | 5892 | 2 |
| `style[3].fill.index` | 62 (index) |  | 0 | dati | 5894 | 2 |
| `style[3].fill.rgb` | 62 (rgb) |  | -1023410024 (0xC3000098) | dati | 5896 | 34 |
| `style[3].fill.flag` | 62 (flag) |  | 0 | dati | 5930 | 8 |
| `style[3].layout` | 93 |  | 1 | dati | 5938 | 10 |
| `style[3].content.override` | 90 |  | 0 | dati | 5948 | 2 |
| `style[3].content.flags` | 91 |  | 0 | dati | 5950 | 2 |
| `style[3].content.data_type` | 92 |  | 512 | dati | 5952 | 34 |
| `style[3].content.unit_type` | 93 |  | 0 | dati | 5986 | 2 |
| `style[3].content.format` | 300 |  |  | testi | 554 | 2 |
| `style[3].content.rotation` | 40 |  | 0.0 | dati | 5988 | 2 |
| `style[3].content.block_scale` | 140 |  | 1.0 | dati | 5990 | 2 |
| `style[3].content.alignment` | 94 |  | 6 | dati | 5992 | 10 |
| `style[3].content.color.index` | 62 (index) |  | 0 | dati | 6002 | 2 |
| `style[3].content.color.rgb` | 62 (rgb) |  | -1023410115 (0xC300003D) | dati | 6004 | 34 |
| `style[3].content.color.flag` | 62 (flag) |  | 0 | dati | 6038 | 8 |
| `style[3].content.text_style` | 340 |  | 5.8C | handle | 256 | 16 |
| `style[3].content.text_height` | 144 |  | 3.25 | dati | 6046 | 66 |
| `style[3].margins` | 171 |  | 1 | dati | 6112 | 10 |
| `style[3].margin.vertical` | 40 |  | 1.875 | dati | 6122 | 66 |
| `style[3].margin.horizontal` | 40 |  | 2.75 | dati | 6188 | 66 |
| `style[3].margin.bottom` | 40 |  | 1.5 | dati | 6254 | 66 |
| `style[3].margin.right` | 40 |  | 1.5 | dati | 6320 | 66 |
| `style[3].margin.horizontal_spacing` | 40 |  | 0.18 | dati | 6386 | 66 |
| `style[3].margin.vertical_spacing` | 40 |  | 0.18 | dati | 6452 | 66 |
| `style[3].borders` | 94 |  | 6 | dati | 6518 | 10 |
| `style[3].border[0].edge` |  |  | 1 | dati | 6528 | 10 |
| `style[3].border[0].override` | 90 |  | 0 | dati | 6538 | 2 |
| `style[3].border[0].type` | 91 |  | 1 | dati | 6540 | 10 |
| `style[3].border[0].color.index` | 62 (index) |  | 0 | dati | 6550 | 2 |
| `style[3].border[0].color.rgb` | 62 (rgb) |  | -1023409971 (0xC30000CD) | dati | 6552 | 34 |
| `style[3].border[0].color.flag` | 62 (flag) |  | 0 | dati | 6586 | 8 |
| `style[3].border[0].lineweight` | 92 |  | 35 | dati | 6594 | 10 |
| `style[3].border[0].linetype` | 340 |  | 5.5B | handle | 272 | 16 |

### `dwg-stile-tabella-direzione-su-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `table.merge` | 92 | 0 | 65536 (0x00010000) | dati | 82 | 34 |

### `dwg-stile-tabella-formato-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].content.data_type` | 92 | 512 | 2 | dati | 4256 | 10 |
| `style[2].content.format` | 300 |  | %lu2%pr3 | testi | 462 | 138 |

### `dwg-stile-tabella-margini-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `table.margin.vertical` | 40 | 1.5 | 3.375 | dati | 312 | 66 |
| `table.margin.horizontal` | 40 | 1.5 | 2.25 | dati | 378 | 66 |
| `table.margin.bottom` | 40 | 1.5 | 3.375 | dati | 444 | 66 |
| `table.margin.right` | 40 | 1.5 | 2.25 | dati | 510 | 66 |
| `style[0].margin.vertical` | 40 | 1.5 | 3.375 | dati | 1034 | 66 |
| `style[0].margin.horizontal` | 40 | 1.5 | 2.25 | dati | 1100 | 66 |
| `style[0].margin.bottom` | 40 | 1.5 | 3.375 | dati | 1166 | 66 |
| `style[0].margin.right` | 40 | 1.5 | 2.25 | dati | 1232 | 66 |
| `style[1].margin.vertical` | 40 | 1.5 | 3.375 | dati | 2730 | 66 |
| `style[1].margin.horizontal` | 40 | 1.5 | 2.25 | dati | 2796 | 66 |
| `style[1].margin.bottom` | 40 | 1.5 | 3.375 | dati | 2862 | 66 |
| `style[1].margin.right` | 40 | 1.5 | 2.25 | dati | 2928 | 66 |
| `style[2].margin.vertical` | 40 | 1.5 | 3.375 | dati | 4426 | 66 |
| `style[2].margin.horizontal` | 40 | 1.5 | 2.25 | dati | 4492 | 66 |
| `style[2].margin.bottom` | 40 | 1.5 | 3.375 | dati | 4558 | 66 |
| `style[2].margin.right` | 40 | 1.5 | 2.25 | dati | 4624 | 66 |

### `dwg-stile-tabella-riempimento-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].fill.rgb` | 62 (rgb) | -939524096 (0xC8000000) | -1023410035 (0xC300008D) | dati | 4200 | 34 |

### `dwg-stile-tabella-senza-intestazione-2018`

Nessun campo diverso: l'oggetto ha gli stessi bit della base.

### `dwg-stile-tabella-senza-titolo-2018`

Nessun campo diverso: l'oggetto ha gli stessi bit della base.

### `dwg-stile-tabella-testo-dati-2018`

| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |
|---|---|---|---|---|---:|---:|
| `style[2].content.color.rgb` | 62 (rgb) | -1056964608 (0xC1000000) | -1023410142 (0xC3000022) | dati | 4308 | 34 |
| `style[2].content.text_style` | 340 | 5.55 | 5.8C | handle | 192 | 16 |
| `style[2].content.text_height` | 144 | 4.5 | 3.625 | dati | 4350 | 66 |

## Versioni

Lo stile `PROVA` della base 2010 e 2013 contro quello della base 2018.

- `dwg-stile-tabella-base-2010`: `has_ds_data` 0 → .
- `dwg-stile-tabella-base-2013`: nessun campo diverso.

## `PROVA` contro `Standard`

Nella `dwg-stile-tabella-base-2018`, i campi di `Standard` (65) diversi da quelli di `PROVA` (8D):

- `handle`: 0.8D in `PROVA`, 0.65 in `Standard`.
- `owner`: 12.64 in `PROVA`, 8.64 in `Standard`.
- `xdic`: 3.99 in `PROVA`, 3.97 in `Standard`.
- `style[0].border[0].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[0].border[1].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[0].border[2].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[0].border[3].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[0].border[4].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[0].border[5].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[0].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[1].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[2].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[3].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[4].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[1].border[5].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[0].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[1].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[2].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[3].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[4].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.
- `style[2].border[5].double_spacing`: 0.045 in `PROVA`, 1.125 in `Standard`.

## Traduzione nel DXF: codici diversi dal gemello

- `dwg-stile-tabella-senza-intestazione-2018`, PROVA (8D), `TABLESTYLE`: posizione 7: atteso (281, 0), gemello (281, '     1').
- `dwg-stile-tabella-senza-titolo-2018`, PROVA (8D), `TABLESTYLE`: posizione 6: atteso (280, 0), gemello (280, '     1').

## Riscritti dalle librerie

Le `TABLESTYLE` dei DWG riscritti (`risultati/aggiunte-2/scrittura/dwg/`), decodificate con la stessa disposizione e confrontate campo per campo con quelle dell'originale di AutoCAD. Per ogni scrittore: in quanti oggetti cambia ogni campo (indici tolti), con un esempio. Gli handle che cambiano solo perché lo scrittore rinumera gli oggetti (`owner`, `reactor`, `xdic`) sono contati a parte.

### `acadsharp/da-dwg`

28 oggetti, 28 con campi diversi dall'originale; bit avanzati nei dati e nei testi: 0/0.

| Campo | Oggetti | Esempio (originale → riscritto) |
|---|---:|---|
| `style[].border[].color.rgb` | 500 | -1056964608 (0xC1000000) → -1023410176 (0xC3000000) |
| `style[].content.color.rgb` | 83 | -1056964608 (0xC1000000) → -1023410176 (0xC3000000) |
| `style[].fill.rgb` | 83 | -939524096 (0xC8000000) → -1040187392 (0xC2000000) |
| `table.content.color.rgb` | 28 | -1056964608 (0xC1000000) → -1023410176 (0xC3000000) |
| `table.fill.rgb` | 28 | -939524096 (0xC8000000) → -1040187392 (0xC2000000) |
| `unknown_bl2` | 28 | 101 → 0 |

### `acadsharp/da-dxf`

28 oggetti, 28 con campi diversi dall'originale; bit avanzati nei dati e nei testi: 0/0.

| Campo | Oggetti | Esempio (originale → riscritto) |
|---|---:|---|
| `style[].border[].color.flag` | 510 | 0 →  |
| `style[].border[].color.index` | 510 | 0 →  |
| `style[].border[].color.rgb` | 510 | -1056964608 (0xC1000000) →  |
| `style[].border[].double_spacing` | 510 | 1.125 →  |
| `style[].border[].edge` | 510 | 1 →  |
| `style[].border[].invisible` | 510 | 0 →  |
| `style[].border[].linetype` | 510 | 5.0 →  |
| `style[].border[].lineweight` | 510 | -2 →  |
| `style[].border[].override` | 510 | 0 →  |
| `style[].border[].type` | 510 | 1 →  |
| `style[].type` | 168 | 5 → 0 |
| `style[].borders` | 85 | 6 → 0 |
| `style[].content.alignment` | 85 | 5 → 0 |
| `style[].content.block_scale` | 85 | 1.0 → 0.0 |
| `style[].content.color.rgb` | 85 | -1056964608 (0xC1000000) → -1023410176 (0xC3000000) |
| `style[].content.data_type` | 85 | 512 → 0 |
| `style[].content.text_height` | 85 | 6.0 → 0.0 |
| `style[].content.text_style` | 85 | 5.55 → 5.0 |
| `style[].fill.rgb` | 85 | -939524096 (0xC8000000) → -1023410176 (0xC3000000) |
| `style[].layout` | 85 | 1 → 0 |
| `style[].margin.bottom` | 85 | 1.5 →  |
| `style[].margin.horizontal` | 85 | 1.5 →  |
| `style[].margin.horizontal_spacing` | 85 | 0.18 →  |
| `style[].margin.right` | 85 | 1.5 →  |
| `style[].margin.vertical` | 85 | 1.5 →  |
| `style[].margin.vertical_spacing` | 85 | 0.18 →  |
| `style[].margins` | 85 | 1 → 0 |
| `style[].class` | 84 |  → 0 |
| `style[].data` | 84 |  → 0 |
| `style[].id` | 84 |  → 0 |
| `style[].name` | 84 |  →  |
| `style[].index` | 83 |  → 101 |
| `style[].merge` | 29 | 32768 → 0 |
| `styles` | 28 | 3 → 6 |
| `table.content.alignment` | 28 | 1 → 0 |
| `table.content.block_scale` | 28 | 1.0 → 0.0 |
| `table.content.color.rgb` | 28 | -1056964608 (0xC1000000) → -1023410176 (0xC3000000) |
| `table.content.data_type` | 28 | 512 → 0 |
| `table.content.text_height` | 28 | 0.18 → 0.0 |
| `table.fill.rgb` | 28 | -939524096 (0xC8000000) → -1023410176 (0xC3000000) |
| `table.layout` | 28 | 1 → 0 |
| `table.margin.bottom` | 28 | 1.5 →  |
| `table.margin.horizontal` | 28 | 1.5 →  |
| `table.margin.horizontal_spacing` | 28 | 0.18 →  |
| `table.margin.right` | 28 | 1.5 →  |
| `table.margin.vertical` | 28 | 1.5 →  |
| `table.margin.vertical_spacing` | 28 | 0.18 →  |
| `table.margins` | 28 | 1 → 0 |
| `table.type` | 28 | 5 → 0 |
| `unknown_bl2` | 28 | 101 → 0 |
| `style[].content.format` | 2 |  →  |
| `style[].content.color.flag` | 1 | 0 →  |
| `style[].content.color.index` | 1 | 0 →  |
| `style[].content.flags` | 1 | 0 →  |
| `style[].content.override` | 1 | 0 →  |
| `style[].content.rotation` | 1 | 0.0 →  |
| `style[].content.unit_type` | 1 | 0 →  |
| `style[].fill.flag` | 1 | 0 →  |
| `style[].fill.index` | 1 | 0 →  |
| `style[].override` | 1 | 0 →  |
| `table.merge` | 1 | 65536 (0x00010000) → 0 |

### `libredwg/da-dwg`

28 oggetti, 0 con campi diversi dall'originale; bit avanzati nei dati e nei testi: 0/0.

### `libredwg/da-dxf`

28 oggetti, 28 con campi diversi dall'originale; bit avanzati nei dati e nei testi: 0/0.

| Campo | Oggetti | Esempio (originale → riscritto) |
|---|---:|---|
| `style[].border[].color.flag` | 510 | 0 →  |
| `style[].border[].color.index` | 510 | 0 →  |
| `style[].border[].color.rgb` | 510 | -1056964608 (0xC1000000) →  |
| `style[].border[].double_spacing` | 510 | 1.125 →  |
| `style[].border[].edge` | 510 | 1 →  |
| `style[].border[].invisible` | 510 | 0 →  |
| `style[].border[].linetype` | 510 | 5.0 →  |
| `style[].border[].lineweight` | 510 | -2 →  |
| `style[].border[].override` | 510 | 0 →  |
| `style[].border[].type` | 510 | 1 →  |
| `style[].borders` | 85 | 6 →  |
| `style[].class` | 85 | 1 →  |
| `style[].content.alignment` | 85 | 5 →  |
| `style[].content.block_scale` | 85 | 1.0 →  |
| `style[].content.color.flag` | 85 | 0 →  |
| `style[].content.color.index` | 85 | 0 →  |
| `style[].content.color.rgb` | 85 | -1056964608 (0xC1000000) →  |
| `style[].content.data_type` | 85 | 512 →  |
| `style[].content.flags` | 85 | 0 →  |
| `style[].content.format` | 85 |  →  |
| `style[].content.override` | 85 | 0 →  |
| `style[].content.rotation` | 85 | 0.0 →  |
| `style[].content.text_height` | 85 | 6.0 →  |
| `style[].content.text_style` | 85 | 5.55 →  |
| `style[].content.unit_type` | 85 | 0 →  |
| `style[].data` | 85 | 1 →  |
| `style[].fill.flag` | 85 | 0 →  |
| `style[].fill.index` | 85 | 0 →  |
| `style[].fill.rgb` | 85 | -939524096 (0xC8000000) →  |
| `style[].id` | 85 | 1 →  |
| `style[].index` | 85 | 1 →  |
| `style[].layout` | 85 | 1 →  |
| `style[].margin.bottom` | 85 | 1.5 →  |
| `style[].margin.horizontal` | 85 | 1.5 →  |
| `style[].margin.horizontal_spacing` | 85 | 0.18 →  |
| `style[].margin.right` | 85 | 1.5 →  |
| `style[].margin.vertical` | 85 | 1.5 →  |
| `style[].margin.vertical_spacing` | 85 | 0.18 →  |
| `style[].margins` | 85 | 1 →  |
| `style[].merge` | 85 | 32768 →  |
| `style[].name` | 85 | _TITLE →  |
| `style[].override` | 85 | 0 →  |
| `style[].type` | 85 | 5 →  |
| `styles` | 28 | 3 → 0 |
| `table.borders` | 28 | 0 →  |
| `table.class` | 28 | 2 → 0 |
| `table.content.alignment` | 28 | 1 →  |
| `table.content.block_scale` | 28 | 1.0 →  |
| `table.content.color.flag` | 28 | 0 →  |
| `table.content.color.index` | 28 | 0 →  |
| `table.content.color.rgb` | 28 | -1056964608 (0xC1000000) →  |
| `table.content.data_type` | 28 | 512 →  |
| `table.content.flags` | 28 | 0 →  |
| `table.content.format` | 28 |  →  |
| `table.content.override` | 28 | 0 →  |
| `table.content.rotation` | 28 | 0.0 →  |
| `table.content.text_height` | 28 | 0.18 →  |
| `table.content.text_style` | 28 | 5.0 →  |
| `table.content.unit_type` | 28 | 0 →  |
| `table.data` | 28 | 1 → 0 |
| `table.fill.flag` | 28 | 0 →  |
| `table.fill.index` | 28 | 0 →  |
| `table.fill.rgb` | 28 | -939524096 (0xC8000000) →  |
| `table.id` | 28 | 4 → 0 |
| `table.layout` | 28 | 1 →  |
| `table.margin.bottom` | 28 | 1.5 →  |
| `table.margin.horizontal` | 28 | 1.5 →  |
| `table.margin.horizontal_spacing` | 28 | 0.18 →  |
| `table.margin.right` | 28 | 1.5 →  |
| `table.margin.vertical` | 28 | 1.5 →  |
| `table.margin.vertical_spacing` | 28 | 0.18 →  |
| `table.margins` | 28 | 1 →  |
| `table.merge` | 28 | 0 →  |
| `table.name` | 28 | Table →  |
| `table.override` | 28 | 0 →  |
| `table.type` | 28 | 5 → 0 |
| `unknown_bl2` | 28 | 101 → 0 |
