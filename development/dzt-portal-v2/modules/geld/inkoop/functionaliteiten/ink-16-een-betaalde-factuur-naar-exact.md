# INK-16 Een betaalde factuur naar Exact

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een inkoopfactuur die op Betaald gaat (knop of label weg) wordt gepland. Een ronde stuurt hem 15 seconden later, als hij
  dan nog op Betaald staat, via de Workspace-relay naar het vaste inkoopadres van Exact: de factuur-PDF vers uit Gmail en een vaste
  tekst met leverancier, factuurnummer en project. Daarna verhuist het gesprek in Gmail naar `Administratie/- Doorgestuurd (en betaald)`.
- **Stand in v1:** met `instelling` `inkoop_exact`.`aan` niet waar krijgt elke geplande rij de stand `schaduw` en gaat er niets weg
  (`inkoop/exact.mjs:81`). Beginwaarde: geen rij in `instelling`, dus uit (`inkoop/exact.mjs:29-30`).
- **Wie:** geen gebruiker; de taak `inkoop-exact`. Gepland door INK-12 en INK-03.
- **Schermen:** de Exact-stand als tag per rij in Geld › Inkoop (`sales/schermen.js:1635-1636`, `sales/schermen.js:1739`) en in het vak
  Inkoop op de projectpagina (INK-19).
- **Routes, functie of taak:** `planExact` (`inkoop/exact.mjs:34-39`), `vervalExact` (`inkoop/exact.mjs:41`), `exactRonde`
  (`inkoop/exact.mjs:67-106`), `exactMail` (`inkoop/exact.mjs:44-50`), `kies` (`inkoop/exact.mjs:52-61`); taak `inkoop-exact`
  (`server.mjs:1972-1975`).
- **Regels:**
  - Plannen alleen voor een rij op Betaald, niet in de schaduw, betaalwijze niet `geen_factuur`, zonder een poging die gepland, bezig,
    geaccepteerd of onbekend is (`inkoop/exact.mjs:36-38`). De unieke index laat er per factuur hooguit één zo'n poging toe
    (`migraties/1314-inkoop-exact.sql:20`). Mislukt, schaduw of vervallen mag opnieuw bij een volgende Betaald.
  - De ronde neemt hooguit 20 geplande rijen die ouder zijn dan `WACHT_MS` (15 000 ms) (`inkoop/exact.mjs:24`,
    `inkoop/exact.mjs:67-69`).
  - Claim: naar `bezig` alleen als de factuur nog op Betaald staat, anders `vervallen` (`inkoop/exact.mjs:77-80`).
  - Uit: `schaduw`; geen adres: `mislukt` (`geen adres`); geen relay, Gmail of eigenaar: `mislukt` (`inkoop/exact.mjs:81-83`).
  - Bron `label`: staat het gesprek al in Doorgestuurd (en betaald) van de laatste 120 dagen, dan `vervallen` met `al doorgestuurd`
    (`inkoop/exact.mjs:23`, `inkoop/exact.mjs:86-89`).
  - De PDF: van het Gmail-bericht van de rij, anders van het lokale bericht; delen tot 10 MB, hooguit drie; bij meer dan één het deel
    waarvan nummer of bedrag overeenkomt, anders het eerste; geen PDF: `mislukt` (`inkoop/exact.mjs:52-61`, `inkoop/exact.mjs:92-94`).
  - Onderwerp "Inkoopfactuur <leverancier> <nummer> | project <project>"; tekst met leverancier, nummer, project, creditnota en "Betaald
    en doorgestuurd vanuit DZT Portal." (`inkoop/exact.mjs:44-50`).
  - Uitkomst van de relay: `geaccepteerd`, `mislukt` of `onbekend`; een fout na het versturen is `onbekend`, een fout daarvoor
    `mislukt` (`inkoop/exact.mjs:84`, `inkoop/exact.mjs:98-103`).
  - Na `geaccepteerd` de labels verplaatsen in Gmail (`verplaats`, zie INK-17); de uitkomst staat als korte code in `label`
    (`inkoop/exact.mjs:102`).
  - De relay leest het geheim `smtp-relay` pas bij het versturen; zonder geldig geheim `mislukt` (`server.mjs:1760-1764`).
  - In `inkoop_exact` en het log alleen ids, de stand en een korte code (`inkoop/exact.mjs:16`, `server.mjs:1975`).
- **Gegevens:** leest `inkoopfactuur`, `project`, `klant`, `mail_messages`, `instelling`; schrijft `inkoop_exact`.
- **Toets:** `inkoop/toets.mjs:392-470` (vanzelf bij Betaald, één keer, Ongedaan, Doorgestuurd).
- **Zekerheid:** `[gecontroleerd]`. De relay zelf (`klantportaal/smtp.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planExact`, `vervalExact` | `inkoop/exact.mjs:34`, `inkoop/exact.mjs:41` |
| `exactRonde` | `inkoop/exact.mjs:67` |
| `exactMail`, `kies` | `inkoop/exact.mjs:44`, `inkoop/exact.mjs:52` |
| Taak `inkoop-exact` | `server.mjs:1972` |
| `klantRelay` | `server.mjs:1760` |
