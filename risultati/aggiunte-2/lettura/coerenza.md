# Lettura: coerenza fra le versioni

Scritto dalla CI. Per ogni disegno e libreria, gli handle presenti nei gemelli 2010, 2013, 2018: quanti hanno lo stesso esito nelle tre versioni e, per quelli che no, i primi esempi (handle ed esito in ogni versione). L'esito è quello della colonna «Dal DWG» di [riepilogo.md](riepilogo.md): `ok`, `extra` (dal DWG solo codici in più), `dwg` (altre differenze dalla lettura del DWG), `missing` (perso solo dalla via DWG) o `not_in_dwg`.

## ACadSharp

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-ellissi | 166 | 1 | 67: dwg/ok/ok |
| dwg-polilinee-reti | 465 | 1 | 67: dwg/ok/ok |
| dwg-spline | 165 | 2 | 67: dwg/ok/ok; 9: dwg/ok/ok |
| dwg-stile-tabella-base | 133 | 1 | 67: dwg/ok/ok |

## LibreDWG

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-ellissi | 166 | 32 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
| dwg-polilinee-reti | 465 | 33 | 125: extra/ok/ok; 177: extra/ok/ok; 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok |
| dwg-spline | 165 | 22 | 104: extra/ok/ok; 12F: extra/ok/ok; 15F: extra/dwg/dwg; 1A9: extra/ok/ok; 1AA: extra/ok/ok |
| dwg-stile-tabella-base | 133 | 10 | 67: dwg/ok/ok; 69: dwg/dwg/ok; 6B: dwg/dwg/ok; 6D: extra/ok/ok; 6E: extra/ok/ok |
