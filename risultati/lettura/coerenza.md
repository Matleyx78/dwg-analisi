# Lettura: coerenza fra le versioni

Scritto dalla CI. Per ogni disegno e libreria, gli handle presenti nei gemelli 2010, 2013, 2018: quanti hanno lo stesso esito nelle tre versioni e, per quelli che no, i primi esempi (handle ed esito in ogni versione). L'esito è quello della colonna «Dal DWG» di [riepilogo.md](riepilogo.md): `ok`, `extra` (dal DWG solo codici in più), `dwg` (altre differenze dalla lettura del DWG), `missing` (perso solo dalla via DWG) o `not_in_dwg`.

## ACadSharp

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-acis | 167 | 12 | 67: dwg/ok/ok; 8F: dwg/ok/ok; 91: dwg/ok/ok; 93: dwg/ok/ok; 98: dwg/ok/ok |
| dwg-blocchi | 206 | 4 | 67: dwg/ok/ok; C9: dwg/dwg/ok; E1: dwg/dwg/ok; E9: dwg/dwg/ok |
| dwg-entita-base | 148 | 1 | 67: dwg/ok/ok |
| dwg-grande | 100130 | 1 | 67: dwg/ok/ok |
| dwg-layout | 174 | 1 | 67: dwg/ok/ok |
| dwg-non-gestiti | 195 | 2 | 67: dwg/ok/ok; 95: dwg/ok/ok |
| dwg-quote | 534 | 1 | 67: dwg/ok/ok |
| dwg-quote-z | 144 | 1 | 67: dwg/ok/ok |
| dwg-retini | 163 | 1 | 67: dwg/ok/ok |
| dwg-simbolo | 165 | 1 | 67: dwg/ok/ok |
| dwg-simbolo-contatto | 143 | 1 | 67: dwg/ok/ok |
| dwg-solid | 143 | 1 | 67: dwg/ok/ok |
| dwg-specchiati | 150 | 1 | 67: dwg/ok/ok |
| dwg-testi | 163 | 3 | 67: dwg/ok/ok; B2: dwg/dwg/ok; B7: dwg/dwg/ok |
| dwg-vuoto | 130 | 1 | 67: dwg/ok/ok |
| dwg-xref | 150 | 1 | 67: dwg/ok/ok |
| dwg-xref-parte | 143 | 1 | 67: dwg/ok/ok |

## LibreDWG

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-acis | 167 | 15 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-blocchi | 206 | 70 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-entita-base | 148 | 21 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-grande | 100130 | 100010 | 100: extra/ok/ok; 1000: extra/ok/ok; 10000: extra/ok/ok; 10001: extra/ok/ok; 10002: extra/ok/ok |
| dwg-layout | 174 | 24 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-non-gestiti | 195 | 35 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-quote | 534 | 343 | 100: extra/ok/ok; 108: extra/ok/ok; 109: ok/ok/dwg; 10A: extra/ok/ok; 10B: extra/ok/ok |
| dwg-quote-z | 144 | 22 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-retini | 163 | 36 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-simbolo | 165 | 39 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-simbolo-contatto | 143 | 20 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-solid | 143 | 21 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-specchiati | 150 | 27 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-testi | 163 | 32 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-vuoto | 130 | 10 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-xref | 150 | 19 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-xref-parte | 143 | 19 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
