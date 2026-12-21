# KTH-22 Het belletje voor de eigenaar

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een nieuwe melding van een collega of bij een check-in met "ik wil een gesprek", komt er een regel in de inbox van de eigenaar. De titel zegt van wie het is en waar het over gaat, met de eerste regel van de melding eronder.
- **Stand in v1:** aan; een regel, geen model (`kantoor/feedback.mjs:104-131`). `[gecontroleerd]`.
- **Wie:** de ontvanger is het account met het e-mailadres van de eigenaar (`kantoor/feedback.mjs:127-128`). Een melding van de eigenaar zelf geeft geen belletje (`g.id <> $3`, `kantoor/feedback.mjs:128`).
- **Schermen:** de inbox (module mail-en-communicatie of inbox); het pad van de regel is `#feedback` in het portaal (`kantoor/feedback.mjs:127`).
- **Routes, functie of taak:** `meld` (`kantoor/feedback.mjs:124-131`) met de databasefunctie `inbox_meld` (`migraties/1080-inbox.sql:25`); aangeroepen in `nieuweMelding` (`kantoor/feedback.mjs:141`) en bij de check-in (`kantoor/feedback.mjs:219`).
- **Regels:**
  - Titel bij een melding: "Feedback van <voornaam>", met " op <onderwerp>" als dat bekend is; daaronder de eerste niet-lege regel van `gebeurd` (hooguit 160 tekens) op een tweede regel; samen hooguit 300 tekens (`kantoor/feedback.mjs:122-123`, `kantoor/feedback.mjs:140-141`). Wat de melder verwachtte gaat er niet in.
  - Het onderwerp: bij `#project/<id>` of `#doc/<id>` de projectnaam, bij `#werk/<id>` of `#ticket/<id>` de sleutel van het werkitem, bij een bekend pad de modulenaam uit `MODULE`, anders het scherm zelf als het een kort eenvoudig pad is (`kantoor/feedback.mjs:110-121`).
  - Titel bij een check-in: "<voornaam> wil een gesprek"; een gewone check-in meldt niets (`kantoor/feedback.mjs:219`).
  - Eén regel per melding of check-in via de sleutel `feedback:<id>` of `feedbackgesprek:<id>` (`kantoor/feedback.mjs:141`, `kantoor/feedback.mjs:219`).
  - Een fout in de inbox rolt alleen het belletje terug (savepoint); de feedback blijft staan (`kantoor/feedback.mjs:106`, `kantoor/feedback.mjs:125-130`).
  - Soort `feedback` in de inbox (`migraties/1161-feedback-inbox.sql:5-6`).
- **Gegevens:** leest `gebruiker`, `project`, `werkitem`; schrijft `inbox` via `inbox_meld`.
- **Toets:** `kantoor/toets-feedback.mjs:87-108`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meld`, `onderwerpVan`, `MODULE`, `eersteRegel`, `voornaam` | `kantoor/feedback.mjs:124`, `kantoor/feedback.mjs:112`, `kantoor/feedback.mjs:110`, `kantoor/feedback.mjs:122`, `kantoor/feedback.mjs:123` |
| `inbox_meld` | `migraties/1080-inbox.sql:25` |
