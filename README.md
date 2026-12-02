# dwg-analisi

Banco di prova per decidere come [Tecnigrafo](https://github.com/Matleyx78/tecnigrafo)
leggerà e scriverà i DWG di AutoCAD (2010, 2013 e 2018). Mette alla prova le
due librerie libere che li trattano, sugli stessi file veri di AutoCAD:

- [ACadSharp](https://github.com/DomCR/ACadSharp) (C#, MIT), candidata al port
  in C++;
- [LibreDWG](https://github.com/LibreDWG/libredwg) (C, GPL-3), oracolo nei
  test e possibile fonte per i tipi che ACadSharp non conosce.

È l'analisi chiesta dalla
[tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), nel
quadro della [tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075)
e della scheda [0.8.3 — DWG in lettura](https://github.com/Matleyx78/tecnigrafo/blob/main/docs/tappe/0.8.3-dwg-lettura.md).
In Tecnigrafo non entra codice da qui: ne escono il documento di analisi, la
bozza dell'ADR «DWG: lettura e scrittura» e i pacchetti dimensionati.

## Che cosa c'è

| Percorso | Contenuto |
|---|---|
| `docs/analisi.md` | il documento di analisi, passo per passo; il § 6 ha le proposte e i pacchetti |
| `docs/bozza-adr-dwg.md` | la bozza dell'ADR «DWG: lettura e scrittura» |
| `bench/` | il banco: versioni fissate, programma su ACadSharp, confronto dei DXF per handle con ezdxf |
| `.github/workflows/bench.yml` | la CI su Linux che costruisce le librerie e fa girare il banco |
| `risultati/` | ciò che scrive la CI: tabelle, dettagli per file, log ripuliti, DWG riscritti |

## I passi

1. DWG di prova in `dwg/` di [dxf-test-file](https://github.com/Matleyx78/dxf-test-file),
   ognuno con il DXF gemello di AutoCAD nella stessa versione (fatto).
2. **Lettura:** le due librerie leggono gli stessi DWG e ne scrivono il DXF,
   confrontato per handle con il gemello di AutoCAD; coerenza fra 2010, 2013 e
   2018; oggetti persi o lasciati grezzi, per tipo.
3. **Scrittura:** le due librerie riscrivono gli stessi disegni, da DWG e da
   DXF, nella stessa versione; i DWG riscritti stanno in `risultati/`.
4. **Seduta con AutoCAD** sul PC del responsabile: ogni DWG riscritto aperto
   con `accoreconsole`, `AUDIT` senza correggere, salvato in DXF 2018.
5. Tabella per tipo di oggetto e confronto fra i due impianti.
6. Risultato e proposte per le decisioni D4, D5, D6 e D8 della #1075.

## Licenza

GPL-3.0-or-later, come Tecnigrafo e LibreDWG ([LICENSE](LICENSE)). Le
librerie non sono copiate qui: la CI le scarica ai commit scritti in
`bench/versions.env`. I file di prova sono CC0, in dxf-test-file.
