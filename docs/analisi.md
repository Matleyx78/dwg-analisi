# Analisi di ACadSharp e LibreDWG

Documento dell'analisi chiesta dalla
[tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082), per
decidere come Tecnigrafo leggerà (0.8.3) e scriverà (0.8.4) i DWG 2010, 2013 e
2018, e per le decisioni D4, D5, D6 e D8 della
[tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075). Cresce
un passo alla volta; i numeri vengono dalle tabelle che la CI scrive in
[`risultati/`](../risultati/), che restano la fonte.

## 1. Il banco

- **Librerie, ai commit fissati in [`bench/versions.env`](../bench/versions.env):**
  ACadSharp `4ef6c6a` (v3.8.59, il commit studiato nella #1075; la libreria
  è già passata a v3.8.60, ma il documento resta su questo) con il
  sottomodulo CSUtilities `07a173b`; LibreDWG 0.15 (`a8f182c`), costruita
  con CMake senza le parti facoltative. ezdxf 1.4.2. L'ambiente esatto
  dell'ultima esecuzione è in [`risultati/ambiente.md`](../risultati/ambiente.md).
- **Dati:** i 18 gruppi di `dwg/` di
  [dxf-test-file](https://github.com/Matleyx78/dxf-test-file) al commit
  `6946ece`, ognuno in 2010, 2013 e 2018 con il DXF gemello che AutoCAD ha
  salvato nella stessa sessione (`dwg-versioni-rifiutate` anche in 2000, 2004
  e 2007). I gruppi arrivati dopo (`dwg-polilinee`, poi `dwg-ellissi`,
  `dwg-spline`, `dwg-polilinee-reti` e `dwg-stile-tabella-*`) entrano con le
  aggiunte, a lotti, senza rifare il nucleo (§§ 7 e 9).
- **Lettura:** ACadSharp legge il DWG con `DwgReader` (oggetti sconosciuti
  tenuti) e lo scrive in DXF con `DxfWriter` (tutte le variabili
  d'intestazione); LibreDWG lo converte con `dwg2dxf` e ne elenca gli oggetti
  decodificati con `dwgread -O JSON`. Un piccolo programma C#
  ([`bench/acadsharp/`](../bench/acadsharp/)) elenca anche gli oggetti del
  `CadDocument` letto.
- **Confronto per handle** ([`bench/dxfcmp.py`](../bench/dxfcmp.py)): il DXF
  della libreria contro il gemello di AutoCAD, oggetto per oggetto, codice di
  gruppo per codice di gruppo; numeri con la tolleranza 1e-9 dell'ADR 0018 di
  Tecnigrafo, punto 6, stringhe esatte, handle come numeri. L'ordine dei
  codici diversi non conta: due scrittori DXF differiscono molto più
  nell'ordine che nel contenuto.
- **Controllo DXF→DXF:** il DXF di una libreria mescola due cose, la lettura
  del DWG e il suo scrittore DXF. Per separarle ogni libreria legge anche il
  gemello di AutoCAD e lo riscrive in DXF (ACadSharp `DxfReader` +
  `DxfWriter`, LibreDWG `dxfwrite`). Una differenza (codice e genere) che il
  controllo ha anche lui è della via DXF; quelle che solo la via DWG ha sono
  **della lettura del DWG**. Sono queste che contano per la 0.8.3, perché
  Tecnigrafo il DXF lo scrive già da sé.
- **Oggetti «non nel DWG»:** gli handle del gemello che nessuna delle due
  librerie trova nel DWG. Le due librerie leggono il file in modo
  indipendente, quindi quando sono d'accordo il motivo è AutoCAD (§ 2.4).
- **CI:** tutto gira in GitHub Actions su Ubuntu 24.04
  ([`bench.yml`](../.github/workflows/bench.yml)), che scrive i risultati nel
  repository con un commit sul ramo. Il banco ha due parti con due firme: il
  nucleo dei passi 2 e 3 e l'analisi del passo 5
  ([`bench/analysis/`](../bench/analysis/)), che lavora sui risultati già nel
  repository; la CI rifà solo la parte il cui codice è cambiato. Il nucleo non
  si rifà senza rifare anche il passo 4, perché ACadSharp scrive byte diversi
  a ogni giro e gli esiti di AutoCAD valgono per i file del repository (il
  passo 5 controlla gli SHA-256).

## 2. Passo 2: lettura

Tabelle: [riepilogo per file](../risultati/lettura/riepilogo.md),
[per tipo](../risultati/lettura/per-tipo.md),
[coerenza fra le versioni](../risultati/lettura/coerenza.md),
[messaggi](../risultati/lettura/messaggi.md); per ogni file e libreria i
dettagli (con gli esempi dei codici che non tornano) in
`risultati/lettura/dettagli/`.

### 2.1 In breve

- **Tutte e due leggono tutti i 55 DWG** (le 52 coppie 2010–2018 e le tre
  versioni vecchie) senza eccezioni né arresti, e i loro DXF si aprono con
  ezdxf senza errori dell'auditor.
- **Ciò che ACadSharp decodifica lo decodifica quasi sempre bene.** Sui 10.255
  oggetti dei gemelli 2010–2018 senza `dwg-grande`: 8.316 senza differenze
  dovute al DWG, 328 con soli codici in più, 270 con differenze vere, 113
  sconosciuti e 66 persi; 1.341 non sono nel DWG. Le differenze vere stanno
  in pochi tipi, quasi tutti di contorno (§ 2.2).
- **LibreDWG decodifica di più, ma meno pulito.** Sugli stessi oggetti: 6.535
  senza differenze, 640 con soli codici in più, 1.739 con differenze vere,
  3 sconosciuti, nessuno perso (97 decodificati lasciando bit avanzati).
  Molte differenze sono sistematiche e piccole, ma ce ne sono di vere su tipi
  che servono a Tecnigrafo (colori dei layer, `MTEXT`, `DIMSTYLE`, § 2.3).
- **Velocità:** `dwg-grande` (100.000 linee) si legge in 1,6–2,1 s con
  ACadSharp (solo `DwgReader`, compreso l'avvio di .NET) e in 0,35–0,6 s con
  LibreDWG compreso il DXF. Gli altri file in pochi millisecondi con LibreDWG
  e in circa 0,4 s con ACadSharp, quasi tutto avvio.
- Le due librerie concordano su ciò che **non è nel DWG**: `CELLSTYLEMAP`,
  `TABLECONTENT` e `TABLEGEOMETRY` nei DWG 2010–2018 e gli oggetti di
  «round-trip» dei DXF 2010 e 2013. Questo corregge un'ipotesi della #1075
  (§ 2.4).

### 2.2 ACadSharp

**Sconosciuti** (tenuti come `UnknownNonGraphicalObject` o `UnknownEntity`,
senza dati oltre a quelli comuni): `ACDBDETAILVIEWSTYLE` e
`ACDBSECTIONVIEWSTYLE` (in ogni disegno fatto dal modello),
`ACDB_TEXTOBJECTCONTEXTDATA_CLASS` (testo annotativo),
`ACDBASSOCPERSSUBENTMANAGER`, `ACDBPERSSUBENTMANAGER`,
`LARGE_RADIAL_DIMENSION` (quota raggio ridotta, un'entità!) e, nei DWG 2000–2007,
`CELLSTYLEMAP`.

**Persi** anche con `KeepUnknownNonGraphicalObjects`: `ACAD_EVALUATION_GRAPH`
e gli oggetti della cronologia dei solidi (`ACSH_HISTORY_CLASS`,
`ACSH_BOX_CLASS`, `ACSH_CONE_CLASS` e gli altri `ACSH_*`), 66 in tutto, tutti
in `dwg-acis`. Per il D2 (bit grezzi) il port non può partire dal lettore di
ACadSharp così com'è: deve tenere i bit di **ogni** oggetto della mappa degli
handle, anche di quelli che ACadSharp scarta.

**Differenze dovute al DWG** (codice di gruppo, oggetti, esempio):

| Tipo | Che cosa | Peso |
|---|---|---|
| `TABLESTYLE` (52 su 52) | 40 e 41 (margini) 0,06 invece di 1,5; 91 = 512 invece di 0 | vero, ma il tipo non è gestito |
| `LAYOUT` (159) | 6 assente (nome vuoto della vista di stampa); nei 2010 anche 102/360 | piccolo |
| `BLOCK` (291) | 4 (descrizione vuota) in più; in 21 il 70 (flag) è 0 invece di 2 | i flag sono veri |
| `HATCH` (6 su 30) | 63 e 421 del secondo colore del gradiente | vero |
| `LEADER` (3) | 40 e 41 (altezza e larghezza del testo) a 0 | vero |
| `ACAD_TABLE` (3) | flag e numeri delle celle a 0 | tipo non gestito |
| `3DSOLID`, `REGION` (11, solo 2010) | il dato ACIS (codice 1) manca | ACIS resta blob |
| `ATTRIB`, `ATTDEF`, `MTEXT`, `MLEADERSTYLE`, `MULTILEADER` (2010) | 360 diverso | artefatto: i dizionari d'estensione hanno altri handle nel DXF 2010 |
| `LINE`, `CIRCLE`, `LWPOLYLINE` | 440 (trasparenza) in più su pochi oggetti | piccolo |

Nessuna differenza dovuta al DWG su `LINE`, `ARC`, `CIRCLE`, `TEXT`,
`INSERT`, `SOLID`, `POINT`, `DIMENSION`, `LAYER`, `LTYPE`, `STYLE`,
`DIMSTYLE`, `VPORT`, `VIEWPORT`, `VISUALSTYLE`, `DIMASSOC`, `GROUP`, `FIELD`.

Lo **scrittore DXF** di ACadSharp, invece, perde molto (si vede nella
colonna «DXF» e nel controllo, non nella lettura): non scrive `VISUALSTYLE`
(1.320 notifiche «Object not implemented»), `DIMASSOC`, `MATERIAL`; omette il
codice 8 quando il layer è `0`, per cui tutte le 100.000 linee di
`dwg-grande` risultano «diverse»; aggiunge codici facoltativi (39, 62, 67,
210–230). Per Tecnigrafo conta poco, perché il port prenderebbe il lettore e
lo scrittore DWG, non lo scrittore DXF.

### 2.3 LibreDWG

**Sconosciuto** solo `ACDBASSOCPERSSUBENTMANAGER`; 97 oggetti decodificati con
bit avanzati (`unknown_bits`): tutti i `TABLESTYLE` (per i quali non sono bit
sconosciuti, § 9.3), gli
`ACAD_EVALUATION_GRAPH` e pochi altri (`ACAD_TABLE`, `MULTILEADER`,
`WIPEOUT`, `ARC_DIMENSION`, testo annotativo). Decodifica `ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE`,
`LARGE_RADIAL_DIMENSION`, il testo annotativo, la cronologia dei solidi e
`ACAD_EVALUATION_GRAPH`, che ACadSharp non ha.

**Differenze dovute al DWG**, dalle più importanti per Tecnigrafo:

| Tipo | Che cosa | Peso |
|---|---|---|
| `LAYER` (19) | 62 = 256 invece del colore del layer (163, 15...) quando il layer ha un colore vero | vero, tipo gestito |
| `MTEXT` (51) | 10–41 due volte e 101 «Embedded Object»: scrive la parte a colonne che AutoCAD omette; in un caso 11/21 (direzione) sbagliati | in parte vero |
| `ATTRIB`, `ATTDEF` (12) | lo stesso per gli attributi su più righe; 72 diverso | in parte vero |
| `DIMSTYLE` (110 su 110) | codici in più e 70 doppio | forma del DXF |
| `VISUALSTYLE` (1.248 su 1.248) | 177 = 2 invece di 3 | vero, tipo non gestito |
| `VPORT`, `VIEWPORT` (76) | 63 = 256 invece di 250 | vero |
| `LTYPE` (6, xref) | 70 = 16 invece di 48 (bit dei riferimenti esterni) | vero |
| `HATCH` (3) | 63 (colore dello sfondo) 256 invece di 95 | vero |
| `WIPEOUT` (3) | un vertice del contorno in meno | vero |
| `TABLESTYLE`, `ACAD_TABLE`, `MULTILEADER` | numeri e grafica proxy diversi | tipi non gestiti |
| `3DSOLID`, `REGION` | GUID (codice 2) in maiuscolo | forma |
| entità dei DWG 2010 | 347 (materiale) in più su tutte | forma |
| `DICTIONARY`, `ACDB*VIEWSTYLE` (2010–2013) | voci e 360 diversi | artefatto del round-trip (§ 2.4) |

### 2.4 Che cosa dicono i dati sui file di AutoCAD

- **`CELLSTYLEMAP` non è nei DWG 2010, 2013 e 2018.** Nessuna delle due
  librerie lo trova nella mappa degli handle dei 52 DWG, mentre c'è in tutti
  i DXF gemelli, con un handle diverso per versione; nei DWG 2000–2007 invece
  c'è (ACadSharp lo segnala come sconosciuto). AutoCAD lo ricava al
  salvataggio del DXF dagli stili di cella che dal 2010 stanno dentro
  `TABLESTYLE`. Lo stesso per `TABLECONTENT` e `TABLEGEOMETRY` della tabella
  di `dwg-non-gestiti`. La #1075 contava `CELLSTYLEMAP` fra i tre oggetti
  sconosciuti di «ogni disegno», contandolo nei DXF: nei DWG gli oggetti
  sconosciuti del disegno vuoto sono due, `ACDBDETAILVIEWSTYLE` e
  `ACDBSECTIONVIEWSTYLE` (e LibreDWG li decodifica tutti e due).
- **I DXF 2010 e 2013 hanno oggetti di «round-trip»** che il DWG non ha con
  quegli handle: 64 dizionari e xrecord in più per file nei 2010, 12–14 nei
  2013
  (`ACAD_ROUNDTRIP_2008_*`, `ACDB_RECOMPOSE_DATA` e simili). Anche il DWG ne
  ha di suoi, con altri handle (gli «oggetti in più» del confronto). È il
  motivo delle 1.341 voci «non nel DWG» e degli esiti diversi del 2010 nella
  [tabella di coerenza](../risultati/lettura/coerenza.md) (handle `67`,
  `MLEADERSTYLE`, sempre «dwg/ok/ok»). Per il confronto con il gemello fa
  testo il 2018; il 2010 e il 2013 vanno confrontati togliendo questi
  oggetti, e per la 0.8.3 vuol dire che **lo stesso disegno in tre versioni
  non dà gli stessi oggetti**: il criterio «lo stesso disegno nelle tre
  versioni dà lo stesso documento» va scritto sugli oggetti del disegno, non
  su tutti gli handle.
- **Coerenza:** a parte questi, ACadSharp dà lo stesso esito nelle tre
  versioni per tutti gli oggetti salvo uno per disegno (fino a 12 in
  `dwg-acis`, per il dato ACIS dei 2010); LibreDWG ne ha di più, quasi tutti
  per il codice 347 in più dei soli 2010.

### 2.5 Limiti del banco

- Il confronto passa da DXF scritti dalle librerie: ciò che una libreria
  legge ma non scrive in DXF (gli sconosciuti di ACadSharp, gli oggetti non
  implementati nel suo `DxfWriter`) non si vede nel confronto; si vede nelle
  colonne «letti / sconosciuti / persi».
- Il controllo DXF→DXF attribuisce alla lettura del DWG ogni differenza che il
  controllo non ha. Se il lettore DXF di una libreria perde un dato che il DWG
  le dà giusto, la differenza resta alla via DXF anche quando la via DWG
  sbaglia in un altro modo lo stesso codice: il genere della differenza è lo
  stesso, il valore no. Gli esempi nei file di dettaglio mostrano i valori.
- «Decodificato» per ACadSharp vuol dire un oggetto di una classe nota; i
  campi che la classe non ha si perdono senza segnale (per esempio il dato
  ACIS dei 2010).

### 2.6 Che cosa ne viene per la 0.8.3 (provvisorio)

Superato dal § 6, che tiene conto anche della scrittura e di AutoCAD.

Le proposte vere arrivano al passo 6, con la scrittura e AutoCAD. Dalla
lettura:

- il **port di ACadSharp** resta una buona base per il lettore: dove decodifica,
  sbaglia poco e in tipi che Tecnigrafo non gestisce (`TABLESTYLE`,
  `ACAD_TABLE`), più i flag di `BLOCK`, il gradiente di `HATCH` e il testo di
  `LEADER`, da correggere nel port;
- **LibreDWG** serve come lista di lavoro per ciò che ACadSharp non conosce
  (`ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE`, `LARGE_RADIAL_DIMENSION`,
  il testo annotativo) e come seconda fonte nei test, ma non come oracolo
  senza filtro: i suoi errori su `LAYER`, `MTEXT`, `VPORT` farebbero fallire
  casi giusti;
- l'**oracolo** della 0.8.3 è il gemello di AutoCAD, con il 2018 come
  riferimento e i 2010 e 2013 senza gli oggetti di round-trip.

## 3. Passo 3: scrittura

Tabelle: [riepilogo per file](../risultati/scrittura/riepilogo.md),
[per tipo](../risultati/scrittura/per-tipo.md),
[messaggi](../risultati/scrittura/messaggi.md); i DWG scritti sono in
[`risultati/scrittura/dwg/`](../risultati/scrittura/dwg/), elencati con gli
SHA-256 in [elenco.md](../risultati/scrittura/elenco.md) ed
[elenco.json](../risultati/scrittura/elenco.json).

### 3.1 Che cosa si è fatto

- Ogni libreria riscrive i 52 DWG 2010–2018 **nella stessa versione** in due
  modi: dal DWG (ACadSharp `DwgReader` + `DwgWriter`, LibreDWG `dwgrewrite`)
  e dal DXF gemello di AutoCAD (ACadSharp `DxfReader` + `DwgWriter`, LibreDWG
  `dxf2dwg --as`). Il secondo è il caso di Tecnigrafo, che tiene il disegno
  come gruppi DXF. Sono 208 DWG, 29 MB.
- Ogni DWG scritto è **riletto dalle due librerie**, e il DXF che ne fanno è
  confrontato per handle con il DXF che la stessa libreria fa dal DWG
  originale. Così il confronto misura ciò che la riscrittura cambia, al netto
  dei difetti di lettura del passo 2. Dal DXF, gli oggetti di round-trip
  (§ 2.4) non contano.
- Rilettura non vuol dire accettazione: due librerie possono rileggere un file
  che AutoCAD vuole recuperare. Il giudice è il passo 4.

### 3.2 In breve

Somme sui 49 DWG senza `dwg-grande`, oggetti del DXF del lettore (gli
oggetti con soli codici in più, pochi, non sono contati fra i diversi):

| Scrittore, fonte | Riletto da ACadSharp: uguali / diversi / persi | Riletto da LibreDWG: uguali / diversi / persi |
|---|---|---|
| ACadSharp, da DWG | 6.020 / 315 / 101 su 6.436 | 7.547 / 2.277 / 346 su 10.188 |
| ACadSharp, da DXF | 5.330 / 523 / 217 | 5.475 / 3.148 / 279 |
| LibreDWG, da DWG | 6.435 / 1 / 0 | 9.540 / 648 / 0 |
| LibreDWG, da DXF | 4.360 / 1.359 / 359 (3 file non convertiti) | 5.774 / 3.017 / 18 |

- **Tutte e due scrivono tutti i file** senza eccezioni né uscite d'errore,
  nelle tre versioni.
- **LibreDWG da DWG** riscrive quasi alla lettera: nel 2013 e nel 2018 le due
  librerie rileggono esattamente ciò che leggevano dall'originale; nel 2010
  manca solo il materiale (347, «Disabling MATERIAL handle»), e i file 2010
  pesano tre o quattro volte l'originale. **Ma `dwg-grande` si rompe**: le
  100.000 linee spariscono per tutti e due i lettori («Invalid entities size»,
  «Too many sections»), in tutte e tre le versioni e da tutte e due le fonti,
  con uscita 0. Conferma l'avviso delle note di LibreDWG sui DWG grandi.
- **ACadSharp da DWG** perde ciò che non conosce, in silenzio (nessuna
  notifica): `ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE`, `DIMASSOC`,
  `ACAD_EVALUATION_GRAPH`, la cronologia dei solidi e il testo annotativo. È
  il D2 della #1075 visto dai dati: un disegno vuoto di AutoCAD perde due
  oggetti a ogni salvataggio (non tre, § 2.4). Cambia anche valori che legge
  bene: `LAYOUT` 11/21, `LAYER` 347/390 (materiale e stile di stampa),
  `DIMSTYLE` 176–178 (colori), `MTEXT` 42/43, i flag 70 di `DIMENSION`,
  `VISUALSTYLE`, `VPORT` 348. `dwg-grande` invece esce intero.
- **Dal DXF** tutte e due perdono di più, perché si aggiungono i limiti del
  loro lettore DXF. ACadSharp: in più `MATERIAL`, `ACDBPLACEHOLDER`, il
  contorno dei `HATCH` (10/20/98), `SEQEND`. LibreDWG: la trasparenza (440)
  di quasi tutte le entità, i flag di `BLOCK` e `BLOCK_RECORD`, `MTEXT`,
  `DIMSTYLE`; e ACadSharp non riesce a convertire in DXF i tre
  `dwg-non-gestiti` scritti da `dxf2dwg` (eccezione «Cannot calculate the
  angle between two vectors»), segno di un oggetto degenere nel file.

### 3.3 Che cosa vuol dire per Tecnigrafo

- Nessuna delle due è uno scrittore pronto. ACadSharp tiene i file grandi ma
  scarta ciò che non conosce, contro il D2; LibreDWG tiene i bit ma rompe i
  file grandi. Un ibrido che scrivesse il contenitore come ACadSharp e
  copiasse i grezzi come LibreDWG avrebbe da tutte e due le parti buone; il
  passo 4 dirà quali file AutoCAD accetta, e quindi da quale parte partire.
- La strada di Tecnigrafo (DXF → DWG) è la più debole in tutte e due: il
  codificatore del port va verificato sui gruppi DXF di Tecnigrafo, non su
  quelli che arrivano da un lettore DXF di terzi. Il confronto utile, nella
  0.8.4, è DWG di AutoCAD → nostro lettore → nostro scrittore → AutoCAD.

## 4. Passo 4: AutoCAD

Esiti della seduta: [`risultati/autocad/esiti.md`](../risultati/autocad/esiti.md)
(criteri, riepilogo, righe di `AUDIT`) ed
[`esiti.json`](../risultati/autocad/esiti.json). Confronti fatti dalla CI nel
passo 5: [DXF di AutoCAD](../risultati/per-tipo/autocad.md),
[struttura dei file](../risultati/per-tipo/struttura.md),
[riferimenti pendenti](../risultati/per-tipo/riferimenti.md).

### 4.1 Che cosa si è fatto

- Claude Code sul PC di lavoro del responsabile ha aperto con `accoreconsole`
  di **AutoCAD LT 2026** i 208 DWG riscritti e i 52 originali 2010–2018 di
  dxf-test-file (SHA-256 controllati), con `AUDIT` senza correggere e
  salvataggio in DXF 2018 a 16 decimali (ricetta in `esiti.md`). La D7 della
  #1075 prevede AutoCAD 2021: questo giro non la sostituisce.
- Superato = aperto, nessun recupero, zero errori di `AUDIT`. La console o apre
  un file o si ferma con `ErrorStatus=53` e non tenta mai il recupero: per i
  95 file non aperti il recupero si è provato dopo, su un campione (§ 4.3).
- Nel passo 5 la CI ha aggiunto tre confronti su ciò che il passo 4 ha
  lasciato:
  - il DXF 2018 che AutoCAD ha salvato da ogni riscritto contro quello che ha
    salvato dal suo originale, per handle (tutti i file aperti tranne
    `dwg-grande`, il cui DXF non è nel repository);
  - le classi e l'intestazione del file di ogni riscritto, come le legge
    LibreDWG (`dwgread -O JSON`), contro l'originale;
  - i riferimenti a handle che non ci sono, nuovi rispetto all'originale.
- Taratura: i 17 originali 2018 (senza `dwg-grande`), gemello contro DXF
  risalvato da AutoCAD LT 2026. Su 3.116 oggetti 113 sono diversi o persi,
  `CELLSTYLEMAP`, `TABLE`, `DICTIONARY` e `XRECORD` che AutoCAD rifà a ogni
  salvataggio, più la cronologia dei solidi di `dwg-acis`: differenze di
  questi tipi nei riscritti non dicono niente da sole.

### 4.2 In breve

| Scrittore, fonte | Aperti | Superati | DXF di AutoCAD: uguali all'originale |
|---|---|---|---|
| Originali di AutoCAD | 52/52 | 52/52 | — |
| ACadSharp da DWG | 49/52 | 46/52 | 6.096 su 8.468 (46 file) |
| ACadSharp da DXF | 0/52 | 0/52 | — |
| LibreDWG da DWG | 49/52 | 48/52 | 9.070 su 9.099 (49 file) |
| LibreDWG da DXF | 15/52 (solo 2018) | 0/52 | 1.971 su 2.739 (15 file) |

- **LibreDWG da DWG è la sola strada che AutoCAD accetta quasi tutta e quasi
  alla lettera.** Fuori da `dwg-grande` e da una quota del 2010, le differenze
  sono la grafica proxy (codice 310) di `ACAD_TABLE`, `MULTILEADER`,
  `ARC_DIMENSION` e `LARGE_RADIAL_DIMENSION`, che AutoCAD rigenera, e una
  lista di inserimenti di `BLOCK_RECORD`.
- **ACadSharp da DWG** si apre quasi sempre, ma AutoCAD vede ciò che il passo
  3 aveva visto: perde `ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE`,
  `DIMASSOC`, la cronologia dei solidi e il testo annotativo, e cambia
  `VISUALSTYLE` (1.074 differenze), `DICTIONARY` (345), `DIMSTYLE` (98, i
  colori 176–178), `LAYOUT` (95), `DICTIONARYVAR` (92) e `DIMENSION` (75, il
  flag 70). `dwg-grande` si apre intero.
- **Dal DXF nessuna delle due dà un file che passa.**

### 4.3 Il secondo giro: varianti e recupero

Dopo il primo giro tre cause erano ipotesi. La CI ha scritto 39 varianti dei
file di ACadSharp che cambiano una cosa sola
([`risultati/esperimenti/`](../risultati/esperimenti/elenco.md)), e Claude
Code le ha aperte con lo stesso script e la stessa postazione del passo 4.
Ha anche provato il **recupero** su sei file che la console non apre, con
AutoCAD LT 2026 avviato da riga di comando con uno script (`_.RECOVER`,
nessun clic). Esiti in
[`risultati/autocad-esperimenti/esiti.md`](../risultati/autocad-esperimenti/esiti.md).

| Variante | 2010 | 2013 | 2018 |
|---|---|---|---|
| `classi-zero`: ACadSharp da DWG, tutte le classi a versione 0 (4 disegni) | 4/4 aperti | 4/4 aperti | 4/4 aperti |
| `dxf-classi-originali`: ACadSharp da DXF, classi con le versioni dell'originale (4 disegni) | 0/4 | 0/4 | 0/4 |
| `dwg-blocchi` di ACadSharp da DWG, senza modifiche (controllo) | no | no | no |
| … senza il `MINSERT` | **sì** | **sì** | **sì** |
| … senza attributi su più righe | no | no | no |
| … senza `ATTRIB` | no | no | no |
| … senza inserimenti annidati | no | no | no |

Tutti i file aperti hanno `AUDIT` completo a 0 errori.

| File che la console non apre | Recuperato | Errori trovati e corretti dal recupero | Che cosa scarta il recupero |
|---|---|---|---|
| ACadSharp da DXF, `dwg-vuoto` 2018 | sì | 13 | il dizionario `ACAD_PLOTSTYLENAME` (handle E, «eUnknownHandle») |
| ACadSharp da DXF, `dwg-vuoto` 2010 | sì | 14 | lo stesso, più uno `VISUALSTYLE` («eDwgObjectImproperlyRead») |
| ACadSharp da DWG, `dwg-blocchi` 2018 | sì | 5 | il `MINSERT` (handle DE, «eDwgObjectImproperlyRead») |
| LibreDWG da DXF, `dwg-vuoto` 2010 | sì | 7 | niente: corregge `UXAREA`, `UXDWG`, `UXLENI`, `UXLENO`, `DIMTXT`, `DIMALTF` |
| LibreDWG da DXF, `dwg-blocchi` 2018 | sì | 11 | due `ATTDEF`, due `INSERT`, tutti gli `ATTRIB` e i `SEQEND` |
| LibreDWG da DWG, `dwg-grande` 2018 | sì | 1 | il record del blocco dello spazio modello; le 100.000 linee restano |

Tutti e sei si recuperano, e dopo il recupero `AUDIT` dà 0 errori: i 95 file
che la console non apre sono **danneggiati ma recuperabili**, almeno in questo
campione.

### 4.4 Cause, file per file

**ACadSharp da DXF, 52 su 52 non aperti.** Le versioni delle classi, che
dopo il primo giro erano l'ipotesi principale, **non sono la causa**: con
tutte le classi a 0 i file da DWG si aprono, e con le versioni giuste i file
da DXF continuano a non aprirsi. La causa è la seconda candidata: il
dizionario degli stili di stampa (`ACAD_PLOTSTYLENAME`, un
`ACDBDICTIONARYWDFLT`) arriva dal DXF con il suo valore predefinito che punta
al segnaposto `ACDBPLACEHOLDER`, che `DxfReader` non legge e `DwgWriter`
quindi non scrive. AutoCAD legge un riferimento a un handle che non esiste
(«eUnknownHandle») e rifiuta il file; il recupero scarta il dizionario e ne
crea uno nuovo. Nel 2010 si aggiunge uno `VISUALSTYLE` scritto male. Il
controllo dei riferimenti pendenti del passo 5 non l'aveva visto, perché
LibreDWG non riesce a leggere quel dizionario e lo lascia fuori dal suo DXF:
è un limite del controllo.

**ACadSharp da DWG, `dwg-blocchi` non aperto in 2010, 2013 e 2018.** Causa
provata: **il `MINSERT`**. Senza di esso il file si apre nelle tre versioni,
senza attributi o senza blocchi annidati no; il recupero scarta proprio il
`MINSERT` («eDwgObjectImproperlyRead»). Nel passo 3 il `MINSERT` non
risultava diverso perché nel DXF è un `INSERT` con righe e colonne, e le due
librerie lo rileggevano uguale: l'errore è nella codifica che solo AutoCAD
controlla. Le differenze di `BLOCK_RECORD` (lista degli inserimenti) e del
flag 70 di `BLOCK`, candidate dopo il primo giro, non bastano a far
rifiutare il file.

**ACadSharp da DWG, `dwg-non-gestiti`: 2 errori di `AUDIT`** in tutte e tre
le versioni, `AcDbLeader(93) annotation id Bad mtext id`. Causa chiara: già
nel passo 2 ACadSharp leggeva il `LEADER` con l'altezza e la larghezza del
testo a 0, e il DXF di AutoCAD del riscritto non ha più il riferimento (340)
all'`MTEXT` dell'annotazione.

**LibreDWG da DXF: nessun 2010 e 2013 aperto, 15 dei 18 2018 aperti.** Le
classi cambiano in tutti i file (`dxf2dwg` dà a tutte la stessa versione), ma
dopo l'esperimento su ACadSharp non sono una causa credibile. I 15 file aperti
hanno 4 errori di `AUDIT` nelle variabili `UXAREA`, `UXDWG`, `UXLENI`, `UXLENO`
a 0, che il DXF non ha e `dxf2dwg` non inventa; `AUDIT` si ferma dopo le
tabelle in 14 file su 15. Il recupero di `dwg-vuoto` 2010 trova solo queste
variabili e `DIMTXT` e `DIMALTF` a 0 nello stile `ISO-25`, e non scarta
niente: **perché la console non apra i 2010 e i 2013 resta aperto**. È
un'ipotesi che lo stile di quota con valori a 0 basti (nei 2018 lo stesso
errore c'è solo in `dwg-versioni-rifiutate`, che si apre), e non vale la pena
inseguirla: è un difetto di `in_dxf.c`, che Tecnigrafo non userebbe. I tre
2018 non aperti:

- `dwg-blocchi`: il recupero scarta due `ATTDEF` («eWrongObjectType»,
  «eUnsupportedFileFormat»), due `INSERT` e tutti gli `ATTRIB`, e trova le
  liste delle entità degli spazi con elementi del tipo sbagliato. Causa
  chiara: `dxf2dwg` codifica male attributi e inserimenti con attributi (nel
  passo 3 perdeva già `ATTRIB`, `SEQEND` e il codice 66 degli `INSERT`);
- `dwg-acis`: non recuperato nel campione. Ipotesi dal passo 3: `dxf2dwg`
  perde i `3DSOLID`, le `REGION` e due oggetti della cronologia dei solidi;
- `dwg-grande`: come da DWG (sotto).

**LibreDWG da DWG, `dwg-grande` non aperto in 2010, 2013 e 2018.** Causa
chiara: la lista delle entità del blocco dello spazio modello. Il recupero non
riesce a leggerne nessun elemento («Failed to read id … of 100000»), scarta
il record del blocco e salva il disegno con tutte le 100.000 linee: gli
oggetti sono scritti bene, la lista che li lega al blocco no («Invalid
entities size 100000» nel passo 3).

**LibreDWG da DWG, `dwg-quote` 2010: 2 errori di `AUDIT`**,
`Dim Block eNotThatKindOfClass`. Causa chiara: nel DXF di AutoCAD
l'`ARC_DIMENSION` punta (codice 2) allo stile `ISO-25` invece che al suo
blocco anonimo `*D7`, e il blocco `*D7` con le sue entità sparisce. Solo nel
2010: già nel passo 2 LibreDWG leggeva l'`ARC_DIMENSION` del 2010 con
differenze, nel 2013 e 2018 no.

Riferimenti pendenti nuovi, oltre al dizionario sopra: solo in `dwg-quote` da
ACadSharp, da DWG e da DXF (28 reattori di quote e geometrie verso i
`DIMASSOC` che ACadSharp scarta; da DWG quei file si aprono senza errori), e
in `dwg-non-gestiti` da LibreDWG dal DXF (3 verso `FIELD`).

### 4.5 Che cosa vuol dire per Tecnigrafo

- La console di AutoCAD rifiuta un file appena legge **un solo oggetto
  sbagliato** (un `MINSERT` codificato male, un riferimento a un handle che
  non esiste) e il recupero lo ripara scartandolo. Il controllo della 0.8.4
  quindi distingue già bene: un file che la console apre senza errori di
  `AUDIT` è sano, uno che non apre ha almeno un oggetto rotto, e il recupero
  dice quale.
- I riferimenti fra oggetti contano più dei campi: AutoCAD sopporta classi a
  versione 0, `LAYER` senza stile di stampa e reattori verso oggetti scartati,
  ma non un riferimento a un handle che non c'è in un oggetto che lo usa
  davvero. Un DWG scritto dai gruppi DXF deve portare con sé gli oggetti
  puntati, compresi quelli che il DXF di AutoCAD scrive e i lettori DXF
  trascurano (`ACDBPLACEHOLDER`).
- Le variabili d'intestazione che esistono solo nel DWG (`UXAREA` e le altre)
  vanno scritte con valori validi anche quando il disegno viene da un DXF:
  altrimenti `AUDIT` le segnala.
- La riscrittura fedele di ciò che si è letto (LibreDWG da DWG) è la sola che
  AutoCAD accetta quasi senza riserve, file grandi a parte: è il comportamento
  che la 0.8.3 chiede ai grezzi (D2).
- Gli esiti valgono per AutoCAD LT 2026. Resta AutoCAD 2021, come vuole la D7.

## 5. Passo 5: tabella per tipo e confronto fra i due impianti

### 5.1 La tabella per tipo

La tabella è in [`risultati/per-tipo/tabella.md`](../risultati/per-tipo/tabella.md)
(con i codici di gruppo che non tornano e le note) e in
[`tabella.json`](../risultati/per-tipo/tabella.json): 72 tipi dei gemelli
2010–2018 più l'intestazione. Per ogni tipo dice chi lo legge bene (passo 2),
chi lo scrive bene da DWG e da DXF (passo 3), che cosa ne vede AutoCAD (passo
4: confronto dei DXF, errori di `AUDIT`, file non aperti), e che cosa ne fa
Tecnigrafo: 22 tipi gestiti, 4 di struttura che lo scheletro del DXF di
Tecnigrafo scrive da sé, 46 da conservare grezzi (D2). Le versioni sono
separate solo dove l'esito cambia. `ELLIPSE` non c'è: è arrivata dopo, con
`dwg-ellissi`, e la tabella vale per i soli file del nucleo (le aggiunte sono
nei §§ 7 e 9).

Sui 22 tipi gestiti, nel 2018:

| Colonna | «Bene» | Dove no |
|---|---|---|
| Legge ACadSharp | 20 | `BLOCK` (flag 70, 7 su 99), `HATCH` (gradiente, 2 su 10) |
| Legge LibreDWG | 13 | `DIMSTYLE`, `VPORT`, `MTEXT` (tutti), `LAYER` (colore vero), `LTYPE`, `ATTDEF`, `ATTRIB`, `DIMENSION`, `HATCH` |
| Scrive ACadSharp da DWG | 7 | `LAYER`, `DIMSTYLE`, `VPORT`, `MTEXT`, `DIMENSION` (tutti o quasi) e pochi `BLOCK_RECORD`, `ARC`, `CIRCLE`, `LINE`, `INSERT`, `SOLID`, `HATCH`, `ATTDEF`, `ATTRIB` |
| Scrive LibreDWG da DWG | 18 | `LINE`, `BLOCK`, `ENDBLK`, `BLOCK_RECORD`: tutti per `dwg-grande` |
| AutoCAD, ACadSharp da DWG | 11 | `DIMENSION`, `DIMSTYLE` (tutti), qualche `LINE`, `ARC`, `CIRCLE` (reattori), un blocco, un `MTEXT`, un `SOLID` |
| AutoCAD, LibreDWG da DWG | 21 | un `BLOCK_RECORD` (lista degli inserimenti) |
| AutoCAD, LibreDWG da DXF | 10 | `BLOCK`, `BLOCK_RECORD`, `DIMENSION`, `HATCH`, `MTEXT`, `VPORT`, `ATTRIB` e altri |

Nel 2010 LibreDWG riscrive tutte le entità senza il materiale (347), e nel
2010 e 2013 le differenze di ACadSharp su `ATTDEF`, `ATTRIB` e `MTEXT` sono i
dizionari d'estensione del round-trip (§ 2.4). Fra i 46 tipi da conservare,
LibreDWG da DWG ne riscrive bene 41 nel 2018 e AutoCAD ne vede bene 40; per
ACadSharp sono 16 e 16: è la D2 vista per tipo.

Dall'intestazione (una riga della tabella): da DWG LibreDWG non cambia nessuna
variabile nel 2010 e 2013 e solo `$ACADMAINTVER` nel 2018; ACadSharp ne
cambia circa 9 per file e ne perde 3 (`$CMATERIAL`, `$INTERFEREOBJVS`,
`$INTERFEREVPVS`).

### 5.2 I due impianti: righe di codice

Conti di [`risultati/codice/righe.md`](../risultati/codice/righe.md), ai
commit di `bench/versions.env` (righe totali / righe di codice):

| Parte | ACadSharp | LibreDWG |
|---|---|---|
| Tipi e intestazione, lettura | 12.236 / 7.614 | 5.247 / 4.451 |
| Tipi e intestazione, scrittura | 10.388 / 6.718 | 4.078 / 3.461 |
| Tipi e intestazione, descrizione comune | 193 / 158 | 17.532 / 15.231 |
| Contenitore, lettura | 2.167 / 1.317 | 3.385 / 2.866 |
| Contenitore, scrittura | 1.782 / 1.290 | 3.900 / 3.317 |
| Contenitore, comune | 632 / 517 | 5.496 / 4.961 |
| Bit, lettura / scrittura / comune | 2.103 / 1.359 · 1.321 / 1.054 · — | — · — · 5.277 / 4.274 |
| Solo versioni prima del 2010 | 2.696 / 2.242 | 9.218 / 7.921 |
| Costruzione del documento (comune col DXF) | 4.345 / 3.477 | — |
| Modello del documento (comune col DXF) | 49.666 / 26.986 | 13.114 / 9.389 |

Come si contano: ACadSharp per file (`IO/DWG/DwgStreamReaders/` e
`DwgStreamWriters/`, `FileHeaders/`, `IO/DwgReader.cs` e `DwgWriter.cs`; i
file `AC12`, `AC15`, `AC21` vanno fra le versioni vecchie); LibreDWG per
funzione dentro `src/decode.c` ed `src/encode.c` (lettura e scrittura degli
oggetti, delle sezioni R2004, delle classi e della mappa degli handle) e per
file altrove (`dwg.spec`, `dwg2.spec`, `header_variables.spec`, i `common_*`
e le macro per i tipi; `bits.c` per i bit; le `.spec` delle sezioni e
`classes.c` per il contenitore). La divisione di `decode.c` ed `encode.c` è
per nome di funzione: `dwg_encode` (righe 3024–5031), che scrive tutto il file
per tutte le versioni, sta nel contenitore. L'elenco dei file e delle
funzioni di ogni parte è in `righe.json`.

Due tipi di esempio:

| Tipo | ACadSharp | LibreDWG |
|---|---|---|
| `LINE` | lettura `DwgObjectReader.cs` 3039–3091 (53 righe); scrittura `DwgObjectWriter.Entities.cs` 1290–1331 (42) | `dwg.spec` 1369–1440 (72), per lettura e scrittura |
| `MTEXT` | lettura `DwgObjectReader.cs` 3886–3892 e 3894–4038 (152); scrittura `DwgObjectWriter.Entities.cs` 1779–1915 (137) | `dwg.spec` 2824–2935 (112) |

### 5.3 Osservazioni

- **Due descrizioni contro una.** In ACadSharp ogni tipo si descrive due
  volte, nel lettore e nello scrittore, con le stesse condizioni di versione
  ripetute; in LibreDWG una volta sola, e le macro di `dec_macros.h` ed
  `enc_macros.h` ne fanno la lettura e la scrittura. Per i tipi le righe
  sono simili (circa 14.300 di codice in ACadSharp fra lettura e scrittura,
  circa 23.100 in LibreDWG compresa la colla), ma LibreDWG descrive molti più
  tipi.
- **I risultati seguono la struttura.** I tipi che ACadSharp legge bene e
  scrive diversi (`LAYOUT` 11/21, `DIMSTYLE` 176–178, `MTEXT` 42/43, il flag
  70 di `DIMENSION`, `VISUALSTYLE`, `LAYER` 347/390) sono differenze fra le
  due descrizioni. LibreDWG, con una descrizione sola, riscrive alla lettera
  ciò che legge, compresi i suoi errori: l'`ARC_DIMENSION` del 2010 letto
  storto nel passo 2 è quello che AutoCAD rifiuta nel passo 4.
- **Ciò che non si conosce.** ACadSharp scarta gli oggetti di classe ignota
  già in lettura (cronologia dei solidi, `ACAD_EVALUATION_GRAPH`) o in
  scrittura (sconosciuti tenuti). LibreDWG ha una via per riscrivere i bit
  di un oggetto non decodificato (`dwg_encode_raw_UNKNOWN_OBJ` ed
  `ENT` in `encode.c`, righe 6493–6549), che è la forma della D2.
- **Contenitore.** Le due parti hanno dimensioni simili (circa 3.100 righe di
  codice in ACadSharp, 11.100 in LibreDWG, che però conta tutte le sezioni
  accessorie). È lì il guasto dei file grandi di LibreDWG (lista delle entità
  del blocco, sezioni); ACadSharp scrive `dwg-grande` senza problemi.
- **Versioni vecchie.** LibreDWG porta 9.200 righe per R2007 e prima; in
  ACadSharp sono 2.700. La 0.8.3 non le chiede (AC1024–AC1032).
- **DXF verso DWG.** In LibreDWG la strada passa da `in_dxf.c` (18.938 righe),
  un lettore DXF a sé, ed è quella che perde di più; in ACadSharp da
  `DxfReader`. In tutte e due il DWG che ne esce non porta le versioni delle
  classi, che però AutoCAD tollera (§ 4.4); ACadSharp vi perde il segnaposto
  dello stile di stampa, ed è quello che fa rifiutare i suoi file.

## 6. Passo 6: risultato

Le decisioni sono del responsabile, nella
[tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075): qui ci
sono le proposte che vengono dai dati dei §§ 2–5. La bozza dell'ADR «DWG:
lettura e scrittura» è in [`bozza-adr-dwg.md`](bozza-adr-dwg.md).

### 6.1 Sintesi

- **Lettura.** Tutte e due leggono tutti i 55 DWG. ACadSharp, dove
  decodifica, è preciso: 20 dei 22 tipi gestiti da Tecnigrafo nel 2018. Però
  non conosce 6 tipi (fra cui `ACDBDETAILVIEWSTYLE` e `ACDBSECTIONVIEWSTYLE`,
  che stanno in ogni disegno) e ne scarta 8 già in lettura (66 oggetti, la
  cronologia dei solidi). LibreDWG decodifica quasi tutto, ma sbaglia 9 dei
  22 tipi gestiti (colore vero dei `LAYER`, `MTEXT`, `DIMSTYLE`, `VPORT`…).
  Nessuna delle due è un oracolo senza filtro; il riferimento è il gemello di
  AutoCAD (§ 2).
- **Il DXF non è il DWG.** Gli oggetti sconosciuti del disegno vuoto sono due,
  non tre: `CELLSTYLEMAP` non c'è nei DWG 2010–2018, e AutoCAD lo ricava da
  `TABLESTYLE` quando salva il DXF; lo stesso per `TABLECONTENT` e
  `TABLEGEOMETRY`. I DXF 2010 e 2013 hanno oggetti di round-trip che il DWG
  non ha (§ 2.4).
- **Scrittura da DWG.** AutoCAD LT 2026 accetta 48 su 52 riscritti di
  LibreDWG, quasi alla lettera (9.070 oggetti uguali su 9.099), e 46 su 52 di
  ACadSharp. ACadSharp però perde ciò che non conosce e cambia campi che legge
  bene. Ognuna ha un guasto grave: LibreDWG rompe il file da 100.000 linee
  (la lista delle entità del blocco), ACadSharp codifica male il `MINSERT` (§§
  3, 4).
- **Scrittura da DXF, il caso di Tecnigrafo:** 0 file superati su 104.
  ACadSharp perde l'`ACDBPLACEHOLDER` puntato dallo stile di stampa, e quel
  solo riferimento mancante fa rifiutare tutti i suoi file; LibreDWG lascia a
  0 le variabili solo-DWG e codifica male gli attributi (§ 4.4).
- **AutoCAD** rifiuta un file per un solo oggetto codificato male o per un
  riferimento a un handle che non c'è, e tollera le versioni delle classi a 0
  e i reattori verso oggetti scartati. Il recupero ha riparato tutti i 6 file
  del campione e ha detto quale oggetto era rotto: il controllo della 0.8.4 è
  netto e dice dove guardare (§ 4.5).
- **Impianti.** Con due descrizioni per tipo (ACadSharp) lettore e scrittore
  divergono, e i dati lo mostrano tipo per tipo; con una (LibreDWG) si
  riscrive ciò che si legge, errori compresi (§ 5.3). Il contenitore di
  ACadSharp regge i file grandi, quello di LibreDWG no.
- **Velocità:** `dwg-grande` si legge in 0,35–0,6 s con LibreDWG, compreso il
  DXF, e in 1,6–2,1 s con ACadSharp, compreso l'avvio di .NET.

### 6.2 Il codec: port di ACadSharp o ibrido

| | Port di ACadSharp (#634) | Port di LibreDWG | Ibrido proposto |
|---|---|---|---|
| Contenitore, bit, classi, mappa degli handle | provati anche sui file grandi | si rompono sui file grandi | da ACadSharp |
| Tipi | due descrizioni (lettore 7.614 righe di codice, scrittore 6.718); divergono | una descrizione (15.231 righe, molti più tipi); legge male 9 tipi gestiti | una descrizione nostra, campi da tutte e due, verificati sui gemelli |
| Oggetti sconosciuti | scartati, in lettura o in scrittura | riscritti come bit | riscritti come bit, e anche gli oggetti non modificati |
| AutoCAD, riscritti da DWG | 46/52 | 48/52 | — |
| Da riprogettare comunque | grezzi (D2), 14 tipi mancanti, `MINSERT`, `LEADER` | file grandi, macro C | l'interfaccia della descrizione |

**Proposta: l'ibrido.** Dettagli nella bozza dell'ADR, punti 2, 3 e 7:

- da ACadSharp si portano il flusso di bit, il contenitore R2004, le classi,
  la mappa degli handle e la cornice degli oggetti. Sono la parte che AutoCAD
  ha accettato in tutte e tre le versioni, file grande compreso;
- i tipi e l'intestazione si scrivono da noi, con una **descrizione unica per
  tipo**: un modello di funzione C++ istanziato per leggere e per scrivere,
  come fanno `dwg.spec` e le macro di LibreDWG, ma senza macro. I campi vengono
  dal lettore di ACadSharp e da `dwg.spec` e `header_variables.spec` di
  LibreDWG, incrociati. Lo scrittore di ACadSharp, che è dove nascono le
  divergenze, non si porta;
- un oggetto non modificato si riscrive con i suoi bit originali, come fa
  LibreDWG con i grezzi. La riscrittura fedele è la strada che AutoCAD ha
  accettato quasi senza riserve.

Ne viene un controllo che la CI può fare già nella 0.8.3: ogni oggetto di un
tipo decodificato, ricodificato dalla descrizione, deve dare gli stessi bit
dell'originale di AutoCAD. Nessuna delle due librerie l'ha misurato così, e il
banco non l'ha provato: è una proposta, non un risultato.

### 6.3 D4: tipi decodificati nella 0.8.3

**Proposta: B, rivista con i dati.** Con la riscrittura dei bit originali,
decodificare un tipo che Tecnigrafo non gestisce non serve al DWG → DWG nella
stessa versione. Serve al DWG → DXF senza perdite (D3), al cambio di versione,
al DXF → DWG e al disegno nuovo in DWG, che deve scrivere ciò che AutoCAD
mette in ogni disegno. Quindi:

| Gruppo | Tipi | Perché |
|---|---|---|
| Gestiti e struttura | i 22 gestiti, più `DICTIONARY`, `LAYOUT`, gli oggetti di controllo delle tabelle e `UCS` | il disegno |
| Disegno vuoto | `XRECORD`, `DICTIONARYVAR`, `ACDBDICTIONARYWDFLT`, `ACDBPLACEHOLDER`, `MATERIAL`, `SCALE`, `VISUALSTYLE`, `MLEADERSTYLE`, `MLINESTYLE`, `TABLESTYLE`, `ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE` | ogni DXF di AutoCAD li ha; senza codificatore un DXF non si salva in DWG (il `ACDBPLACEHOLDER` mancante è ciò che fa rifiutare i file di ACadSharp) |
| Comuni | `POINT`, `MINSERT`, `POLYLINE` e `VERTEX`, `3DFACE`, `XLINE`, `RAY`, `LEADER`, `MULTILEADER`, `MLINE`, `VIEWPORT`, `ARC_DIMENSION`, `LARGE_RADIAL_DIMENSION`, `WIPEOUT` e `WIPEOUTVARIABLES`, `DIMASSOC`, `GROUP`, `SORTENTSTABLE`, `FIELD` e `FIELDLIST`, testo annotativo | la lista B della #1075, più ciò che i dati hanno trovato nei file di prova |
| Grezzi | dati ACIS di `3DSOLID` e `REGION`, cronologia dei solidi (`ACSH_*`), `ACAD_EVALUATION_GRAPH`, `ACDBASSOCPERSSUBENTMANAGER`, `ACDBPERSSUBENTMANAGER`, `ACAD_TABLE`, oggetti delle applicazioni verticali, proxy | formati chiusi, nessuna fonte giusta, o tipi rari |

I **buchi** veri, secondo i dati, non sono quelli che la #1075 si aspettava:
`CELLSTYLEMAP` non è un oggetto del DWG, e i due stili di vista LibreDWG li
decodifica (le differenze del 2010 e 2013 sono il round-trip). Restano:

- `TABLESTYLE`: tutte e due lo leggono male in ogni file, e il DXF ne ricava
  `CELLSTYLEMAP`. È il primo buco, da studiare con le ricette (colmato: i
  bit le librerie li leggono giusti, sbagliano la traduzione nel DXF, § 9.3);
- `ACAD_TABLE`: tutte e due sbagliano; resta grezzo;
- `MLEADERSTYLE`: tutte e due lo riscrivono con 91, 93 e 94 diversi;
- `ACDBASSOCPERSSUBENTMANAGER`: nessuna delle due lo conosce; resta grezzo.

### 6.4 D5: LibreDWG come fonte

**Proposta: A, sì.** Per `ACDBDETAILVIEWSTYLE`, `ACDBSECTIONVIEWSTYLE`,
`LARGE_RADIAL_DIMENSION`, il testo annotativo e la cronologia dei solidi è la
sola fonte libera; il suo `MINSERT` e il suo `LEADER` AutoCAD li accetta,
quelli di ACadSharp no; la sua intestazione esce dalla riscrittura quasi senza
cambiamenti (solo `$ACADMAINTVER` nel 2018). La licenza è GPL-3.0-or-later come Tecnigrafo. Con due limiti:

- come fonte dei campi, non come codice da portare: le sue macro C non si
  traducono riga per riga, e le sue letture sbagliate (`LAYER`, `MTEXT`,
  `VPORT`, `DIMSTYLE`) non si copiano;
- come oracolo, solo per «legge senza errori»: l'uguaglianza non vale,
  perché sbaglia tipi che leggiamo giusti (§ 6.7).

### 6.5 D6: rappresentazione intermedia e formato neutro

**Proposta: A, con i bit originali accanto ai gruppi.** Il DXF ha funzionato
come formato neutro per tutta l'analisi (confronto per handle con ezdxf, §
1), e Tecnigrafo tiene già il disegno come gruppi DXF. Ma il DWG ha campi e
variabili che il DXF non porta: tenendo solo i gruppi, un DWG aperto e salvato
li perderebbe. Per questo il lettore conserva anche i bit originali di ogni
oggetto, da cui vengono gli oggetti non modificati e i campi solo-DWG di quelli
modificati (bozza dell'ADR, punti 4 e 7). Due regole dai dati:

- il confronto di lettura vale sugli oggetti del disegno: il 2018 fa testo, il
  2010 e il 2013 senza gli oggetti di round-trip;
- gli oggetti solo-DXF (`CELLSTYLEMAP`, `TABLECONTENT`, `TABLEGEOMETRY`) e
  quelli di round-trip non diventano oggetti del DWG.

### 6.6 D8: ODA File Converter in CI

**Proposta: A, no.** Il banco non l'ha provato. Non serve per due motivi:

- il giudice della scrittura è AutoCAD, e il suo verdetto è netto (§ 4.5); in
  CI bastano la rilettura nostra, la ricodifica bit per bit e LibreDWG;
- l'accordo d'uso delle applicazioni gratuite di ODA (ODA Community User
  Agreement, settembre 2025) dà una licenza limitata e revocabile anche con 30
  giorni di preavviso, vieta l'uso in time-sharing o come service bureau e le
  copie oltre l'uso previsto. Per una CI pubblica che lo scarica e lo tiene in
  cache non è chiaro, e chiarirlo costa più di quanto rende.

### 6.7 Correzioni alla #1075 e alle schede

- **Tre oggetti persi a ogni salvataggio** (#1075, D2): sono due, perché
  `CELLSTYLEMAP` non è nel DWG.
- **Primi buchi** (#1075, scheda della 0.8.3): `TABLESTYLE` al posto di
  `CELLSTYLEMAP`; i due stili di vista hanno già una fonte (§ 6.3).
- **Criteri della 0.8.3:** «uguale al gemello di AutoCAD e a quello di
  `dwg2dxf`» non si può soddisfare, perché LibreDWG sbaglia 9 tipi gestiti.
  Proposta: uguale al gemello; LibreDWG legge senza errori. Il responsabile
  ha deciso di togliere del tutto l'uguaglianza con LibreDWG (2026-12-02;
  la decisione va scritta nella #1075). «Lo stesso disegno nelle tre versioni dà lo stesso documento»
  vale sugli oggetti del disegno, non sugli oggetti di round-trip.
- **Criteri della 0.8.4:** lo stesso per «LibreDWG lo legge senza errori e
  uguale»: resta «senza errori».
- **Riferimenti a oggetti cancellati** (#1075, D2 e ADR 0018, punto 4): nel
  DWG un riferimento a un handle che non c'è fa rifiutare il file. Proposta:
  negli oggetti decodificati il riferimento si toglie; i bit grezzi restano
  come sono, e il caso va sondato (bozza dell'ADR, punto 9). Tocca la frase
  della D2 «un riferimento a un oggetto cancellato resta».
- **DXF → DWG, tipo senza codificatore** (#1075, «Oggetti non gestiti»):
  l'omissione deve togliere anche le voci che lo puntano, per lo stesso
  motivo.
- **File di prova:** mancavano `POLYLINE` e `VERTEX` (2D e 3D), che sono nella
  lista D4 B: ora c'è `dwg-polilinee`, senza le reti (§ 7); le reti sono
  arrivate con il lotto 2 (§ 9).

### 6.8 Pacchetti dimensionati

Stime in righe di codice C++, con la misura dei pacchetti di Tecnigrafo (al
massimo circa 600 righe e una quindicina di file, un modulo). Vengono dalle
righe di ACadSharp per il contenitore e i bit (§ 5.2) e dai metodi del suo
lettore per i tipi, con la descrizione unica al posto di lettore e scrittore.
Sono ordini di grandezza; le schede le fa il piano. Non contano i pacchetti
fissi di ogni tappa (revisione delle interfacce, icone e voci, manuale, misura
dei pacchetti) né quelli di riferimenti.

**0.8.3 — circa 13.250 righe, 30 pacchetti** (dopo il lotto 2 delle
aggiunte, § 9.5; prima 12.500 e 28).

| Onda | Pacchetto | Modulo | Righe | Fascia |
|---|---|---|---|---|
| 0 | LibreDWG 0.15 nella CI Linux (solo `dwgread` e `dwg2dxf`, CMake, cache; la scheda deve permettere di toccare `.github/`) | CI | 150 | media |
| 0 | Comparatore DXF per handle: tolleranza, oggetti di round-trip, tipi buoni di LibreDWG | verifica | 500 | forte |
| 0 | Casi DWG nel sistema di verifica, gemelli come riferimenti | verifica | 300 | media |
| 1 | Flusso di bit nei due versi, CRC | io | 600 | forte |
| 1 | Contenitore R2004 in lettura (intestazione, mappe, LZ77), limiti e fuzzing | io | 600 | forte |
| 1 | Classi, mappa degli handle, cornice, bit originali di ogni oggetto | io | 500 | forte |
| 1 | Descrizione unica: interfaccia e dati comuni (XDATA, reattori, dizionari d'estensione, colori, trasparenza) | io | 600 | forte |
| 1 | Variabili d'intestazione (due pacchetti) | io | 1.200 | media |
| 2 | Tabelle (`LAYER`, `LTYPE`, `STYLE`, `APPID`, `UCS`, `VIEW`, `VPORT`, controlli) | io | 600 | media |
| 2 | `DIMSTYLE`, `BLOCK_RECORD`, `BLOCK`, `ENDBLK`, ordine delle entità | io | 550 | media |
| 2 | Entità semplici (`LINE`, `ARC`, `CIRCLE`, `POINT`, `SOLID`, `3DFACE`, `XLINE`, `RAY`, `LWPOLYLINE`, `SEQEND`) | io | 450 | media |
| 2 | Testi (`TEXT`, `ATTDEF`, `ATTRIB`, `MTEXT`, anche su più righe) | io | 550 | media |
| 2 | `INSERT`, `MINSERT`, `POLYLINE` e `VERTEX` | io | 450 | media |
| 2 | Quote, tutti i sottotipi, `ARC_DIMENSION`, `LARGE_RADIAL_DIMENSION` | io | 500 | media |
| 2 | `HATCH`, `WIPEOUT`, `WIPEOUTVARIABLES` | io | 450 | media |
| 2 | Oggetti di struttura (`DICTIONARY`, `ACDBDICTIONARYWDFLT`, `ACDBPLACEHOLDER`, `XRECORD`, `DICTIONARYVAR`, `LAYOUT`, `SCALE`, `GROUP`, `SORTENTSTABLE`) | io | 550 | media |
| 2 | `VISUALSTYLE` e `MATERIAL` | io | 500 | media |
| 2 | Stili (`MLEADERSTYLE`, `MLINESTYLE`, i due stili di vista) | io | 400 | media |
| 2 | `TABLESTYLE`: descrizione, codici vecchi e `CELLSTYLEMAP` del DXF, stile di cella `Table` (§ 9.3) | io | 400 | media |
| 2 | `ELLIPSE` e `SPLINE`, con i gruppi che AutoCAD calcola per il DXF: punti di controllo dai dati di adattamento (solid-space `spline_fit`), chiuse nella forma del DXF, codice 70, normale (§ 9.2; la `SPLINE` per l'aggiunta A alla D4, § 9.5) | io | 550 | forte |
| 2 | `LEADER`, `MULTILEADER`, `MLINE` | io | 550 | media |
| 2 | `VIEWPORT`, `FIELD`, `FIELDLIST`, `DIMASSOC`, testo annotativo | io | 450 | media |
| 3 | `readDwg`: dai bit ai gruppi DXF nell'ordine di AutoCAD | io | 500 | forte |
| 3 | `OPEN` di un `.dwg`, versioni rifiutate, rapporto | cmd | 400 | media |
| 3 | Filtro dei file e rapporto | app | 300 | media |
| 3 | `-INSERT` di un DWG come blocco | cmd | 400 | media |
| 3 | DWG negli script | script | 150 | media |
| 3 | DWG nel canale MCP | mcp | 100 | media |
| 3 | Tempo di `dwg-grande` contro l'obiettivo della 1.0; lista di lavoro dei grezzi | documenti | — | media |

Ogni pacchetto di tipi ha nei test la ricodifica bit per bit degli oggetti
dei DWG di prova (§ 6.2).

**0.8.4 — circa 7.700 righe, 20 pacchetti** (dopo il lotto 2, § 9.5; prima
7.400 e 19), in quattro onde con un controllo con AutoCAD alla fine di ognuna
(D7):

| Onda | Pacchetto | Modulo | Righe | Fascia |
|---|---|---|---|---|
| 1 | LZ77 in compressione, CRC e checksum delle pagine | io | 450 | forte |
| 1 | Contenitore R2004 in scrittura (pagine, mappe, intestazione cifrata) | io | 550 | forte |
| 1 | Classi, mappa degli handle e intestazione in scrittura | io | 400 | media |
| 1 | `writeDwg` nella stessa versione, con tutti gli oggetti copiati come bit | io | 400 | forte |
| 1 | Determinismo e sigillo in CI | verifica | 300 | media |
| 2 | Cornice in scrittura e ricodifica dei modificati con i campi solo-DWG dei bit originali | io | 500 | forte |
| 2 | Liste delle entità dei blocchi, proprietari, reattori, `HANDSEED`, oggetti nuovi | io | 500 | forte |
| 2 | Oggetti cancellati: nessun riferimento pendente negli oggetti decodificati | io | 350 | forte |
| 2 | Campi che si calcolano solo in scrittura, per tipo | io | 500 | media |
| 3 | Valori validi dei campi e delle variabili solo-DWG; versioni delle classi | io | 450 | media |
| 3 | Oggetti solo-DXF e di round-trip (`CELLSTYLEMAP` in `TABLESTYLE`, regole del § 9.3) | io | 400 | media |
| 3 | `SPLINE` in scrittura: la forma del DWG 2013 (dati di adattamento o punti di controllo), le chiuse, le spline modificate (§ 9.4, condizione 7; aggiunta A alla D4) | io | 350 | forte |
| 3 | Tipi senza codificatore: avviso e omissione senza riferimenti pendenti | io | 350 | media |
| 3 | Salvataggio in un'altra versione e avviso per i grezzi | io | 400 | media |
| 3 | Disegno nuovo in DWG: oggetti e handle che AutoCAD pretende | io | 450 | forte |
| 4 | `SAVE`, `QSAVE`, `SAVEAS` in DWG, avvisi | cmd | 500 | media |
| 4 | Finestra di salvataggio, impostazione del formato dei disegni nuovi, avvisi | app | 500 | media |
| 4 | DWG nella domanda `roundtrip` e negli script | script | 200 | media |
| 4 | DWG nel canale MCP | mcp | 100 | media |
| 4 | Giro finale con AutoCAD e sigillo | verifica | — | media |

I controlli con AutoCAD per onda: dopo la 1, i DWG di AutoCAD riscritti senza
modifiche; dopo la 2, i DWG modificati dalle ricette; dopo la 3, i DXF di
dxf-test-file salvati in DWG, nelle tre versioni; dopo la 4, il giro finale.

Rispetto alla #1075 (10.000–14.000 righe per tappa) la 0.8.3 resta nella
stima e la 0.8.4 scende, perché i codificatori dei tipi escono dalla 0.8.4:
la descrizione unica li dà con il lettore.

### 6.9 Limiti

- Tutti gli esiti di AutoCAD sono di **AutoCAD LT 2026**; AutoCAD 2021 non è
  stato provato.
- Mancano nei file di prova immagini, OLE e proxy. `POLYLINE` e `VERTEX`
  sono arrivati dopo (§ 7), e poi `ELLIPSE`, `SPLINE`, le reti polifaccia e
  poligonali e le varianti di `TABLESTYLE` (§ 9).
- La ricodifica bit per bit e la copia dei bit degli oggetti non modificati
  sono proposte: il banco non le ha provate. La prova più vicina è LibreDWG da
  DWG, che AutoCAD accetta quasi alla lettera.
- Le righe dei pacchetti sono stime dalle righe delle librerie, non misure.
- ODA File Converter non è stato provato.

## 7. Aggiunte: `dwg-polilinee`

Il gruppo `dwg-polilinee` è arrivato dopo il passo 6, perché nei file di prova
mancavano `POLYLINE` e `VERTEX`, che la D4 mette fra i tipi da decodificare.
Il banco lo prova con le **aggiunte**: i passi 2 e 3 con `bench/run.py` così
com'è, ma con un loro commit di dxf-test-file
([`bench/additions/versions.env`](../bench/additions/versions.env)) e una loro
firma. Il nucleo e i DWG controllati da AutoCAD nel passo 4 restano come sono.
Risultati in [`risultati/aggiunte/`](../risultati/aggiunte/): lettura
([riepilogo](../risultati/aggiunte/lettura/riepilogo.md),
[per tipo](../risultati/aggiunte/lettura/per-tipo.md)) e scrittura
([riepilogo](../risultati/aggiunte/scrittura/riepilogo.md),
[per tipo](../risultati/aggiunte/scrittura/per-tipo.md)); i DWG riscritti sono
in `risultati/aggiunte/scrittura/dwg/`.

### 7.1 Il gruppo

Dieci `POLYLINE` con 146 `VERTEX` per versione, fatte con AutoCAD LT 2026: 2D
aperta con larghezze e archi, chiusa con elevazione e spessore, con
estrusione −1, a curva adattata, a spline quadratica e cubica, con la
generazione continua del tipo di linea; 3D aperta, chiusa e a spline cubica.
Mancano le reti polifaccia e poligonali (`PFACE` e `3DMESH`), che LT non ha:
il responsabile ha deciso di farne a meno. Manca anche la 3D a spline
quadratica, che già nel file di AutoCAD LT non passa `AUDIT`.

### 7.2 Lettura

- **ACadSharp** legge giuste tutte le 30 `POLYLINE` e i 438 `VERTEX` delle tre
  versioni. Le sole differenze sono codici in più (le larghezze 40 e 41 a 0,
  che AutoCAD non scrive).
- **LibreDWG** li decodifica tutti, ma sbaglia la 3D a spline (`11F`) nelle tre
  versioni: 70 = 8 invece di 12 e 75 = 2 invece di 6, cioè perde il flag della
  spline e il suo tipo. Dal DXF lo stesso oggetto lo scrive giusto: l'errore
  è nella lettura del DWG.

### 7.3 Scrittura

| Scrittore, fonte | `POLYLINE` | `VERTEX` | Che cosa cambia |
|---|---|---|---|
| LibreDWG, da DWG | 30/30 uguali | 438/438 uguali | niente (`SEQEND`: il materiale 347 nel 2010) |
| ACadSharp, da DWG | 30/30 per ACadSharp; 27 per LibreDWG | 423/438 | la 2D chiusa (`9F`): i 5 vertici perdono la Z (30, l'elevazione 7,35 diventa 0); LibreDWG rilegge anche il colore 32 come 0 |
| ACadSharp, da DXF | come da DWG | 132/438 | in più, le larghezze 40 e 41 di 102 vertici |
| LibreDWG, da DXF | 27/30 per LibreDWG | 132/438 | le larghezze 40 e 41 di 102 vertici |

Le larghezze dei vertici si perdono dal DXF con tutte e due le librerie, che
le leggono dal DWG: è un difetto dei loro lettori DXF, che a Tecnigrafo non
interessa. Il guasto della Z della 2D chiusa è invece un altro caso di lettore
e scrittore di ACadSharp che divergono: il lettore la legge, lo scrittore la
perde.

### 7.4 Che cosa vuol dire per la 0.8.3

- `POLYLINE` e `VERTEX` hanno una fonte giusta: il lettore di ACadSharp. Da
  LibreDWG non va preso il flag della spline delle polilinee 3D.
- Il caso della 2D chiusa con elevazione va nei test della ricodifica bit per
  bit (§ 6.2): è il tipo di errore che quel controllo deve trovare.
- Le reti polifaccia e poligonali restano senza file di prova; il loro
  codice va comunque nella descrizione di `POLYLINE` e `VERTEX`, con la sola
  fonte delle due librerie, finché un file fatto con AutoCAD 2021 non le
  controlla (arrivato poi, `dwg-polilinee-reti`, § 9).
- I DWG riscritti di questo gruppo non sono stati aperti con AutoCAD.

## 8. DXF → DWG con il segnaposto

Dopo il passo 6 si è provato se il segnaposto fosse davvero l'unica causa che
fa rifiutare i DXF → DWG di ACadSharp (§ 4.4). Il banco ha una parte apposta,
`bench/dxfdwg/`, con la sua firma; ogni variante si scrive una volta sola. La
variante `segnaposto` prende il DXF gemello di ogni disegno, ridà al dizionario
`ACAD_PLOTSTYLENAME` i segnaposto e il valore predefinito del DWG originale,
con gli stessi nomi e handle, e lo scrive in DWG: 48 file, senza `dwg-blocchi`
(il `MINSERT`) e `dwg-versioni-rifiutate` ([elenco](../risultati/dxf-dwg/elenco.md)).
La seduta con AutoCAD LT 2026 (voce 1 di [`da-fare.md`](da-fare.md)) li ha
aperti insieme ai 12 DWG riscritti di `dwg-polilinee`; esiti in
[`risultati/autocad-dxf-dwg/`](../risultati/autocad-dxf-dwg/esiti.md).

### 8.1 Esiti

| DWG | Console | Recupero |
|---|---|---|
| segnaposto 2010 (16) | 0 aperti | 15 recuperati; `dwg-non-gestiti`: AutoCAD si blocca |
| segnaposto 2013 e 2018 (32) | 30 aperti, tutti con `AUDIT` 18 errori; non si apre `dwg-non-gestiti` | `dwg-non-gestiti`: 2018 recuperato, 2013 si blocca |
| polilinee riscritte da DWG (6) | 6 superati | — |
| polilinee da DXF, ACadSharp (3) | 0 aperti | 3 recuperati |
| polilinee da DXF, LibreDWG (3) | 2018 aperto, `AUDIT` fermo sull'intestazione | 2010 e 2013 recuperati |

Prima, gli stessi DXF → DWG di ACadSharp non si aprivano mai (§ 4.2).

### 8.2 Che cosa dicono

- **Il segnaposto era la causa principale, non l'unica.** Senza di lui nessun
  file si apriva; con lui si aprono 30 file su 32 nel 2013 e nel 2018. Ma
  nessuno passa: `AUDIT` trova 18 errori in ognuno, e il log ne mostra solo
  due, `AcDbTableStyle(65) was not repaired`, uno per *Pass*: è la
  `TABLESTYLE` `Standard`.
- **Nel 2010 è il `VISUALSTYLE`.** In ogni file recuperato del 2010 AutoCAD
  scarta lo stile di visualizzazione `Dim` (handle 34,
  «`eDwgObjectImproperlyRead`»), ne toglie la voce dal dizionario
  `ACAD_VISUALSTYLE` (handle 29) e ripara la `TABLESTYLE` `Standard` (handle
  65). Da DWG lo stesso `VISUALSTYLE` del
  2010 ACadSharp lo scrive bene (§ 4.2): il difetto è nei valori che il suo
  lettore DXF gli dà. Il § 4.4 l'aveva già visto in `dwg-vuoto`.
- **La `TABLESTYLE` scritta dal DXF è sbagliata in tutte le versioni**, mentre
  da DWG ACadSharp la scrive bene. Nel DXF gli stili di cella stanno nel
  `CELLSTYLEMAP` (§ 2.4): il buco di `TABLESTYLE` (§ 6.3) è anche sulla
  strada del DXF → DWG, non solo su quella della lettura.
- **Gli altri errori del recupero.** `AcDbDimStyleTableRecord "ISO-25" Not in
  Table` (polilinee 2013 e 2018): uno stile di quota che non è nella sua
  tabella. `dwg-acis` 2010: AutoCAD non ricostruisce i `REGION` e i `3DSOLID`
  dai dati ACIS («`eCannotRestoreFromAcisFile`»). `dwg-non-gestiti` 2018: la
  `ACAD_TABLE` è del tipo sbagliato («`eWrongObjectType`»); nel 2010 e 2013
  AutoCAD si blocca sullo stesso file.
- **LibreDWG da DXF** (polilinee): le variabili `UX*` a 0, `DIMTXT` e
  `DIMALTF` a 0, lo stile di quota fuori dalla tabella e un'applicazione
  registrata sbagliata. Conferma il § 4.4.
- **Le polilinee riscritte da DWG passano tutte e sei**, anche quella di
  ACadSharp che perde la Z dei vertici della 2D chiusa (§ 7.3). AutoCAD accetta
  un valore sbagliato se è codificato bene: un errore così lo trova solo il
  confronto con l'originale, come la ricodifica bit per bit del § 6.2.

### 8.3 Che cosa vuol dire per la 0.8.4

Un DXF salvato in DWG, per essere accettato, deve avere almeno:

- nessun riferimento a un handle che non c'è (bozza dell'ADR, punto 9);
- la `TABLESTYLE` ricostruita dagli stili di cella del `CELLSTYLEMAP`, e il
  `VISUALSTYLE` codificato bene anche nel 2010 (punto 8);
- variabili d'intestazione valide, comprese quelle delle quote (punto 8);
- ogni record di tabella dentro la sua tabella;
- i tipi grezzi senza codificatore (ACIS, `ACAD_TABLE`) omessi, con la regola
  dei riferimenti (punti 9 e 10).

Se la lista basta lo dirà la variante `stili`: il segnaposto come prima, e in
più le voci di `ACAD_TABLESTYLE` e `ACAD_VISUALSTYLE` copiate dagli oggetti
letti dal DWG originale, con gli stessi nomi e handle. Sono altri 48 file
(voce 3 di [`da-fare.md`](da-fare.md)). Se si aprono e `AUDIT` dà 0, nei
disegni comuni non c'è altro. I file che restano fuori (`dwg-acis`,
`dwg-non-gestiti`) dicono che cosa fare dei grezzi.

### 8.4 Con gli stili

La variante `stili` (voce 3 di [`da-fare.md`](da-fare.md), esiti in
[`risultati/autocad-dxf-dwg-stili/`](../risultati/autocad-dxf-dwg-stili/esiti.md)):

| Versione | Aperti | Superati | Non aperti |
|---|---|---|---|
| 2010 | 14/16 | 14 | `dwg-acis`, `dwg-non-gestiti` |
| 2013 | 15/16 | 15 | `dwg-non-gestiti` |
| 2018 | 15/16 | 15 | `dwg-non-gestiti` |

- **Per i disegni comuni la lista del § 8.3 basta.** Con il segnaposto, la
  `TABLESTYLE` e i `VISUALSTYLE` scritti dai dati del DWG, 44 file su 48 si
  aprono con `AUDIT` 0, anche nel 2010. Gli altri errori del § 8.2 (lo stile
  di quota fuori dalla tabella) in questi file non compaiono.
- **`dwg-acis-2010`:** il recupero scarta i 3 `REGION` e gli 8 `3DSOLID`
  («`eCannotRestoreFromAcisFile`») e rimette `ISO-25` nella tabella. Nel 2013 e
  nel 2018 gli stessi solidi passano.
- **`dwg-non-gestiti`: AutoCAD calcola, non aspetta.** La diagnosi (in fondo
  agli esiti) non ha visto nessuna finestra di dialogo. AutoCAD resta su un
  core al 100% e sale a 7–8 GB di memoria, finché lo script lo ferma dopo 900
  s. Non si comporta sempre allo stesso modo: lo stesso file a volte si
  recupera. L'originale di AutoCAD invece si recupera sempre. Quando il 2018
  si recupera, fra i 5 errori c'è la `ACAD_TABLE` scartata.

Che cosa lo blocca non si vede ancora. Lo diranno due varianti, scritte solo
per i disegni che hanno quei tipi
([elenco](../risultati/dxf-dwg/elenco.md)):

- **`senza-grezzi`**: come `stili`, senza le entità che Tecnigrafo lascerebbe
  grezze e ometterebbe dal DXF (`ACAD_TABLE`, `3DSOLID`, `REGION`, `BODY`),
  tolte anche dai gruppi e dagli ordini di disegno. Sono `dwg-acis` e
  `dwg-non-gestiti`, nelle tre versioni. Se passano, la regola dei punti 9 e
  10 della bozza dell'ADR funziona;
- **`senza-annotazioni`**: in più, senza `LEADER`, `MULTILEADER`, `MLINE` e
  `WIPEOUT`. Serve solo per `dwg-non-gestiti`, se `senza-grezzi` si blocca
  ancora.

### 8.5 Senza i grezzi

Le due varianti `senza-grezzi` e `senza-annotazioni` (voce 4 di
[`da-fare.md`](da-fare.md), esiti in
[`risultati/autocad-dxf-dwg-grezzi/`](../risultati/autocad-dxf-dwg-grezzi/esiti.md)):

| DWG | 2010 | 2013 | 2018 |
|---|---|---|---|
| `senza-grezzi/dwg-acis` | superato | superato | superato |
| `senza-grezzi/dwg-non-gestiti` | aperto, `AUDIT` 2 | aperto, `AUDIT` 2 | aperto, `AUDIT` 2 |
| `senza-annotazioni/dwg-non-gestiti` | superato | superato | superato |

- **I solidi ACIS omessi:** `dwg-acis` passa in tutte e tre le versioni.
- **La `ACAD_TABLE` era ciò che bloccava AutoCAD.** Senza di lei
  `dwg-non-gestiti` si apre subito in tutte e tre le versioni, mentre con lei
  la console non lo apriva e il recupero girava a vuoto fino a 8 GB di
  memoria (§ 8.4). Una `ACAD_TABLE` scritta male non fa solo rifiutare il file:
  blocca AutoCAD.
- **L'ultimo errore è del `LEADER`.** I 2 errori di `AUDIT` sono lo stesso:
  `AcDbLeader(93) annotation id Bad mtext id`, nelle tre versioni. È il guasto
  di ACadSharp che perde il riferimento all'annotazione `MTEXT`, già visto da
  DWG (§ 4.4). `MULTILEADER`, `MLINE` e `WIPEOUT`, che in questa variante ci
  sono, non danno errori. Senza il `LEADER` (variante `senza-annotazioni`) il
  file passa.
- I tre `dwg-acis` di `senza-annotazioni` hanno lo stesso contenuto di quelli
  di `senza-grezzi`, ma non gli stessi byte (13 o 14 byte diversi): ACadSharp
  non scrive due volte gli stessi byte. Non si sono aperti.

### 8.6 Che cosa ne viene

Il DXF → DWG, che all'inizio non riusciva su nessun file (0 su 104), con
ACadSharp passa su tutti i 48 disegni provati, purché:

1. nessun riferimento punti a un handle che non c'è: il segnaposto dello
   stile di stampa (§ 8.2);
2. la `TABLESTYLE` sia scritta dai suoi dati veri, cioè dagli stili di cella
   che il DXF tiene nel `CELLSTYLEMAP` (§ 8.4);
3. i `VISUALSTYLE` siano codificati bene, il 2010 compreso (§ 8.4);
4. i tipi grezzi senza codificatore, `ACAD_TABLE` e i solidi ACIS, siano
   omessi insieme ai loro riferimenti (§ 8.5);
5. il `LEADER` tenga il riferimento giusto alla sua annotazione (§ 8.5).

Sono i punti 8, 9 e 10 della [bozza dell'ADR](bozza-adr-dwg.md), e la
descrizione unica dei tipi del § 6.2: nessuno chiede altro. Per la 0.8.4 vuol
dire che il rischio più grosso, il DXF → DWG, ha una lista chiusa di
condizioni, verificata con AutoCAD LT 2026 sui file di prova. Restano da
provare l'intestazione scritta da un DXF che non ha le variabili solo-DWG (la
prova è partita dai valori che ACadSharp ricava) e il disegno nato da zero.

## 9. Aggiunte, lotto 2: ellissi, spline, reti e `TABLESTYLE`

Il secondo lotto delle aggiunte ([`bench/batches/2.env`](../bench/batches/2.env),
dxf-test-file a `7cd064d`) porta i gruppi arrivati dopo `dwg-polilinee`:
`dwg-ellissi`, `dwg-spline`, `dwg-polilinee-reti` e i 12 casi
`dwg-stile-tabella-*` (la base in 2010, 2013 e 2018 e 11 varianti solo in
2018, 14 file). Le fonti:

- lettura e scrittura della CI in [`risultati/aggiunte-2/`](../risultati/aggiunte-2/)
  (PR #15): [lettura per tipo](../risultati/aggiunte-2/lettura/per-tipo.md),
  [scrittura per tipo](../risultati/aggiunte-2/scrittura/per-tipo.md);
- la seduta con AutoCAD LT 2026 della voce 5 di [`da-fare.md`](da-fare.md) in
  [`risultati/autocad-aggiunte-2/`](../risultati/autocad-aggiunte-2/esiti.md)
  (PR #16): 115 DWG, con il recupero dei 32 che la console non apre;
- il **metodo dei buchi**, una parte nuova del banco
  ([`bench/holes/`](../bench/holes/), risultati in
  [`risultati/buchi/`](../risultati/buchi/)): un lettore del contenitore e
  dei flussi di bit in Python, senza le librerie, che legge i bit di ogni
  `TABLESTYLE` e li confronta fra la base e le varianti e con il DXF gemello
  ([`tablestyle.md`](../risultati/buchi/tablestyle.md)). Con lo stesso
  lettore guarda che cosa i due scrittori cambiano nei DWG riscritti, e
  confronta i DXF che AutoCAD ha salvato dai riscritti con quelli degli
  originali ([`autocad-lotto-2.md`](../risultati/buchi/autocad-lotto-2.md)).
  Non scrive DWG, quindi non tocca niente di ciò che AutoCAD ha aperto.

### 9.1 I gruppi

- **`dwg-ellissi`**: 17 `ELLIPSE` per versione, piene e archi, fra cui due
  specchiate (estrusione 0,0,−1), una disegnata in un UCS girato (normale −Z),
  un arco a quota 6,85, un'ellisse esplosa da un blocco scalato in modo non
  uniforme e un arco dentro un blocco inserito con scala 1,35 e rotazione.
- **`dwg-spline`**: 17 `SPLINE` per versione. Cinque fatte a mano con
  AutoCAD 2021 (nodi *Square root* e *Uniform*, vertici di controllo di grado
  1, chiusa per vertici di controllo, chiusa per punti di passaggio con nodi
  *Chord*), le altre dalla ricetta: per punti di passaggio con il comando
  vecchio (nodi *Chord*, tangenti, tolleranza 0,65, chiusa), per vertici di
  grado 2, 3, 5 e 10, periodica, razionali aperta e chiusa, l'offset di
  un'ellisse.
- **`dwg-polilinee-reti`**: 2 `PFACE` (con un lato invisibile e una faccia con
  il suo colore) e 4 `3DMESH` (aperta, chiusa in M, chiusa in N, levigate
  cubica, quadratica e Bézier), 316 `VERTEX` per versione, fatte con AutoCAD
  2021 perché LT non le crea. Chiude il vuoto del § 7.1.
- **`dwg-stile-tabella-*`**: lo stile `PROVA` (8D), copia di `Standard` (65),
  e una variante per parametro (voce 2 di [`da-fare.md`](da-fare.md)).

### 9.2 Lettura

**Ellissi: tutte e due giuste.** Le 51 `ELLIPSE` di `dwg-ellissi` (17 per
versione) e le 3 di `dwg-spline` le legge senza differenze ACadSharp, e
LibreDWG con il solo materiale 347 in più nei 2010 (forma, § 2.3): le
specchiate, quella in UCS con normale −Z, la quota Z, quella esplosa e quella
dentro il blocco scalato, con il suo `INSERT`. `ELLIPSE` non ha buchi.

**Spline: il DWG non è il DXF, e cambia forma fra il 2010 e il 2013.** I DXF
gemelli sono uguali nelle tre versioni (stessi punti di controllo, stessi
nodi, stessi codici 70), ma il DWG no. Le due librerie, che leggono il file in
modo indipendente e senza bit avanzati, dicono le stesse cose:

| Spline | Nel DWG 2010 | Nel DWG 2013 e 2018 | Nel DXF di AutoCAD (tutte le versioni) |
|---|---|---|---|
| per punti di passaggio, comando vecchio (4) | i soli punti di passaggio | i soli punti di passaggio | punti di controllo e di passaggio |
| per punti di passaggio *Square root*, *Uniform*, chiusa *Chord* (3) | i punti di controllo, più un XDATA `ACAD_SPLINE_DATA` | i soli punti di passaggio | i soli punti di controllo |
| chiusa per vertici di controllo (1) | 8 punti di controllo, 12 nodi | 5 punti di controllo, 6 nodi | 8 punti di controllo, 12 nodi |
| per vertici, razionali, periodica, offset (9) | punti di controllo | punti di controllo | punti di controllo |

Quindi i punti di controllo che il DXF scrive per le sette spline per punti di
passaggio del 2013 e del 2018 (e per le quattro del comando vecchio anche nel
2010) **AutoCAD li calcola**: nel DWG non ci sono. ACadSharp non li scrive
affatto (scrive i punti di passaggio, codici 11–13, che il gemello non ha);
LibreDWG li ricava da sé, e per le tre fatte a mano (*Square root*,
*Uniform*, chiusa) li sbaglia. La spline chiusa per vertici, nel 2013 e nel
2018, il DWG la tiene in forma compatta (i 5 vertici dati, periodica) e il DXF la
scrive in un'altra forma, con 8 punti di controllo e 12 nodi, che è quella che
il DWG 2010 tiene già: la coppia 2010/2013 è il caso di prova della
conversione. In più:

- il codice 70 porta bit che il DWG tiene altrove: 1024 per il metodo per
  punti di passaggio, 32, 64 e 128 per i nodi *Chord*, *Square root* e
  *Uniform*, 2048 per la chiusa del comando nuovo, 8 per la spline piana. Nel
  2010 l'informazione sta nell'XDATA `ACAD_SPLINE_DATA` (con le sue applicazioni registrate, che il
  DXF 2010 non ha: ACadSharp conta 5 `APPID` invece di 3), dal 2013 in campi
  dell'oggetto. ACadSharp perde tutti questi bit, compreso l'8; LibreDWG ne
  sbaglia alcuni;
- la normale (210–230) delle spline piane, che il DXF scrive e il DWG non
  porta, ACadSharp non la scrive.

Per Tecnigrafo il calcolo c'è già: `spline_fit.hpp` di solid-space (ADR 0023
di solid-space, richiesta #326) costruisce le spline per punti di passaggio
«come AutoCAD» per i tre tipi di nodi, aperte e chiuse, e con tolleranza zero
riproduce i punti di controllo dei DXF di AutoCAD entro 2^-44 della grandezza.
Con una tolleranza il metodo è nostro (D3 del piano della 0.8.2), quindi la
spline con tolleranza 0,65 non tornerà con il gemello.

**Reti: ACadSharp giusto, LibreDWG no.** ACadSharp legge senza differenze le
18 `POLYLINE`, i 948 `VERTEX` e i 18 `SEQEND` delle tre versioni, lato
invisibile e colore della faccia compresi. LibreDWG legge le due `PFACE`
giuste, ma nelle quattro `3DMESH` mette 66 (entità che seguono) a 0 e dà ai
vertici la sottoclasse delle reti polifaccia (`AcDbPolyFaceMeshVertex` invece
di `AcDbPolygonMeshVertex`, tutti i 299 vertici delle reti di ogni versione).

**`TABLESTYLE`: tutte e due leggono bene i bit, sbagliano il DXF.** Le due
librerie hanno la stessa disposizione dei campi (§ 9.3), che legge ogni bit di
tutte le 28 `TABLESTYLE` dei 14 file. LibreDWG le segna lo stesso come
decodificate con bit avanzati (§ 2.3), ma il banco, con la disposizione del suo
`dwg2.spec`, non ne trova: qui quel conto non indica un buco. Le loro
differenze dal gemello (in ogni file, § 2.2 e § 2.3) stanno nella traduzione
verso il DXF:

- ACadSharp non ricava dagli stili di cella i margini 40 e 41 (scrive 0,06, il
  suo valore predefinito), né la direzione 70 (persa nella variante
  `direzione-su`); mette il tipo di dato anche nel codice 91 (le unità, che
  valgono 0), e scambia i bordi fra i codici (in `bordi-esterni` il bordo
  destro compare anche in 275 e 65, in `bordi-interni` l'interno verticale
  invisibile finisce in 289);
- LibreDWG scrive dentro `TABLESTYLE` i codici nuovi che AutoCAD mette solo in
  `CELLSTYLEMAP`, e ricava la direzione dal campo sbagliato (gli *override* 91
  invece del 92, `dwg2.spec`, righe 1082–1085).

**Coerenza fra le versioni.** Fuori dalle spline, ogni oggetto del lotto ha
in ACadSharp lo stesso esito nelle tre versioni (salvo l'`MLEADERSTYLE` 67 del
2010, § 2.4); le differenze di LibreDWG sono il materiale 347 dei 2010 e i
dizionari di round-trip. Le `TABLESTYLE` hanno gli stessi campi nel 2010, nel
2013 e nel 2018 (manca solo il bit dei dati del *data store*, che c'è dal
2013).

### 9.3 `TABLESTYLE` con il metodo dei buchi

Il banco legge i bit di ogni `TABLESTYLE` con la disposizione su cui
ACadSharp (`DwgObjectReader.cs`, righe 5579–5661, e
`DwgObjectReader.Objects.cs`, righe 601–771) e LibreDWG (`dwg2.spec`, righe
228–296 e 1048–1119) concordano, e confronta campo per campo la base con ogni
variante ([`tablestyle.md`](../risultati/buchi/tablestyle.md)).

**La disposizione spiega tutto l'oggetto.** In tutte le 28 `TABLESTYLE`
(`PROVA` e `Standard` di 14 file, tre versioni) restano 0 bit non letti nel
flusso dei dati e in quello dei testi; nel flusso degli handle restano solo i
bit di riempimento. L'oggetto, dopo l'intestazione comune, è:

1. un byte e la descrizione (3), due interi e un handle: il byte vale sempre
   0, gli interi 0 e 101, l'handle è nullo;
2. lo stile di cella `Table` (id 4), che il DXF non scrive;
3. il numero degli stili, poi `_TITLE`, `_HEADER`, `_DATA` e quelli nuovi
   (dal 101), ognuno con i campi dello stile di cella: tipo, *override*,
   unione (92), riempimento (colore), disposizione, formato del contenuto
   (tipo di dato, formato, rotazione, scala, allineamento, colore, stile e
   altezza del testo), margini, sei bordi (lato, tipo, colore, spessore, tipo
   di linea, visibilità, spaziatura della doppia linea), id, classe e nome.

**Dove sta ogni parametro.** Ogni variante cambia solo i campi che deve, e
nessun altro bit:

| Variante | Campi cambiati nel DWG | Codici del DXF |
|---|---|---|
| `allineamento` | allineamento del contenuto di `_DATA` (2 → 9) | 170 della riga dei dati; 94 in `CELLSTYLEMAP` |
| `bordi-esterni` | colore e spessore dei bordi 1, 4, 8, 32 di `_DATA` | 274, 276, 277, 279 e 64, 66, 67, 69 |
| `bordi-interni` | visibilità dei bordi 2 e 16 di `_DATA` | 285, 288 (visibile = 1 − invisibile) |
| `cella` | uno stile nuovo, id 101, con tutti i suoi valori | un quarto stile in `CELLSTYLEMAP` |
| `direzione-su` | bit 0x10000 dell'unione (92) dello stile `Table` | 70 |
| `formato` | tipo di dato (512 → 2) e formato di `_DATA` | 90 e 1 della riga dei dati |
| `margini` | i quattro margini di tutti e quattro gli stili | 40 = orizzontale e destro, 41 = verticale e basso |
| `riempimento` | colore di riempimento di `_DATA` (nessuno → ACI 141) | 63 e 283 = 1 |
| `testo-dati` | colore, stile e altezza del testo di `_DATA` | 62, 7, 140 della riga dei dati |
| `senza-titolo`, `senza-intestazione` | **niente** | 280, 281 |

**La traduzione nel DXF torna con il gemello.** Dai campi decodificati il
banco ricava i codici vecchi di `TABLESTYLE` (89 per stile) e l'intero oggetto
`CELLSTYLEMAP` (316 codici, 421 con lo stile nuovo), e li confronta codice
per codice con il DXF di AutoCAD: **tutti uguali in tutti i 28 oggetti**,
salvo 280 e 281 delle due varianti di sopra. Le regole, ora scritte nel banco
(`bench/holes/tablestyle.py`): le righe dei dati, del titolo e
dell'intestazione vengono dagli stili con id 3, 1 e 2; i bordi vanno nei
codici nell'ordine dei lati 1, 2, 4, 8, 16, 32; i colori si traducono dal
metodo del colore (0xC0 = 256, 0xC1 = 0, 0xC3 = indice ACI, 0xC8 = nessun
colore, che `CELLSTYLEMAP` scrive 257 e la riga 63 = 7 con 283 = 0);
`CELLSTYLEMAP` è la copia degli stili, salvo `Table`.

**Che cosa resta da capire.**

- **Titolo e intestazione soppressi non esistono nel DWG.** Le due varianti
  hanno bit identici alla base, e il DXF che AutoCAD ha salvato riaprendo i
  loro DWG originali (voce 5) ha 280 = 0 e 281 = 0. Il valore che la ricetta
  ha messo con i codici vecchi viveva solo nella sessione: AutoCAD stesso lo
  perde. Nel DWG non c'è niente da leggere né da scrivere.
- **I quattro campi senza nome** (0, 0, 101, handle nullo) sono costanti in
  tutti gli oggetti, anche dopo lo stile nuovo con id 101, e non hanno codice
  DXF: da DXF si scrivono così.
- **Lo stile `Table`** il DXF non lo porta: dai dati è sempre lo stesso, salvo
  i margini (40, 41) e la direzione (70). Da DXF si ricostruisce da quei tre
  codici e dai valori costanti.
- **Rami mai esercitati:** colori con nome o di un album (testi nel flusso dei
  testi), colori veri (metodo 0xC2) e i loro codici DXF, doppia linea, tipi di
  disposizione e di unità diversi, *override* diversi da 0 (anche
  `CELLA-PROVA` ha tutti gli *override* a 0), rotazione e scala.

**Altre varianti? No, non servono.** I bit sono spiegati tutti, e ciò che la
lettura e la riscrittura bit per bit chiedono c'è. I rami mai esercitati usano
la codifica del colore comune a tutti i tipi, e il rischio che resta è nella
sola traduzione DXF di un colore vero o con nome: perderlo non fa rifiutare il
file. Una variante a mano con AutoCAD 2021 (riempimento a colore vero, testo a
colore d'album, bordo doppio con tipo di linea) chiuderebbe anche quello; si
può chiedere quando si scrive il pacchetto di `TABLESTYLE`, se chi lo scrive
la vuole. Per questo non è in [`da-fare.md`](da-fare.md).

### 9.4 Scrittura e AutoCAD

| Scrittore, fonte | Aperti | Superati | Che cosa resta nel DXF di AutoCAD |
|---|---|---|---|
| Originali | 23/23 | 23/23 | — |
| ACadSharp, da DWG | 23/23 | 23/23 | `TABLESTYLE` cambiate (37 su 37), un colore di faccia perso |
| LibreDWG, da DWG | 23/23 | 23/23 | uguale all'originale |
| ACadSharp, da DXF | 0/23 | 0/23 | recuperati tutti, con oggetti scartati |
| LibreDWG, da DXF | 14/23 (2018 tranne `dwg-spline`) | 0/23 | recuperati gli altri 9, con entità perse |

**Da DWG, tutto superato.** Le due librerie riscrivono ellissi, spline, reti e
stili di tabella in file che AutoCAD apre con `AUDIT` a zero, in tutte e tre
le versioni. Ma il confronto dei DXF di AutoCAD
([`autocad-lotto-2.md`](../risultati/buchi/autocad-lotto-2.md)) dice che
superato non vuol dire uguale:

- **LibreDWG** dà a AutoCAD esattamente gli oggetti dell'originale, in tutti
  i 23 file;
- **ACadSharp** cambia, oltre a ciò che il § 4.2 conosce (`VISUALSTYLE`,
  `DIMSTYLE`, `LAYOUT`, `MLEADERSTYLE`), **tutte le `TABLESTYLE`**: AutoCAD ci
  legge il riempimento acceso e nero (63, 283 = 1, 421 = 0). Il banco ne vede
  la causa nei bit ([`tablestyle.md`](../risultati/buchi/tablestyle.md),
  «Riscritti»): lo scrittore scrive «nessun colore» (0xC8) come colore vero
  nero (0xC2000000), «per blocco» (0xC1) come ACI 0 (che AutoCAD legge ancora
  come per blocco), e il 101 dei campi senza nome come 0. E perde il colore 47
  della faccia di una `PFACE` (`VERTEX` 9D, nelle tre versioni), che il suo
  lettore legge giusto: un altro caso di lettore e scrittore che divergono,
  come la Z del § 7.3. Ellissi, spline e vertici delle reti escono uguali.

**Da DXF, no.** ACadSharp non apre nessun file, per le cause già note del § 8
(il segnaposto dello stile di stampa, lo `VISUALSTYLE` del 2010, la
`TABLESTYLE` riparata in tutti i file). I bit dicono che cosa scrive in
`TABLESTYLE`: sei stili di cella vuoti, con tipo, margini e bordi a zero.
LibreDWG scrive una `TABLESTYLE` senza nessuno stile di cella: AutoCAD la
accetta, ma ci mette i suoi valori (il DXF di AutoCAD cambia in tutti i codici
della riga); i suoi file non passano per le variabili `UX*` e `DIMTXT`/`DIMALTF`
del § 4.4.

**Entità perse nel recupero** (tutti i 32 file recuperati, `AUDIT` 0 dopo):

- **le due `PFACE`**, scartate in tutti i file da DXF di ACadSharp e nei 2010
  e 2013 di LibreDWG («`eWrongObjectType`»: la lista delle entità dello spazio
  punta a oggetti del tipo sbagliato); LibreDWG perde anche le tre `3DMESH`
  levigate («could not be repaired. It will be Erased.»);
- **spline di LibreDWG**: la chiusa per punti di passaggio («`eWrongObjectType`»),
  le due razionali e, nel 2013 e nel 2018, le quattro per punti di passaggio
  del comando vecchio («`eGeneralModelingFailure`»): AutoCAD ricostruisce la
  spline quando legge il file, e la scarta se i dati non tornano;
- come nel § 4.3, il dizionario degli stili di stampa (ACadSharp) e lo
  `VISUALSTYLE` 34 dei 2010.

**Che cosa aggiunge al § 8.** Le cinque condizioni del § 8.6 restano, e il
lotto ne aggiunge tre:

6. le `PFACE` con i loro vertici e le facce scritte con i tipi giusti (da DXF
   ACadSharp le sbaglia, da DWG no);
7. le spline coerenti: nodi, pesi e dati di adattamento che AutoCAD riesce a
   ricostruire, altrimenti il recupero le scarta. Il nostro DXF di una spline
   per punti di passaggio porta i punti di controllo; quale forma vuole il DWG
   2013 quando mancano i punti di passaggio (le tre fatte a mano) va provato
   con AutoCAD nella 0.8.4;
8. `AUDIT` a zero non basta: il controllo della D7 deve confrontare il DXF di
   AutoCAD con il nostro, come dice già la bozza dell'ADR (punto 16). Senza,
   le `TABLESTYLE` nere di ACadSharp sarebbero passate.

### 9.5 Che cosa cambia per la 0.8.3 e la 0.8.4

- **`ELLIPSE`**: nessun buco, la fonte è il lettore di ACadSharp.
- **`SPLINE`**: il lettore deve fare ciò che fa AutoCAD quando scrive il DXF.
  Dai dati di adattamento del 2013 e del 2018 ricava i punti di controllo con
  `spline_fit` di solid-space, converte le chiuse per vertici nella forma del
  DXF (da ricavare sulla coppia 2010/2013 dello stesso file), ricostruisce i
  bit del codice 70 (dai campi del 2013, dall'XDATA `ACAD_SPLINE_DATA` del 2010)
  e la normale delle spline piane. Il confronto con il gemello, per i punti
  calcolati, va fatto con la fascia delle spline di solid-space, non con 1e-9;
  quella con tolleranza resta un'eccezione dichiarata. Da LibreDWG non va
  preso il calcolo dei punti di controllo. È un pacchetto nuovo, che nel § 6.8
  mancava perché non c'erano i file di prova.
- **`POLYLINE` e `VERTEX`**: anche le reti hanno una fonte giusta, il lettore
  di ACadSharp; da LibreDWG non vanno presi 66 e la sottoclasse dei vertici
  delle `3DMESH`. Il colore della faccia va nei test della ricodifica bit per
  bit, insieme alla Z del § 7.3.
- **`TABLESTYLE`**: il buco è colmato. La lettura e la ricodifica bit per bit
  hanno la disposizione intera; il DXF richiede la traduzione verificata nel
  § 9.3 (codici vecchi e `CELLSTYLEMAP`), e la scrittura da DXF il suo inverso,
  con lo stile `Table` ricostruito. Non è più un pacchetto «forte»: diventa un
  pacchetto a sé, con le regole del banco come riferimento.
- **Scrittura (0.8.4)**: le condizioni 6, 7 e 8 del § 9.4. La 7 è il rischio
  nuovo: una spline modificata il cui DXF non ha i punti di passaggio non può
  prendere i dati di adattamento dai bit originali, che non sarebbero più veri.

**Pacchetti** (§ 6.8, corretti dove i dati lo chiedono):

- 0.8.3: lo «Stili» da 600 righe, forte, si divide in «Stili (`MLEADERSTYLE`,
  `MLINESTYLE`, i due stili di vista)», 400, media, e «`TABLESTYLE`», 400,
  media; si aggiunge «`ELLIPSE` e `SPLINE`», 550, forte. **Da 12.500 a circa
  13.250 righe, da 28 a 30 pacchetti.**
- 0.8.4: «Oggetti solo-DXF e di round-trip» scende da 450 a 400 righe e da
  forte a media, perché le regole di `CELLSTYLEMAP` sono note; si aggiunge
  «`SPLINE` in scrittura», 350, forte. **Da 7.400 a circa 7.700 righe, da 19
  a 20 pacchetti.**

**Bozza dell'ADR** ([`bozza-adr-dwg.md`](bozza-adr-dwg.md)), corretta dove i
dati lo chiedono:

- contesto: il fatto 5 dice anche che il DXF porta valori che AutoCAD calcola
  (spline) e ne omette altri che il DWG ha;
- punto 4: i valori che AutoCAD calcola per il DXF si calcolano nella
  descrizione, e i punti di controllo con solid-space;
- punto 7: un campo solo-DWG che dipende dalla geometria non si prende dai bit
  originali di un oggetto modificato;
- punto 8: lo stile `Table` e i codici 280 e 281 di `TABLESTYLE`;
- punto 16 e rischi: `AUDIT` a zero non basta; la spline con tolleranza.

**Decisioni D4, D5, D6 e D8.** D5, D6 e D8 restano come sono. La D5 dice già
di non copiare le letture sbagliate di LibreDWG, e le spline, le reti e la
traduzione di `TABLESTYLE` ne sono altri esempi. La D6 regge: il DXF resta il
formato dei gruppi, e i bit originali servono proprio per i campi che il DXF
non porta; che alcuni gruppi si debbano calcolare è una regola della
descrizione, nell'ADR. La D8 non è toccata. La D4 ha `ELLIPSE` fra i 22
gestiti, `POLYLINE` e `VERTEX` fra i comuni e `TABLESTYLE` fra gli oggetti
del disegno vuoto, ma **non nomina `SPLINE`**: i 22 gestiti sono quelli di
Tecnigrafo al momento dell'analisi (`bench/analysis/run.py`), e la `SPLINE`
Tecnigrafo l'ha avuta con la 0.8.2, chiusa dopo. Letta alla lettera, la D4
lascerebbe la `SPLINE` grezza. La proposta qui sotto il responsabile l'ha
decisa con l'opzione A il 2026-12-13
([commento nella #1075](https://github.com/Matleyx78/tecnigrafo/issues/1075#issuecomment-7680118775)).

> **Proposta per la D4: `SPLINE` fra i tipi gestiti.**
>
> - **A (proposta):** `SPLINE` entra fra i gestiti decodificati nella 0.8.3,
>   con i gruppi che AutoCAD calcola per il DXF (§ 9.5). *Effetto pratico:* un
>   DWG aperto in Tecnigrafo mostra le spline come entità modificabili; il
>   pacchetto «`ELLIPSE` e `SPLINE`» (550 righe, forte) e «`SPLINE` in
>   scrittura» (350, forte) sono già contati nel § 6.8.
> - **B:** `SPLINE` resta grezza nella 0.8.3 e si decodifica dopo, come
>   completamento. *Effetto pratico:* 900 righe in meno fra 0.8.3 e 0.8.4, ma
>   le spline di un DWG non compaiono nel disegno (D3: avviso e omissione
>   salvando in DXF o `.cadx`), contro lo scopo delle 0.8.x di lasciare
>   AutoCAD.
> - **C:** si decodificano solo le spline per vertici di controllo (che il DWG
>   tiene come il DXF); quelle per punti di passaggio del 2013 e del 2018
>   restano grezze. *Effetto pratico:* niente calcolo dei punti di controllo
>   nella 0.8.3, ma un disegno a metà, e in AutoCAD le spline del comando
>   `SPLINE` sono quasi tutte per punti di passaggio.
>
> Riga pronta (A): «**Decisione del responsabile — D4, aggiunta: A.** La
> `SPLINE`, gestita da Tecnigrafo dalla 0.8.2, entra fra i tipi gestiti
> decodificati nella 0.8.3, con i gruppi che AutoCAD calcola per il DXF: punti
> di controllo dai dati di adattamento con `spline_fit` di solid-space, spline
> chiuse nella forma del DXF, codice 70 e normale (analisi della #1082, § 9.5).»

Resta anche una scelta per il piano della 0.8.3, non una decisione nuova: se
nel documento una spline fatta a mano per punti di passaggio porti anche i
punti di passaggio (più fedele al DWG, ma diversa dal DXF di AutoCAD) o solo
i punti di controllo (come il gemello).

### 9.6 Limiti

- Tutti gli esiti di AutoCAD sono di AutoCAD LT 2026; AutoCAD 2021 non è stato
  provato.
- Che nel DWG delle spline per punti di passaggio non ci siano i punti di
  controllo lo dicono le due librerie, d'accordo fra loro e senza bit
  avanzati; il banco non ha un lettore suo delle spline.
- Il confronto dei DXF di AutoCAD dei riscritti c'è solo per questo lotto; per
  il nucleo c'è quello del passo 5 (§ 4.2).
- I file del lotto non hanno immagini, OLE né proxy.
