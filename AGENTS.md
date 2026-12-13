# Istruzioni per agenti IA

Repository di prova di [Tecnigrafo](https://github.com/Matleyx78/tecnigrafo)
per l'analisi di ACadSharp e LibreDWG
([tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082)).
Valgono le regole di Tecnigrafo che servono qui; se una richiesta le
contraddice, fermati e segnalalo.

## Regole

- **Lingue:** codice, commenti nel codice e messaggi di commit in inglese;
  documenti, tabelle dei risultati e pull request in italiano.
- **Commit:** come `Matleyx78` con l'indirizzo noreply,
  `git config user.name Matleyx78` e
  `git config user.email 18114626+Matleyx78@users.noreply.github.com`; mai un
  indirizzo personale. Conventional Commits, riga `Assisted-by: <strumento>`,
  niente `git commit -s` (il `Signed-off-by` lo aggiunge il responsabile). La CI
  scrive i suoi commit come `github-actions[bot]`, con il suo noreply.
- **Merge:** solo il responsabile, con squash. Una pull request per passo
  dell'analisi; nella descrizione strumento, modello e impegno (per esempio
  «Claude Code, Claude Opus 5.5, impegno alto»).
- **Niente dati personali:** nessun nome, percorso, utente o indirizzo
  personale nei file, compresi log e risultati. I log della CI si ripuliscono
  prima del commit (`bench/run.py`).
- **Licenza:** GPL-3.0-or-later. Ogni file nuovo di codice comincia con
  `SPDX-License-Identifier: GPL-3.0-or-later` e
  `Copyright (C) 2026 The Tecnigrafo authors`.
- **Niente codice copiato:** ACadSharp (MIT) e LibreDWG (GPL-3) non entrano nel
  repository; la CI li scarica ai commit fissati in `bench/versions.env`. Le
  citazioni nel documento di analisi indicano file e righe.
- **Dati:** i DWG e i DXF di prova non si copiano; si prendono da
  `Matleyx78/dxf-test-file`, cartella `dwg/`, al commit fissato in
  `bench/versions.env`. Nel repository entrano solo i file **riscritti** dalle
  librerie (passo 3).

## Come si lavora

- Le sessioni cloud non installano pacchetti e non scaricano log né artefatti
  della CI: tutto gira in GitHub Actions su Linux
  (`.github/workflows/bench.yml`), e la CI **scrive i risultati in
  `risultati/` con un commit sul ramo**. Dopo ogni push aspetta la CI e fai
  `git pull` prima di continuare.
- Il banco ha due parti, ognuna con la sua firma (`bench/signature.sh`). Il
  **nucleo** (passi 2 e 3: `bench/run.py`, `dxfcmp.py`, `report.py`,
  `build.sh`, `versions.env`, `acadsharp/`) ha la firma in
  `risultati/firma.txt`; l'**analisi** (passo 5: `bench/analysis/`) in
  `risultati/firma-analisi.txt`; gli **esperimenti** (varianti di DWG per il
  secondo giro con AutoCAD: `bench/experiments/`) in
  `risultati/firma-esperimenti.txt`, e come il nucleo non si rifanno dopo che
  AutoCAD li ha aperti; le **aggiunte** (file di prova arrivati dopo, con il
  loro commit di dxf-test-file in `bench/additions/versions.env`: passi 2 e 3
  con `bench/run.py` così com'è) in `risultati/aggiunte/firma.txt`, con i
  risultati in `risultati/aggiunte/`. Un gruppo nuovo di file di prova entra
  dalle aggiunte, mai dal nucleo, e dopo il primo lotto (`dwg-polilinee`, i
  cui DWG riscritti AutoCAD ha aperto) entra con un **lotto** nuovo:
  `bench/batches/<n>.env` con il suo commit di dxf-test-file e i suoi casi,
  eseguito da `bench/batches/ci.sh`, firma in
  `risultati/aggiunte-<n>/firma.txt` e risultati in `risultati/aggiunte-<n>/`.
  Un lotto nuovo non rifà quelli di prima. Per lo stesso motivo non si
  cambiano `bench/additions/` (rifà il primo lotto), il `.env` di un lotto che
  ha già i risultati (rifà quel lotto) né `bench/batches/ci.sh` (rifà tutti i
  lotti dal secondo in poi). La CI rifà solo la parte la cui firma è
  cambiata (il nucleo rifà anche l'analisi). Con le firme uguali controlla
  soltanto che i risultati ci siano, ed è verde. Su `main` non scrive mai.
- **Toccare il nucleo rifà i DWG riscritti**, e ACadSharp scrive byte diversi
  a ogni giro: gli esiti di AutoCAD in `risultati/autocad/` non varrebbero
  più (l'analisi lo segnala controllando gli SHA-256) e il passo 4 andrebbe
  rifatto. Prima di cambiarlo, chiedi al responsabile.
- Se un passo del banco fallisce, la CI scrive comunque i log ripuliti in
  `risultati/` e mette le righe d'errore nelle annotazioni del controllo, che
  si leggono con l'API REST (`gh api .../check-runs/<id>/annotations`).
- Il documento di analisi è `docs/analisi.md`; lo scrive chi lavora, dai
  risultati della CI. Le decisioni restano nella
  [#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075) di Tecnigrafo.
- Gli script della seduta con AutoCAD (passo 4) stanno sul PC del
  responsabile, mai qui; qui entrano solo gli esiti ripuliti, in
  `risultati/autocad/` e nelle cartelle `risultati/autocad-*/` dei giri dopo.
- Il lavoro che solo il PC può fare (sedute con AutoCAD, file di prova nuovi)
  è in [`docs/da-fare.md`](docs/da-fare.md), con lo stato di ogni voce: la
  chat lo scrive, Claude Code sul PC lo fa e aggiorna lo stato.
- La **prova DXF → DWG** (`bench/dxfdwg/`, firma in
  `risultati/firma-dxf-dwg.txt`, risultati in `risultati/dxf-dwg/`) si
  comporta come gli esperimenti: non si rifà dopo che AutoCAD l'ha aperta.
- Il **metodo dei buchi** (`bench/holes/`, firma in
  `risultati/buchi/firma.txt`, risultati in `risultati/buchi/`) legge i bit
  degli oggetti dei DWG di prova con un lettore suo, in Python e senza le
  librerie, e li confronta fra la base e le varianti a un parametro e con il
  DXF gemello; con lo stesso lettore guarda che cosa i due scrittori cambiano
  nei DWG riscritti del secondo lotto, e confronta i DXF che AutoCAD ne ha
  salvato (voce 5 di `docs/da-fare.md`) con quelli degli originali. Non
  scrive DWG, quindi si può rifare quando serve; il commit di dxf-test-file è
  in `bench/holes/versions.env`.
