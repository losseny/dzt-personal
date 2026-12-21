# VRL-12 Het verlofrecht per jaar

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het recht op verlof in een jaar, in minuten: het wettelijk minimum van vier keer de werkweek, naar rato van een start of eind in dat jaar, tenzij in HR een eigen recht staat.
- **Stand in v1:** aan, als rekenregel binnen het overzicht (VRL-02, VRL-09).
- **Wie:** geen eigen recht; de rekenregel draait voor wie het overzicht leest. Het eigen recht en de contracturen zet de module HR (zie [koppelingen](../koppelingen.md)).
- **Schermen:** de tegel "Verlofrecht <jaar>" met "eigen afspraak" of "wettelijk minimum" (`urenapp/urenapp.js:1527`); de kolom Recht in het teamoverzicht (`urenapp/urenapp.js:1593`).
- **Routes, functie of taak:** `wettelijkRecht` (`verlof/routes.mjs:48-54`) en de keuze in `overzicht` (`verlof/routes.mjs:66`, `verlof/routes.mjs:68`).
- **Regels:** `hr_medewerker.verlofrecht_min` gaat voor als het gevuld is (`verlof/routes.mjs:66`); `recht_eigen` zegt welke van de twee het is (`verlof/routes.mjs:68`). Zonder contracturen is het wettelijk recht 0 (`verlof/routes.mjs:49`). Wettelijk = `round(4 × contract × dagen in dienst in dat jaar / dagen in het jaar)` (`verlof/routes.mjs:50-53`); start en eind uit `hr_medewerker` (`verlof/routes.mjs:137`). Een start na het jaar geeft 0 (`verlof/routes.mjs:51`). Er is geen overdracht van een vorig jaar en geen vervaldatum in de code `[gecontroleerd]` (`verlof/routes.mjs:65-84`). Grenzen van de kolommen: `contract_min` 60 tot 3600, `verlofrecht_min` 0 tot 200000 (`migraties/1550-verlof.sql:11-13`).
- **Gegevens:** leest `hr_medewerker`.
- **Toets:** `verlof/toets.mjs:15-19` (vier keer de werkweek, naar rato van contract en start, zonder contract 0); `verlof/toets.mjs:37` (het recht uit HR gaat voor); `verlof/toets.mjs:143-148` (via HR gezet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wettelijkRecht` | `verlof/routes.mjs:48` |
| `recht` in `overzicht` | `verlof/routes.mjs:66` |
| Kolommen op `hr_medewerker` | `migraties/1550-verlof.sql:11-13` |
