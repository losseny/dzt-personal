# INK-22 Verkoopfacturen naar Exact

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Deze functionaliteit staat in een bestand van Inkoop maar gaat over verkoopfacturen; zie ook [Facturen](../../facturen/facturen.md).

- **Wat:** een uitgegeven portaalfactuur of creditnota gaat vanzelf naar het verkoopadres van Exact, met de bewaarde PDF, zodra hij in
  Gmail als verstuurd gezien is of op betaald is gezet. Een Harvest-factuur die in het portaal op betaald gaat, krijgt een rij maar
  gaat niet weg (geen PDF).
- **Stand in v1:** met `instelling` `verkoop_exact`.`aan` niet waar krijgt elke rij de stand `schaduw` (`inkoop/exact.mjs:207`,
  `inkoop/exact.mjs:214`). Aan zetten kan alleen met het commando (INK-21).
- **Wie:** geen gebruiker; de taak `inkoop-exact`.
- **Schermen:** geen eigen scherm; de stand `factuur_exact.stand` toont het overzicht Facturen (module Facturen).
- **Routes, functie of taak:** `verkoopRonde` (`inkoop/exact.mjs:193-227`), `verkoopMail` (`inkoop/exact.mjs:187-192`); in de taak
  `inkoop-exact` (`server.mjs:1980-1981`).
- **Regels:**
  - Claimen is de rij maken: één rij per factuur in `factuur_exact`, ooit (`inkoop/exact.mjs:194-199`,
    `migraties/1315-verkoop-exact.sql:6`).
  - Een factuur komt mee als hij `uitgegeven` is met een PDF en (a) een mail `verstuurd` heeft vanaf `VERKOOP_VANAF` (`2026-11-27`) of
    (b) `betaald_gezet` heeft vanaf `BETAALD_VANAF` (`2026-12-04`) en langer dan `WACHT_MS` geleden; hooguit 20 per ronde
    (`inkoop/exact.mjs:179-180`, `inkoop/exact.mjs:195-199`).
  - Of de factuur na `WACHT_MS` nog betaald is, volgt uit `betaald_op IS NOT NULL` in dezelfde query (`inkoop/exact.mjs:198`).
  - Harvest: een rij in `harvest_exact` voor een Harvest-factuur met `portaal_betaald_gezet` vanaf `BETAALD_VANAF`; met de schakelaar
    aan `mislukt` met `geen_pdf`, anders `schaduw` (`inkoop/exact.mjs:200-210`).
  - Geen adres of geen relay: `mislukt` (`inkoop/exact.mjs:215`).
  - De mail: onderwerp "Verkoopfactuur" of "Creditnota" met nummer, klant en project; bijlage `<nummer>.pdf` uit `factuur.pdf`
    (`inkoop/exact.mjs:187-192`, `inkoop/exact.mjs:217-219`).
  - Geaccepteerd: `overdracht_status` van `niet` naar `overgedragen` (`inkoop/exact.mjs:222-223`). Elke fout is `onbekend`
    (`inkoop/exact.mjs:224`).
- **Gegevens:** leest `factuur`, `factuur_mail`, `klant`, `project`, `harvest_factuur`, `instelling`; schrijft `factuur_exact`,
  `harvest_exact`, `factuur`.
- **Toets:** `inkoop/toets.mjs:517-568`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verkoopRonde` | `inkoop/exact.mjs:193` |
| `verkoopInstelling`, `verkoopMail` | `inkoop/exact.mjs:183-192` |
| `VERKOOP_VANAF`, `BETAALD_VANAF` | `inkoop/exact.mjs:179-180` |
