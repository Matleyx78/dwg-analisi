# Lavoro per Claude Code sul PC

Le cose che solo il PC del responsabile può fare, cioè quelle che hanno
bisogno di AutoCAD. Le scrive la chat che lavora a questo repository; le fa
Claude Code sul PC, una voce alla volta, quando il responsabile lo chiede.
Gli script e le ricette restano sul PC, in `C:\TecnigrafoBuild`, mai qui (vedi
[`AGENTS.md`](../AGENTS.md)).

Per ogni voce:

1. `git pull` di `main` e controllo che i file elencati ci siano.
2. Il lavoro, con la skill `file-di-prova-autocad`.
3. Una pull request in `Matleyx78/dwg-analisi` con gli esiti ripuliti (niente
   nomi, percorsi o utenti), dove dice la voce. Nella stessa pull request si
   aggiorna lo **stato** della voce qui sotto: «fatto», con il numero della
   pull request. Se qualcosa non si è potuto fare, si scrive che cosa e
   perché, senza inventare l'esito.
4. Un file di prova nuovo non va qui: va in `Matleyx78/dxf-test-file`, con una
   pull request là, e qui si scrive solo il suo numero.

Il merge è del responsabile. La lettura degli esiti la fa poi la chat, nel
documento di analisi.

## 1. Seduta con AutoCAD: DXF → DWG con il segnaposto, e polilinee riscritte

**Stato:** fatto, pull request #9, esiti in
[`risultati/autocad-dxf-dwg/`](../risultati/autocad-dxf-dwg/esiti.md):

- console sui 63 DWG il 02/12/2026, con AutoCAD LT 2026;
- recupero senza mani dei 23 file che la console non apre il 03/12/2026, in
  `recupero/`: 21 recuperati. Su `dwg-non-gestiti` 2010 e 2013 AutoCAD si
  blocca e viene fermato dopo 300 s, quindi non c'è esito.

**Perché.** Nessun DXF salvato in DWG dalle due librerie è stato accettato da
AutoCAD (§ 4 di [`analisi.md`](analisi.md)). Per ACadSharp l'unica causa
trovata era il segnaposto `ACDBPLACEHOLDER` del dizionario degli stili di
stampa. Questi file la tolgono. Se AutoCAD li apre con zero errori, era
l'unica causa; se no, il recupero dice che cos'altro manca. In più, i DWG
riscritti di `dwg-polilinee` non li ha ancora aperti nessuno.

**File** (48 + 12 + 3):

- i DWG di `risultati/dxf-dwg/dwg/segnaposto/`, elencati con SHA-256 in
  [`risultati/dxf-dwg/elenco.json`](../risultati/dxf-dwg/elenco.json) (campo
  `file`, relativo a `risultati/`);
- i 12 DWG di `risultati/aggiunte/scrittura/dwg/`, elencati in
  [`risultati/aggiunte/scrittura/elenco.json`](../risultati/aggiunte/scrittura/elenco.json)
  (campo `file`, relativo a `risultati/aggiunte/`);
- per controllo, i tre originali `dwg/dwg-polilinee-2010.dwg`, `-2013` e
  `-2018` di dxf-test-file al commit `ecc948b`.

