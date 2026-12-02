# Passo 4: seduta con AutoCAD

Istruzioni per la seduta con AutoCAD della
[tecnigrafo#1082](https://github.com/Matleyx78/tecnigrafo/issues/1082). La fa
Claude Code sul PC del responsabile, in `C:\TecnigrafoBuild`, con la skill
`file-di-prova-autocad`. Lo script (`Test-DwgWithAutoCad.ps1`, gemello di
`New-TestFile.ps1`, che servirà anche alla 0.8.4) e le ricette `.scr` restano
sul PC: nel repository vanno solo gli esiti ripuliti, in `risultati/autocad/`.

## Che cosa si apre

1. **I 208 DWG riscritti** di `risultati/scrittura/dwg/`, elencati in
   [`risultati/scrittura/elenco.json`](../risultati/scrittura/elenco.json)
   (percorso, scrittore, fonte, disegno, versione, byte, SHA-256): due
   scrittori (ACadSharp, LibreDWG) × due fonti (`da-dwg`, `da-dxf`) × 52
   disegni (17 in 2010, 2013 e 2018, più `dwg-versioni-rifiutate` in 2018).
2. **I 52 DWG originali** di AutoCAD da cui vengono, in `dwg/` di
   dxf-test-file al commit `6946ece` (quelli in 2010, 2013 e 2018), con lo
   stesso procedimento. Sono il controllo dello script (devono uscire senza
   recupero e con zero errori) e danno il DXF 2018 di riferimento con cui si
   confronteranno i DXF dei riscritti.

Le copie si prendono dal ramo `passo-3-scrittura` di `Matleyx78/dwg-analisi`
(o da `main`, se nel frattempo è unito). Prima di aprire un file lo script
controlla lo SHA-256 contro `elenco.json`: se non torna, il file non si apre
e l'esito lo dice. I file si aprono dalla loro cartella, così l'xref di
`dwg-xref` trova i `dwg-xref-parte` riscritti dalla stessa libreria accanto a
sé.

## Postazione

Quella di casa: AutoCAD 2021 completo, utente Windows `tecnigrafo`, modello
`acadiso-Tecnigrafo.dwt` come sempre (#1075, D7: il controllo si fa con
AutoCAD 2021). Se si usa AutoCAD LT 2026 del PC di lavoro, l'esito lo scrive e
i DXF passano dalla pulizia del nome di login come i file di prova.

## Prima le due sonde

Prima del giro completo, due file a mano per tarare lo script sul log di
`accoreconsole`:

- un originale pulito, per esempio `dwg-vuoto-2018.dwg`: com'è il log di
  un'apertura senza problemi e di `AUDIT` con zero errori;
- `risultati/scrittura/dwg/libredwg/da-dwg/dwg-grande-2018.dwg`, che le due
  librerie rileggono senza le 100.000 linee: come si vede nel log un DWG
  danneggiato (richiesta di recupero, «not valid», arresto, attesa di una
  risposta). Lo script deve riconoscere questi casi dal log, con un tempo
  massimo per file (per esempio 10 minuti), e non restare appeso a una
  domanda.

Le parole che lo script cerca nel log vanno scritte nell'esito (campo
`criteri`), così si sa come è stato deciso «recupero sì o no».

## Che cosa fa lo script per ogni file

1. Controlla lo SHA-256.
2. Apre il DWG con `accoreconsole` (`/i` sul file, `/s` sulla ricetta).
3. `AUDIT` **senza correggere** (`_.AUDIT` `_N`) e ne tiene il riepilogo
   (errori trovati) e le righe degli errori.
4. Salva in **DXF 2018** con 16 decimali (`_.SAVEAS` `_DXF` `_V` `_2018`
   `16`), senza correggere niente prima. Per `dwg-grande` (12 riscritti e
   3 originali) il DXF non va nel repository (15 MB l'uno): basta l'esito.
5. Ripulisce il log e il DXF come fa `New-TestFile.ps1`: `$LASTSAVEDBY`
   vuoto, stampanti a `none_device`, percorsi di `C:\TecnigrafoBuild`
   sostituiti con `<build>`, nessun nome, utente o indirizzo (controllo con
   `dwgscan.py` o la stessa ricerca sul testo del DXF).

## Che cosa si controlla

Per ogni file, nell'esito:

| Campo | Che cosa |
|---|---|
| `file` | il percorso dentro `risultati/` (o `dxf-test-file:dwg/...` per gli originali) |
| `sha256` | quello controllato |
| `prodotto` | AutoCAD 2021 o LT 2026, con la versione del core |
| `aperto` | sì / no |
| `recupero` | sì / no: AutoCAD ha chiesto o fatto il recupero |
| `audit_errori` | il numero di errori di `AUDIT`; `null` se non si è arrivati ad `AUDIT` |
| `audit_righe` | le righe degli errori, ripulite |
| `dxf` | il percorso del DXF 2018 nel repository, o `null` |
| `secondi` | durata |
| `note` | xref non trovati, domande inattese, arresti, altro |

Superato, come per la 0.8.4 (#1075, D7): aperto, nessun recupero, zero errori
di `AUDIT`. Il confronto dei DXF («DXF uguale o no») **non** si fa sul PC:
lo fa la CI di questo repository, per handle e con la tolleranza dell'ADR
0018, fra il DXF 2018 di ogni riscritto e quello del suo originale, nel
passo 5.

## Dove vanno gli esiti

Su un ramo `passo-4-autocad` nato da `passo-3-scrittura`, con una pull
request verso `passo-3-scrittura` (il merge lo fa il responsabile):

```
risultati/autocad/
  esiti.json                         un oggetto per file, i campi qui sopra
  esiti.md                           la stessa tabella, leggibile
  dxf/originali/<disegno>-<versione>.dxf
  dxf/<scrittore>/da-<fonte>/<disegno>-<versione>.dxf
  log/originali/<disegno>-<versione>.txt
  log/<scrittore>/da-<fonte>/<disegno>-<versione>.txt
```

I commit come `Matleyx78` con l'indirizzo noreply, codice e messaggi in
inglese, `esiti.md` in italiano (AGENTS.md). La CI del ramo resta verde senza
rifare il banco, perché gli esiti non cambiano la firma.

Dopo la seduta si riprende nella chat del repository per i passi 5 e 6.
