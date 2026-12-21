# Inkoop: regels en harde grenzen

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module nooit doet

- Geen AI: herkennen, label, PDF, batch en Exact zijn regels (`inkoop/inkoop.mjs:3-4`, `inkoop/pdf.mjs:2`, `inkoop/batch.mjs:2`,
  `inkoop/exact.mjs:4`). De taken staan als `regel` in `SOORT` (`achtergrond.mjs:47`).
- Niet betalen: het portaal maakt alleen een bestand; de eigenaar uploadt en tekent in de bank (`inkoop/batch.mjs:3`,
  `sales/schermen.js:1795`).
- Een batch verandert geen status (`inkoop/inkoop.mjs:336`).
- De PDF en de bijlage worden niet bewaard (`inkoop/inkoop.mjs:5`, `inkoop/inkoop.mjs:182-183`, `inkoop/exact.mjs:9`).
- De labelronde schrijft niets in Gmail; alleen INK-17 en de Exact-ronde verplaatsen twee labels op exacte naam en maken nooit een label
  (`inkoop/inkoop.mjs:104`, `inkoop/exact.mjs:13-14`, `inkoop/exact.mjs:110-111`).
- De ontvanger van de Exact-mail is nooit invoer uit een scherm, mail of model: alleen het vaste adres in `instelling`, gezet met een
  commando (`inkoop/exact.mjs:7-8`, `inkoop/exact.mjs:229-242`).
- De PDF-lezer gokt niet: een veld dat zijn controle niet haalt, blijft leeg (`inkoop/pdf.mjs:3-4`).
- Het PDF-lezen vult alleen lege velden; wat de eigenaar invulde blijft staan (`inkoop/inkoop.mjs:183`, `inkoop/inkoop.mjs:205-207`).

## Wat de module altijd afdwingt

- **Sloten.** Zonder `factuur.lezen` en `factuur.betaling` 404 (`inkoop/inkoop.mjs:243`); de geldrechten houdt alleen het account van
  de eigenaar (`server.mjs:321-322`, `server.mjs:524`); op het portaal alleen voor de eigenaar (`server.mjs:301`, `server.mjs:1550`);
  nooit de koppeling (`inkoop/inkoop.mjs:243`, `server.mjs:1542`). Bij een gesloten tweede slot van de eigenaar eerst ontgrendelen
  (`server.mjs:1530-1539`).
- **Schaduw.** Een rij in de schaduw is voor elke route onzichtbaar (`inkoop/inkoop.mjs:33`, `:259`, `:271`, `:304`, `:383`, `:395`,
  `:421`).
- **Optimistische vergrendeling.** `row_version` bij Aanvullen en Status, anders 409 (`inkoop/inkoop.mjs:289`, `inkoop/inkoop.mjs:397`).
  Niet bij IBAN bevestigen en project kiezen (`inkoop/inkoop.mjs:311-319`, `inkoop/inkoop.mjs:264-275`).
- **Eén rij.** Per inkomend bericht (`bericht_id` uniek) en per Gmail-gesprek (`gmail_thread_id` uniek)
  (`migraties/1059-inkoopfactuur.sql:8`, `migraties/1233-inkoop-label.sql:7`).
- **Eén Exact-mail.** Per factuur hooguit één poging die gepland, bezig, geaccepteerd of onbekend is; onbekend gaat nooit opnieuw
  (`migraties/1314-inkoop-exact.sql:20`, `inkoop/exact.mjs:10`). Verkoop: één rij per factuur, ooit (`migraties/1315-verkoop-exact.sql:3`).
- **Ongedaan.** De Exact-mail wacht 15 seconden en gaat alleen als de factuur dan nog op Betaald staat (`inkoop/exact.mjs:11`,
  `inkoop/exact.mjs:77-80`); terug van Betaald laat een geplande mail vervallen (`inkoop/inkoop.mjs:409`).
- **Niet twee keer betalen.** Een factuur die al in een betaalbestand zat, gaat niet stil nog eens mee (`inkoop/inkoop.mjs:351-355`).
- **IBAN-bescherming.** Een nieuw of afwijkend IBAN houdt de factuur buiten de batch tot de eigenaar bevestigt
  (`inkoop/batch.mjs:36-37`, `migraties/1234-inkoop-betalen.sql:15-16`).
- **Vangnet labelronde.** Een lege lijst met drie of meer open labelrijen zet niets op Betaald (`inkoop/inkoop.mjs:124-125`);
  een onvolledige lijst van Gmail gooit (`gmail.mjs:245-258`).

## Audit

Elke schrijvende route schrijft een auditregel met alleen ids en standen (`inkoop/inkoop.mjs:239-240`):

| Actie | Object | Details | Vindplaats |
|---|---|---|---|
| `inkoop.project` | `inkoopfactuur`, `lijst` | ids, project | `inkoop/inkoop.mjs:273` |
| `inkoop.exact` | `instelling`, `inkoop_exact` | aan | `inkoop/inkoop.mjs:283` |
| `inkoop.velden` | `inkoopfactuur`, id | geen | `inkoop/inkoop.mjs:307` |
| `inkoop.iban` | `inkoopfactuur`, id | `was_bekend` | `inkoop/inkoop.mjs:318` |
| `inkoop.betalen` | `instelling`, `inkoop_betalen` | geen | `inkoop/inkoop.mjs:333` |
| `inkoop.batch` | `inkoopfactuur`, `batch` | ids, aantal bestanden | `inkoop/inkoop.mjs:363` |
| `inkoop.status` | `inkoopfactuur`, id | status, was | `inkoop/inkoop.mjs:410` |

De rondes (label, PDF, Exact, labels verplaatsen, verkoop) schrijven geen audit; hun log bevat alleen tellingen en codes
(`server.mjs:1967`, `server.mjs:1975`, `server.mjs:1979`, `server.mjs:1981`, `inkoop/inkoop.mjs:170`).

## Privacy

- In `inkoop_exact`, `factuur_exact` en het log alleen ids, de stand en een korte code; nooit het adres, het onderwerp of de PDF
  (`inkoop/exact.mjs:16`, `migraties/1314-inkoop-exact.sql:6-7`).
- Het adrescommando toont nooit het adres zelf (`inkoop/exact.mjs:253-254`).
- De keuring weigert privémail en mail van het eigen domein (`inkoop/inkoop.mjs:56-60`).