**Come.** Lo stesso script dei passi 4 e del secondo giro
([`passo-4-autocad.md`](passo-4-autocad.md)): controllo dello SHA-256,
apertura con la console, `AUDIT` senza correggere, DXF 2018 con 16 decimali
(per `dwg-grande` solo l'esito, non il DXF). Per i file che la console non
apre, il recupero senza mani come nel secondo giro, con `AUDIT` dopo. Va bene
AutoCAD LT 2026; l'esito scrive il prodotto e la versione.

**Esiti** in `risultati/autocad-dxf-dwg/`, nello stesso formato di
`risultati/autocad-esperimenti/`: `esiti.json`, `esiti.md`, `log/`, `dxf/`,
`recupero/`.

## 2. Il primo buco: `TABLESTYLE`

**Stato:** fatto. File in dxf-test-file, tutti `RESULT: PASS`:

- base e 10 varianti il 03/12/2026 con AutoCAD LT 2026, pull request
  [Matleyx78/dxf-test-file#35](https://github.com/Matleyx78/dxf-test-file/pull/35);
- lo stile di cella `CELLA-PROVA` il 13/12/2026, a mano con la finestra di
  `TABLESTYLE` di AutoCAD 2021 (la console non ha la finestra né ActiveX, e i
  codici DXF vecchi non hanno stili di cella), pull request
  [Matleyx78/dxf-test-file#39](https://github.com/Matleyx78/dxf-test-file/pull/39):
  variante `dwg-stile-tabella-cella`, solo 2018. Il disegno di partenza è
  fatto dalla ricetta della base, quindi `PROVA` è la stessa copia; nel
  `CELLSTYLEMAP` di `PROVA` (8D) `CELLA-PROVA` è il quarto stile, id 101;
- nel confronto di `dwg-stile-tabella-cella` con la base (LT 2026 contro
  AutoCAD 2021), fuori dalla tabella cambiano anche `$ACADMAINTVER`, il
  contatore della tabella `VIEW`, l'XDATA `DbSaveVer` della tabella `VPORT`
  (la scrive solo LT) e la vista attiva `*Active`, oltre agli oggetti che
  AutoCAD rifà a ogni salvataggio con handle nuovi. L'interfaccia aveva
  aggiunto un `FBXASSET` al materiale `Global`, che la ricetta toglie. Tutto
  scritto nel `.txt` e nella pull request;
- `PROVA` è copiato da `Standard` con `entmakex` + `dictadd` e le varianti
  cambiano i codici DXF con `entmod`. La copia ha la stessa `TABLESTYLE` di
  `Standard`, ma nel suo `CELLSTYLEMAP` 18 valori sono 0,045 invece di 1,125;
  ogni variante differisce dalla base solo nel suo parametro;
- i margini (`40`, `41`) valgono per tutti e tre gli stili di cella, non solo
  per i dati (scritto nel `.txt` della variante).

**Perché.** Nessuna delle due librerie legge bene `TABLESTYLE`, che sta in
ogni disegno. Nel DXF AutoCAD ne ricava anche `CELLSTYLEMAP`, che nel DWG non
c'è (§ 6.3 di [`analisi.md`](analisi.md)). Con il metodo dei buchi della
tecnigrafo#1075 servono coppie di DWG e DXF che cambiano **un parametro alla
volta**: dal confronto dei bit si capisce dove sta ogni campo.

**File** in `dxf-test-file/dwg/`, gruppo `dwg-stile-tabella`, con la skill e
il modello di sempre:

- `dwg-stile-tabella-base`: uno stile di tabella `PROVA` copiato da
  `Standard` senza cambiare niente, in 2010, 2013 e 2018;
- una variante per parametro, **solo in 2018**, ognuna uguale alla base
  salvo un valore riconoscibile (mai un predefinito):
  - direzione della tabella verso l'alto;
  - titolo soppresso;
  - intestazione soppressa;
  - margine orizzontale e margine verticale delle celle dei dati;
  - stile di testo, altezza e colore del testo dei dati;
  - colore di riempimento delle celle dei dati;
  - allineamento delle celle dei dati;
  - spessore e colore dei bordi esterni dei dati;
  - bordi interni invisibili;
  - formato dei dati (per esempio decimale con 3 cifre);
  - uno stile di cella nuovo, `CELLA-PROVA`, aggiunto allo stile.

Ogni file nel suo DWG e nel DXF gemello della stessa versione, con il
rapporto `.txt` di sempre. Nel `.txt`, l'handle dello stile `PROVA` e quello
del suo `CELLSTYLEMAP` nel DXF. Se un parametro non si riesce a cambiare
dalla ricetta, né con i comandi né con AutoLISP, si salta e si scrive nel
`.txt`.

**Esiti:** una pull request in dxf-test-file; qui solo il suo numero nello
stato.

## 3. Seduta con AutoCAD: DXF → DWG con gli stili

**Stato:** fatto, pull request #11, esiti in
[`risultati/autocad-dxf-dwg-stili/`](../risultati/autocad-dxf-dwg-stili/esiti.md):

- console sui 48 DWG il 03/12/2026, con AutoCAD LT 2026: 44 superati;
- recupero senza mani dei 4 file che la console non apre: `dwg-acis-2010`
  recuperato; su `dwg-non-gestiti` 2010, 2013 e 2018 AutoCAD si blocca e
  viene fermato dopo 300 s, quindi non c'è esito;
- diagnosi del blocco il 03/12/2026, sezione in fondo a `esiti.md`, dati in
  `recupero/diagnosi/`. Il recupero è rifatto con `PROXYNOTICE` 0, `CMDDIA`
  0, tempo massimo 900 s, finestre lette ogni 2 s e CPU ogni 10 s:
  - nessuna finestra di dialogo;
  - l'originale di AutoCAD si recupera sempre;
  - `stili` 2010 e 2013 e `segnaposto` 2013 non rispondono per 900 s, con
    la CPU intorno al 100% di un core;
  - `stili` 2018 si recupera (15,5 s in un giro, 295 s nell'altro), e
    `segnaposto` 2010 in 22 s.

**Perché.** Nella voce 1 il segnaposto ha fatto aprire quasi tutti i file del
2013 e del 2018, ma con 18 errori di `AUDIT` sulla `TABLESTYLE`. Nel 2010 il
recupero scarta un `VISUALSTYLE` (§ 8 di [`analisi.md`](analisi.md)). La
variante `stili` ha in più queste due cose prese dal DWG originale: dice se
la lista del § 8.3 basta.

**File** (48): i DWG della variante `stili` in
`risultati/dxf-dwg/dwg/stili/`, elencati con SHA-256 in
[`risultati/dxf-dwg/elenco.json`](../risultati/dxf-dwg/elenco.json) (campo
`variant` = `stili`, campo `file` relativo a `risultati/`). Gli altri file
dell'elenco, `segnaposto`, sono già stati aperti nella voce 1: non si
riaprono.

**Come.** Come la voce 1: console con `AUDIT` senza correggere e DXF 2018 a 16
decimali (per `dwg-grande` solo l'esito); per i file che la console non apre,
il recupero senza mani con `AUDIT` dopo, tempo massimo 300 s. Va bene AutoCAD
LT 2026. Se `AUDIT` trova errori ma il log non ne mostra le righe, si scrive
così com'è.

**Esiti** in `risultati/autocad-dxf-dwg-stili/`, nello stesso formato di
`risultati/autocad-dxf-dwg/`.

## 4. Seduta con AutoCAD: DXF → DWG senza i grezzi

**Stato:** fatto, pull request #13, esiti in
[`risultati/autocad-dxf-dwg-grezzi/`](../risultati/autocad-dxf-dwg-grezzi/esiti.md):

- console sui 9 DWG il 03/12/2026, con AutoCAD LT 2026: tutti e 9 aperti,
  6 superati;
- `senza-grezzi`: `dwg-acis` 2010, 2013 e 2018 superati; `dwg-non-gestiti`
  2010, 2013 e 2018 aperti con 2 errori di `AUDIT` (`AcDbLeader`, «Bad mtext
  id», non corretti con `AUDIT _N`);
- `senza-annotazioni`: `dwg-non-gestiti` 2010, 2013 e 2018 superati;
- recupero non fatto: la console ha aperto tutti i file, quindi non c'era un
  file da recuperare.

**Perché.** Con la variante `stili` passano 44 file su 48. Non passano
`dwg-acis-2010`, dove il recupero scarta i solidi ACIS, e `dwg-non-gestiti`,
dove AutoCAD calcola senza finire (§ 8.4 di [`analisi.md`](analisi.md)).
Tecnigrafo lascerebbe grezzi la `ACAD_TABLE` e i solidi, e da DXF li
ometterebbe. Queste varianti fanno lo stesso e dicono se basta, e se no quale
tipo blocca AutoCAD.

**File** (9), da [`risultati/dxf-dwg/elenco.json`](../risultati/dxf-dwg/elenco.json)
con i loro SHA-256 (campo `file` relativo a `risultati/`):

- variante `senza-grezzi`: tutti e 6 i file (`dwg-acis` e `dwg-non-gestiti`,
  2010, 2013 e 2018);
- variante `senza-annotazioni`: solo i 3 `dwg-non-gestiti`. I 3 `dwg-acis` di
  questa variante sono uguali a quelli di `senza-grezzi` e non si aprono.

**Come.** Come la voce 3: console con `AUDIT` senza correggere e DXF 2018 a 16
decimali; per i file che la console non apre, il recupero senza mani con
`AUDIT` dopo. Per il recupero, la sorveglianza della diagnosi della voce 3
(finestre ogni 2 s, CPU ogni 10 s, `PROXYNOTICE` 0, `CMDDIA` 0, tempo massimo
900 s), con la lettura della riga di comando corretta come nel giro B. Va bene
AutoCAD LT 2026.

**Esiti** in `risultati/autocad-dxf-dwg-grezzi/`, nello stesso formato di
`risultati/autocad-dxf-dwg-stili/`, e un commento con gli esiti nella
tecnigrafo#1082.

## 5. Seduta con AutoCAD: DWG riscritti del secondo lotto delle aggiunte

**Stato:** fatto, pull request #16, esiti in
[`risultati/autocad-aggiunte-2/`](../risultati/autocad-aggiunte-2/esiti.md):

- console sui 115 DWG il 13/12/2026, con AutoCAD LT 2026: 69 superati.
  Originali 23 su 23, riscritti da DWG 46 su 46 (ACadSharp e LibreDWG);
  ACadSharp da DXF 0 su 23 aperti; LibreDWG da DXF 14 su 23 aperti (i 2018
  tranne `dwg-spline`), nessuno superato: 4 errori di `AUDIT`
  nell'intestazione (`UX*`, `AUDIT` fermato dopo le tabelle) in
  `dwg-ellissi`, `dwg-polilinee-reti` e `dwg-stile-tabella-base`, 8 errori
  (in più `DIMTXT`/`DIMALTF` dello stile di quota `Annotative`) nelle 11
  varianti;
- recupero senza mani dei 32 file che la console non apre, con la
  sorveglianza della voce 3 (`PROXYNOTICE` 0, `CMDDIA` 0, tempo massimo
  900 s): 32 recuperati, nessun blocco, poi `AUDIT` 0. Il recupero scarta
  però delle entità: le due `PFACE` di `dwg-polilinee-reti` (ACadSharp e
  LibreDWG) e le tre reti `AcDbPolygonMesh` (LibreDWG, 2010 e 2013), e in `dwg-spline` di
  LibreDWG 3 spline nel 2010 e 7 nel 2013 e nel 2018. Dettagli in «In breve».

**Perché.** Il secondo lotto delle aggiunte (`bench/batches/2.env`,
dxf-test-file a `7cd064d`) ha riscritto con le due librerie i gruppi arrivati
dopo `dwg-polilinee`. Sono `dwg-ellissi`, `dwg-spline`, `dwg-polilinee-reti`
(`PFACE` e `3DMESH`) e i 12 `dwg-stile-tabella-*`, cioè la base in 2010, 2013
e 2018 e le 11 varianti solo in 2018. Questi DWG riscritti non li ha ancora
aperti nessuno. Come per le polilinee della voce 1, la seduta dice se AutoCAD
li accetta, e per gli stili di tabella se un parametro alla volta fa la
differenza.

**File** (92 + 23):

- i 92 DWG di `risultati/aggiunte-2/scrittura/dwg/`, elencati con SHA-256 in
  [`risultati/aggiunte-2/scrittura/elenco.json`](../risultati/aggiunte-2/scrittura/elenco.json)
  (campo `file`, relativo a `risultati/aggiunte-2/`): ACadSharp e LibreDWG, da
  DWG e da DXF;
- per controllo, i 23 originali dei gruppi del lotto, `dwg/<gruppo>-<versione>.dwg`
  di dxf-test-file al commit `7cd064d`, con lo SHA-256 del loro `.txt`.

**Come.** Come la voce 1: controllo dello SHA-256, apertura con la console,
`AUDIT` senza correggere, DXF 2018 con 16 decimali. Per i file che la console
non apre, il recupero senza mani con `AUDIT` dopo, con la sorveglianza della
voce 3 (finestre ogni 2 s, CPU ogni 10 s, `PROXYNOTICE` 0, `CMDDIA` 0, tempo
massimo 900 s). Vanno bene AutoCAD 2021 a casa o AutoCAD LT 2026 al lavoro.
L'esito scrive il prodotto e la versione. Le reti `PFACE` e `3DMESH` LT non le
crea, ma le apre.

**Esiti** in `risultati/autocad-aggiunte-2/`, nello stesso formato di
`risultati/autocad-dxf-dwg/`: `esiti.json`, `esiti.md`, `log/`, `dxf/`,
`recupero/`, con le varianti `riscritti` e `originale`.

## 6. Sonde in AutoCAD per la 0.8.4 (DWG in scrittura)

**Stato:** fatto in parte, pull request #18, esiti in
[`risultati/autocad-sonde-0.8.4/`](../risultati/autocad-sonde-0.8.4/esiti.md),
il 31/12/2026 con AutoCAD 2021:

- sonda 1 (lo script di controllo sul 2021): fatta, stessi esiti di LT 2026
  sui sei file di taratura. Lo script adattato non è ancora stato provato con
  LT 2026;
- sonda 2 (un oggetto grezzo che punta a un oggetto che non c'è): **fermata**.
  Il controllo `ricompresso` non si apre in nessuna versione: serve un attrezzo
  corretto, poi si rifà;
- sonda 3a (spline scritte da Tecnigrafo) e sonda 4 (file nato da zero): **non
  fatte**. AutoCAD scarta i tre DXF all'apertura («Did not receive
  PlotStyleName», tabella `LAYER`): servono DXF nuovi, poi si rifanno;
- sonda 3b (spline modificate in AutoCAD): fatta, 3 DWG su 3 superati;
- sonda 5 (oggetti che puntano a entità che si possono cancellare): fatta. File
  di prova nuovo `dwg-vincoli`, pull request
  [Matleyx78/dxf-test-file#54](https://github.com/Matleyx78/dxf-test-file/pull/54).
  Con il riferimento a una `LINE` che esiste il DWG è superato; con quello a un
  handle che non esiste si apre, con 1 errore di `AUDIT`.

**Perché.** Preparano il piano della tappa 0.8.4 di Tecnigrafo
([tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075), D7).
Le sedute passate erano con AutoCAD LT 2026: per questo serviva il 2021.

**Esiti** in `risultati/autocad-sonde-0.8.4/`: `esiti.json`, `esiti.md` con una
sezione per sonda, `log/`, `adt/`, `dxf/`, e in `dwg/` i DWG scritti da AutoCAD
nella sonda 3b e quelli modificati della 5, con i loro SHA-256.

## 7. Sonde in AutoCAD per la 0.8.4, secondo giro

**Stato:** fatto, pull request #19, esiti in
[`risultati/autocad-sonde-0.8.4-2/`](../risultati/autocad-sonde-0.8.4-2/esiti.md),
il 31/12/2026 con AutoCAD 2021. Niente è stato provato con LT 2026:

- A (il minimo per un DXF di Tecnigrafo): il 390 in ogni `LAYER` (basta `0`,
  senza dizionario) e la classe `AcDbDimStyleTable` nell'intestazione della
  tabella `DIMSTYLE`; con un `HATCH` anche 210/220/230, 71 e 97;
- B (i DWG che ne nascono): `AUDIT` a zero sui tre DXF, 9 DWG su 9 superati.
  Nessuna spline scartata; in `107` AutoCAD cambia il gruppo 70 da 2059 a 9.
  Con questa sono fatte anche la 3a e la 4 della voce 6;
- C (un layer nuovo in un disegno di AutoCAD): senza 390 il DXF è scartato, con
  il 390 si apre con zero errori;
- D (il riferimento a una `LINE` azzerato): i tre DWG si aprono, con 1 errore di
  `AUDIT` ciascuno;
- E: file di prova nuovo `dwg-spline-modificate`, pull request
  [Matleyx78/dxf-test-file#55](https://github.com/Matleyx78/dxf-test-file/pull/55).

**Perché.** Nel primo giro AutoCAD scartava i DXF di Tecnigrafo: serviva sapere
che cosa pretende, prima del piano della tappa 0.8.4
([tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075), D7).
La sonda 2 della voce 6 non si rifà.

**Esiti** in `risultati/autocad-sonde-0.8.4-2/`: `esiti.json`, `esiti.md` con una
sezione per parte, `log/`, `adt/`, `dxf/` (compresi i DXF di partenza accettati)
e in `dwg/` i DWG della parte B, con i loro SHA-256.
