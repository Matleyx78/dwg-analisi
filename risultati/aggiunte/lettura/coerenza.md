# Lettura: coerenza fra le versioni

Scritto dalla CI. Per ogni disegno e libreria, gli handle presenti nei gemelli 2010, 2013, 2018: quanti hanno lo stesso esito nelle tre versioni e, per quelli che no, i primi esempi (handle ed esito in ogni versione). L'esito è quello della colonna «Dal DWG» di [riepilogo.md](riepilogo.md): `ok`, `extra` (dal DWG solo codici in più), `dwg` (altre differenze dalla lettura del DWG), `missing` (perso solo dalla via DWG) o `not_in_dwg`.

## ACadSharp

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-polilinee | 307 | 1 | 67: dwg/ok/ok |

## LibreDWG

| Disegno | Handle comuni | Esiti diversi | Esempi |
|---|---|---|---|
| dwg-polilinee | 307 | 20 | 111: extra/ok/ok; 113: extra/ok/ok; 119: extra/ok/ok; 120: extra/ok/ok; 67: dwg/ok/ok |
