# VND-54 De agenda lezen

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de primaire Google-agenda van een medewerker tussen twee dagen lezen, alleen lezen. Een korte versie houdt de uitkomst 60 seconden vast per persoon en periode.
- **Stand in v1:** aan (`agenda.mjs:44-87`).
- **Wie:** de eigen agenda van een medewerker met een koppeling; zonder eigen koppeling voor de eigenaar de oude koppeling (`agenda.mjs:41-42`). Het e-mailadres van de eigenaar staat hard in de code (`agenda.mjs:21`, namen niet overgenomen).
- **Schermen:** geen eigen scherm. De dag en het moment lezen via `agenda` = `leesAgendaKort` (`server.mjs:1767`, `dag/routes.mjs:363-374`); andere modules lezen ook (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `leesAgenda` (`agenda.mjs:48`), `leesAgendaKort` (`agenda.mjs:75`); geen route in dit bestand.
- **Regels:**
  - Scope `calendar.readonly` (`agenda.mjs:20`).
  - De grenzen ruim in UTC (2 uur ervoor, 26 uur erna); losse items, op begintijd, 250 per pagina; hooguit 2000 items, `volledig` zegt of alles gelezen is (`agenda.mjs:54-66`).
  - `ookAfgezegd` leest ook afgezegde items (`agenda.mjs:46-47`, `agenda.mjs:57`).
  - Niet gekoppeld of geen token: `null` (`agenda.mjs:49-51`).
  - De korte versie: de stempel van het tokenbestand zit in de sleutel, zodat koppelen of ontkoppelen meteen geldt; hooguit 200 sleutels (`agenda.mjs:69-87`).
  - In `dag/` nog een eigen geheugen van een minuut voor vandaag en morgen; op maandag ook voor de werkweek (`dag/routes.mjs:52`, `dag/routes.mjs:363-374`).
- **Gegevens:** tokens in de geheimenopslag (`geheimen.mjs`); geen tabel.
- **Toets:** `[onbekend]` in de bestanden van deze module; de dag en het moment toetsen met een nagebootste agenda (`dag/toets.mjs:1-2`, `vandaag/toets-moment.mjs:1-3`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesAgenda`, `leesAgendaKort`, `geheimVan` | `agenda.mjs:42-87` |
