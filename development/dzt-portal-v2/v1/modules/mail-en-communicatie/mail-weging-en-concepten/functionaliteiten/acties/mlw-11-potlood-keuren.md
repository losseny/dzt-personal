# MLW-11 Potlood: een afspraak met een vaste datum keuren

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** noemt een bekende afzender een afspraak op één vaste datum, dan legt de actieronde een potlood-actie vast: één item onder voorbehoud in de agenda. Het zetten in de agenda doet de uitvoerder (module mail-naar-werk).
- **Stand in v1:** achter de beleidssleutel `potlood`, die met de stand `aan` werd toegevoegd (`migraties/599-mail-potlood-beleid.sql:6`). `[gecontroleerd]` voor de migratie; de stand in productie is `[onbekend]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de actie staat als tag in het gesprek (`app.js:4203-4215`).
- **Routes, functie of taak:** `keurPotlood` (`mail/acties.mjs:63-77`) en `datumUitZin` (`mail/acties.mjs:34-56`), aangeroepen in `eenGesprek` (`mail/acties.mjs:297-302`).
- **Regels:** alleen met een afspraakzin uit de weging (`mail/acties.mjs:64`); niet bij privé, reclame, een onbekende afzender of eerder ongedaan (`mail/acties.mjs:68-70`); de afzender is die van het bericht met de zin (`mail/acties.mjs:299-301`). De code leest zelf precies één kalenderdatum uit de zin: een bereik, meer data, een ongeldige datum of een weekdag die niet past geeft geen potlood; tijden en weekdagen alleen tellen niet (`mail/acties.mjs:28-56`). De datum moet vandaag of later zijn, hooguit 365 dagen vooruit en gelijk aan wat het model las (`mail/acties.mjs:73-75`). Eén per gesprek (id `mailactie:potlood:<gesprek>`, `mail/acties.mjs:66`). Buiten het dagplafond (`mail/acties.mjs:313`). Een eerdere `ongedaan` telt niet mee voor potlood en planblok (`mail/acties.mjs:218`).
- **Gegevens:** schrijft `mail_actie`.
- **Toets:** `mail/toets.mjs:1938` (Potlood in de agenda).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurPotlood`, `datumUitZin` | `mail/acties.mjs:63`, `mail/acties.mjs:34` |
