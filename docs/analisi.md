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
  e 2007). Mancano ancora `dwg-ellissi` e `dwg-spline`, che arrivano dopo la
  0.8.2.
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
  repository con un commit sul ramo e rifà il banco solo quando cambia la
  firma del codice del banco.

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
bit avanzati (`unknown_bits`): tutti i `TABLESTYLE`, gli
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
