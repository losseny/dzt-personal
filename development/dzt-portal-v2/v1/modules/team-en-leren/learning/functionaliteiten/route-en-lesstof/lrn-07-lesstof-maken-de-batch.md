# LRN-07 Lesstof maken: de batch per persoon

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor één persoon krijgen de komende werkdagen de volgende sessies van zijn route. Per sessie schrijft het model de leertekst met kernles, bronnen, reflectievragen, toepassing, herhaalvragen en vijf vragen; de code keurt alles voor het opslaan. Een stuk dat niet door de keuring komt, wordt overgeslagen en de volgende batch probeert het opnieuw.
- **Stand in v1:** aan, zonder eigen flag. Gestart met de opdrachtregel (`npm run learning -- batch <e-mail> [aantal]`, `scripts/learning.mjs:78-87`) of door de weekronde voor wie `per_week` heeft (LRN-08). Het model loopt via de AI-route (`learning/stof.mjs:202-213`) `[gecontroleerd]`.
- **Wie:** de batch schrijft als de eigenaar (RLS `batch` op `learning.stuk`: alleen de eigenaar voegt toe, `migraties/961-learning.sql:165`; `learning/stof.mjs:375`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `lerenBatch` (`learning/stof.mjs:374-425`), `maakStuk` (`learning/stof.mjs:219-238`), `stofPrompt` (`learning/stof.mjs:158-200`), `pakStuk` (`learning/stof.mjs:28-49`), `keurStuk` (`learning/stof.mjs:107-135`), `keurLinks` (`learning/stof.mjs:138-139`), `volgordeHerstellen` (`learning/stof.mjs:320-331`).
- **Regels:**
  - Hooguit drie pogingen: twee met WebSearch (de onderzoeker van het Kantoor), de derde zonder internet met alleen de vaste Milestone-bronnen (`learning/stof.mjs:219-229`). Een afgekeurde poging krijgt de reden mee, bij een getal zonder bron ook de zin (`learning/stof.mjs:191-193`, `learning/stof.mjs:231`).
  - Keuring in code: kernles één tot drie zinnen; tekst 600 tot 2400 woorden (opdracht 250 tot 1500); Nederlands; één tot vier bronnen op de allowlist, bij een sessie met `ms` minstens één van Milestone; twee of drie reflectievragen; een toepassing die DZT of het testsysteem noemt; één tot drie herhaalvragen; vijf open vragen; geen link, wachtwoord of klantnaam; geen getal zonder bron; geen citaat van vijftien woorden of meer; geen betaalmuur (`learning/stof.mjs:17`, `learning/stof.mjs:93-135`).
  - De links moeten op de allowlist staan (ook na een omleiding), in de zoekresultaten voorkomen, HTTP 200 geven en geen betaalmuur tonen (`leren/motor.mjs:85-101`).
  - Een zoekvraag mag nooit een klant, DZT of een naam uit het team noemen; de namen staan hard in de code (`learning/stof.mjs:208`; namen niet overgenomen).
  - Wat naar het model gaat: het DZT-profiel met de werkwijze, de route, de sessie en de titels van eerdere sessies; nooit iets van de stagiair (`learning/stof.mjs:7-8`, `learning/stof.mjs:158-200`).
  - Dagen: werkdagen vanaf de start, vanaf morgen als het al middag is; zonder `per_week` hooguit `max` (standaard 5) dagen in het venster van `komendeWerkdagen` (`learning/stof.mjs:381-385`, `leren/motor.mjs:19`).
  - Stopt bij een modelfout waarna niets meer lukt (`STOP`) of na evenveel mislukte sessies als dagen (`learning/stof.mjs:411-421`, `leren/motor.mjs:106`).
  - Na een batch zet `volgordeHerstellen` de ongelezen stukken op de volgorde van de route; alleen de dag verandert (`learning/stof.mjs:320-331`, `learning/stof.mjs:423`).
  - Eén stuk per persoon per dag en per sessie (`UNIQUE (gebruiker_id, onderdeel)`, `UNIQUE (gebruiker_id, dag)`, `migraties/961-learning.sql:61-62`); `ON CONFLICT DO NOTHING` bij het opslaan (`learning/stof.mjs:391-393`).
- **Gegevens:** leest `learning.profiel`, `learning.stuk`, `klant` (namen); schrijft `learning.stuk`.
- **Toets:** `learning/toets.mjs:298` (de batch met een nepmodel), `learning/toets.mjs:316` (overslaan), `learning/toets.mjs:321` (volgorde herstellen); de keuring `learning/toets.mjs:84-171`.
- **Zekerheid:** `[gecontroleerd]`. Hoe vaak de batch in productie draait en hoeveel stukken afvallen, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lerenBatch`, `maakStuk`, `stofPrompt` | `learning/stof.mjs:374`, `learning/stof.mjs:219`, `learning/stof.mjs:158` |
| `keurStuk`, `keurVragen`, `getalZonderBron`, `keurLinks` | `learning/stof.mjs:107`, `learning/stof.mjs:93`, `learning/stof.mjs:85`, `learning/stof.mjs:138` |
| `echtOnderzoek`, `echtModel`, `zoekVerboden` | `learning/stof.mjs:202`, `learning/stof.mjs:210`, `learning/stof.mjs:208` |
| `volgordeHerstellen`, `routePlek` | `learning/stof.mjs:320`, `learning/stof.mjs:314` |
| CLI `batch` en `voorbeeld` | `scripts/learning.mjs:78`, `scripts/learning.mjs:115` |
