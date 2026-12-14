# ADR NNNN: DWG: lettura e scrittura

<!--
Bozza preparata nel passo 6 dell'analisi (tecnigrafo#1082), dai dati di
docs/analisi.md. L'ADR vero si scrive in Tecnigrafo con il piano della
0.8.3, dopo le decisioni D4, D5, D6 e D8 della tecnigrafo#1075: dove la bozza
dipende da una di queste lo dice, con la proposta dell'analisi.
-->

- **Stato:** Proposto
- **Data:** AAAA-MM-GG

## Contesto

Tecnigrafo deve aprire e salvare i DWG 2010, 2013 e 2018 (AC1024, AC1027,
AC1032) per sostituire AutoCAD: lettura nella 0.8.3, scrittura nella 0.8.4
(#1075; DECISIONI.md, 2026-11-29, «DWG nelle 0.8.x»). Il DWG non ha una
specifica di Autodesk. Ci sono due librerie libere: ACadSharp (C#, MIT), di
cui la #634 aveva deciso il port, e LibreDWG (C, GPL-3.0-or-later).

L'analisi in `Matleyx78/dwg-analisi` (#1082) le ha provate sui 18 gruppi di
DWG di prova di dxf-test-file, e poi sui gruppi aggiunti (polilinee, ellissi,
spline, reti, varianti di `TABLESTYLE`), in lettura, in scrittura e con
AutoCAD LT 2026.
I fatti che decidono questo ADR:

1. **Lettura.** ACadSharp, dove decodifica, è preciso (20 dei 22 tipi gestiti
   da Tecnigrafo nel 2018), ma non conosce 6 tipi e ne scarta 8 già in
   lettura. LibreDWG decodifica quasi tutto, ma sbaglia 9 dei 22 tipi gestiti.
   Il riferimento resta il DXF gemello di AutoCAD.
2. **Scrittura da DWG.** AutoCAD accetta 48 DWG su 52 riscritti da LibreDWG,
   quasi alla lettera, e 46 su 52 di ACadSharp, che però perde ciò che non
   conosce e cambia campi che legge bene: lettore e scrittore sono due
   descrizioni dello stesso tipo, e divergono. LibreDWG, che ne ha una sola,
   riscrive ciò che legge. Il contenitore di ACadSharp regge il file da
   100.000 linee; LibreDWG lo rompe.
3. **Scrittura da DXF**, il caso di Tecnigrafo: nessuno dei 104 file delle due
   librerie passa. Basta un riferimento a un oggetto che non c'è
   (`ACDBPLACEHOLDER`), o le variabili che esistono solo nel DWG lasciate a 0.
4. **AutoCAD** rifiuta un file per un solo oggetto codificato male o per un
   riferimento a un handle che manca; tollera le versioni delle classi a 0 e i
   reattori verso oggetti scartati. Il recupero ripara e dice quale oggetto
   era rotto.
5. **Il DXF non è il DWG.** `CELLSTYLEMAP`, `TABLECONTENT` e `TABLEGEOMETRY`
   esistono solo nel DXF: AutoCAD li ricava dai dati del DWG. Nei DXF 2010 e
   2013 ci sono oggetti di round-trip che il DWG non ha. Il DWG ha campi e
   variabili d'intestazione che il DXF non porta. E il DXF porta valori che
   AutoCAD calcola: dal 2013 il DWG di una spline per punti di passaggio ha
   solo i dati di adattamento e il DXF i punti di controllo; la spline chiusa
   per vertici il DWG la tiene compatta e il DXF in un'altra forma; i codici
   vecchi di `TABLESTYLE` vengono dai suoi stili di cella (analisi, § 9).

## Decisione

1. **Dove.** Il codec sta in `io` (`io/src/dwg/`), con `readDwg` e `writeDwg`
   accanto a `readDxf` e `writeDxf`. Nessun modulo nuovo e nessuna dipendenza:
   LibreDWG resta un programma separato, solo nella CI Linux.
2. **Codec ibrido** (proposta per la scelta fra port e ibrido):
   - **Portati da ACadSharp:** flusso di bit, contenitore R2004 (intestazione
     cifrata, mappe di pagine e sezioni, LZ77 nei due versi, CRC e checksum),
     classi, mappa degli handle e cornice degli oggetti.
   - **Scritti da noi, con una descrizione unica per tipo:** i tipi e le
     variabili d'intestazione. I campi vengono dal lettore di ACadSharp e da
     `dwg.spec` e `header_variables.spec` di LibreDWG, incrociati e verificati
     sui gemelli di AutoCAD. Dove nessuna delle due è giusta si usa il metodo
     dei buchi della #1075. Lo scrittore di ACadSharp non si porta.
3. **Descrizione unica.** Ogni tipo si descrive una volta sola, in C++ senza
   macro: un modello di funzione sui campi, istanziato per leggere e per
   scrivere. Ogni campo ha la codifica nel DWG, la versione da cui c'è e il
   codice di gruppo DXF, se ne ha uno. La stessa descrizione legge, scrive ed
   elenca i gruppi. Lettore e scrittore non possono divergere.
4. **Rappresentazione intermedia: gruppi DXF** nell'ordine di AutoCAD (D6, A).
   Un DWG letto diventa la sequenza di gruppi del suo DXF e passa dallo stesso
   assemblatore di `readDxf`. Accanto ai gruppi il lettore conserva i **bit
   originali di ogni oggetto**, decodificato o no, legati alla versione letta.
   L'ordine dei gruppi segue la descrizione; dove AutoCAD scrive il DXF in un
   ordine diverso, la descrizione lo dichiara. Dove il DXF di AutoCAD porta
   valori che il DWG non ha, la descrizione dichiara anche il calcolo: i punti
   di controllo delle spline per punti di passaggio (con `spline_fit` di
   solid-space, ADR 0023 di solid-space), la forma delle spline chiuse, i
   bit del codice 70 e la normale delle spline piane, i codici vecchi di
   `TABLESTYLE` e l'oggetto `CELLSTYLEMAP`. I valori calcolati si confrontano
   con il gemello entro la fascia delle spline, non entro 1e-9.
5. **Flusso di bit nei due versi** dalla 0.8.3, con i tre flussi di un oggetto
   (dati, stringhe, handle), provato con `read(write(x)) == x`.
6. **Handle stabili** (`EntityId` = handle). I bit copiati non si correggono,
   perché i riferimenti relativi dipendono dall'handle dell'oggetto stesso.
7. **Salvataggio nella versione letta:**
   - un oggetto **non modificato** si riscrive con i suoi bit originali, che
     sia decodificato o grezzo (D2);
   - un oggetto **modificato** si ricodifica: i campi che hanno un gruppo DXF
     vengono dal documento, quelli solo-DWG dai suoi bit originali, salvo
     quelli che dipendono dalla geometria (i dati di adattamento di una spline
     il cui DXF porta solo i punti di controllo), che non sarebbero più veri:
     quell'oggetto si scrive nella forma che i gruppi permettono, e la forma
     va provata con AutoCAD nella 0.8.4;
   - un oggetto **nuovo** si codifica con i valori predefiniti della
     descrizione per i campi solo-DWG;
   - le classi nuove vanno solo in coda (D2).
8. **Salvataggio da DXF, da `.cadx` o in un'altra versione:** tutto si
   codifica con la descrizione. In più:
   - le variabili d'intestazione e i campi solo-DWG hanno valori validi, mai
     0 per difetto (AutoCAD segnala `UXAREA` e le altre a 0);
   - gli oggetti solo-DXF si traducono nella forma del DWG (`CELLSTYLEMAP` negli
     stili di cella di `TABLESTYLE`, con lo stile di cella `Table` ricostruito
     dai codici 40, 41 e 70; i codici 280 e 281, titolo e intestazione
     soppressi, nel DWG non esistono) o si tolgono, se AutoCAD li ricava da sé;
   - gli oggetti di round-trip dei DXF 2010 e 2013 non si scrivono;
   - le classi hanno le versioni di AutoCAD per la versione scritta.
9. **Riferimenti.** Negli oggetti decodificati il file scritto non ha mai un
   riferimento a un handle che non c'è, salvo i reattori. Un oggetto omesso
   (un tipo grezzo senza codificatore, D3 e #1075) o cancellato si toglie
   anche dal suo proprietario: dizionario, lista delle entità, gruppo. È
   un'eccezione all'ADR 0018, punto 4, che nel DXF lascia questi riferimenti:
   nel DWG AutoCAD rifiuta il file. I bit grezzi non si correggono (D2): un
   oggetto grezzo che punta a un oggetto cancellato resta com'è, ed è un caso
   da sondare con AutoCAD nella 0.8.4.
10. **Grezzi** (D2, D3): gli oggetti non decodificati si conservano come bit,
    le sezioni non decodificate (`AcDsPrototype_1b` con i dati ACIS e le
    altre) come byte. Si riscrivono solo nella versione letta. Verso un'altra
    versione, il DXF o `.cadx` compare l'avviso dell'ADR 0006, punto 2, con
    l'elenco per tipo; se l'utente accetta, si omettono, con la regola del
    punto 9.
11. **Tipi decodificati** (D4, B rivista): quelli gestiti; quelli di ogni
    disegno fatto dal modello, perché un disegno nuovo o un DXF salvato in DWG
    li deve scrivere; i più comuni. Gli altri restano grezzi; il loro elenco,
    con la fonte di ciascuno, è la lista di lavoro dei completamenti.
12. **Versioni:** si leggono AC1024, AC1027 e AC1032; le altre si rifiutano con
    il messaggio della #634. `SAVE` e `QSAVE` scrivono nella versione letta,
    `SAVEAS` in una delle tre (D9).
13. **Determinismo:** stessi dati, stessi byte. Date, GUID e semi sono fissati
    nei test.
14. **Firma del file.** I DWG di Tecnigrafo dicono di essere scritti da
    Tecnigrafo (AppInfo e simili) e non imitano mai la firma o l'avviso
    «TrustedDWG» di Autodesk.
15. **Errori e limiti** come l'ADR 0017, punti 6 e 7. Ogni lettura del file è
    controllata contro i limiti dal primo pacchetto, con il fuzzing dell'ADR
    0020.
16. **Verifica:**
    - **lettura, in CI:** il nostro DWG → DXF contro il gemello di AutoCAD, per
      handle, con la tolleranza dell'ADR 0018, punto 6. Il riferimento è il
      2018; il 2010 e il 2013 si confrontano senza gli oggetti di round-trip.
      La coerenza fra le tre versioni si misura sugli oggetti del disegno, non
      su tutti gli handle;
    - **LibreDWG** (`dwg2dxf`, `dwgread`) legge senza errori i nostri DWG; non
      si confronta per uguaglianza, perché sbaglia tipi che noi leggiamo giusti;
    - **ricodifica, in CI:** ogni oggetto di un tipo decodificato, nei DWG di
      AutoCAD dei casi di prova, ricodificato dalla descrizione dà gli stessi
      bit dell'originale; le eccezioni sono elencate e motivate;
    - **scrittura, con AutoCAD:** lo script gemello di `New-TestFile.ps1` (D7):
      la console apre il file, `AUDIT` trova zero errori e il DXF salvato è
      uguale al nostro. Il confronto dei DXF è necessario: AutoCAD accetta un
      valore sbagliato se è codificato bene (analisi, §§ 8.2 e 9.4). Se la
      console non apre il file, il recupero dice quale oggetto è rotto. I file
      accettati entrano nel sigillo;
    - **ODA File Converter:** no (D8, A).
17. **Licenza e provenienza** (D5, A): un file portato da ACadSharp porta
    l'intestazione GPL, la riga di provenienza (file e commit) e l'avviso MIT.
    Una descrizione che prende campi da LibreDWG porta la riga di provenienza
    (file e release) e l'avviso di copyright di LibreDWG, che è GPL-3.0-or-later
    come Tecnigrafo. Il testo MIT va negli avvisi di terzi, anche negli
    installatori della 0.9. È un'eccezione esplicita alla regola «non copiare
    codice» di AGENTS.md, prevista dall'ADR 0003.

## Alternative considerate

- **Port intero di ACadSharp**, lettore e scrittore (#634). Scartato: due
  descrizioni per tipo, e i dati mostrano dove divergono (`LAYOUT`, `DIMSTYLE`,
  `MTEXT`, `DIMENSION`, `VISUALSTYLE`, `MINSERT`). In più scarta
  gli oggetti che non conosce, contro la D2, e ogni tipo va portato due
  volte.
- **Port di LibreDWG.** Scartato: il contenitore e le liste delle entità si
  rompono sui file grandi, la lettura sbaglia 9 tipi gestiti, e il codice è C
  con molte macro, che non si porta così com'è. Le sue descrizioni restano una
  fonte (punto 2).
- **LibreDWG come libreria collegata.** Scartato: dipendenza C nuova, beta, con
  falle di memoria corrette a ogni release, e lo stesso problema dei file
  grandi.
- **Ricodificare sempre tutto, senza copiare i bit originali.** Scartato: ogni
  campo solo-DWG andrebbe tenuto nel documento, e ogni salvataggio
  rischierebbe il recupero anche sugli oggetti che l'utente non ha toccato.
  La riscrittura fedele è la sola strada che AutoCAD ha accettato quasi senza
  riserve.
- **Modello tipizzato con JSON e due traduttori** (D6, B). Scartato: il DXF ha
  funzionato come formato neutro dei confronti nell'analisi, e Tecnigrafo
  tiene già il disegno come gruppi DXF.
- **ODA File Converter in CI** (D8, B). Scartato: licenza chiusa e revocabile,
  e non dà il verdetto di AutoCAD, che è quello che conta.

## Conseguenze

- **Più facile:** lettore e scrittore non divergono; la scrittura dei tipi è
  pronta quando è pronta la lettura, e la ricodifica bit per bit si prova in CI
  già nella 0.8.3. Un DWG aperto e salvato senza modifiche torna com'era,
  oggetto per oggetto.
- **Più difficile:** la descrizione unica è un'interfaccia nuova, da progettare
  bene una volta. Ogni tipo prende i campi da due fonti, da incrociare. La
  memoria del documento cresce dei bit originali, all'incirca la dimensione
  del DWG decompresso.
- **La 0.8.3 cresce e la 0.8.4 cala:** i codificatori dei tipi escono dalla
  0.8.4, che resta con il contenitore in scrittura, gli oggetti modificati e
  nuovi, il DXF verso DWG e i comandi.
- **Da fare:** i richiami negli ADR 0003, 0006 (punto 4), 0017, 0018 (punto 4,
  per il punto 9), 0020, 0021, 0041 (punto 10) e 0045; le schede della 0.8.3
  e della 0.8.4 (criteri di lettura e di LibreDWG); gli avvisi di terzi della
  0.9; la lista di lavoro dei tipi grezzi.
- **Rischi che restano:** i DXF verso DWG, che nessuna delle due librerie ha
  saputo scrivere: con le condizioni del § 8.6 dell'analisi ACadSharp li
  scrive tutti, ma va provato il nostro scrittore; il disegno nato da zero; l'ordine dei gruppi DXF per tipo;
  il tempo del passaggio attraverso i gruppi, da misurare contro l'obiettivo
  della 1.0; le spline per punti di passaggio con una tolleranza, i cui punti
  di controllo calcolati da noi non tornano con quelli di AutoCAD; le spline
  scritte da DXF, che AutoCAD ricostruisce e scarta se i dati non tornano;
  AutoCAD 2021 non provato (solo LT 2026).
