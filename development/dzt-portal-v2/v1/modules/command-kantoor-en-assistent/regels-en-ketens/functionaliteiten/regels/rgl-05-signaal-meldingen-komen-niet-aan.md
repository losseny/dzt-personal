# RGL-05 Signaal: de meldingen komen niet aan

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft de eigenaar geen enkel toestel meer dat meldingen kan ontvangen (alle toestellen verlopen, of geen toestel aangemeld), dan komt er een signaal op Open.
- **Stand in v1:** aan; regel `push-verlopen`, alleen voorstel (`regels/werkstromen.json:23-29`). De trigger zelf mag urgent (`regels/kern.mjs:55`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#instellingen/persoonlijk` (`regels/kern.mjs:60`).
- **Routes, functie of taak:** trigger `push_verlopen` (`regels/kern.mjs:54-64`); bron `leesToestellen` (`regels/routes.mjs:22-24`).
- **Regels:**
  - De bron leest alle toestellen van het account van de eigenaar, ook die uit de Uren-app en Learning (`regels/routes.mjs:20-24`).
  - Is er één toestel niet verlopen, dan geen treffer (`regels/kern.mjs:58`).
  - Eén sleutel `push`; de zin noemt het aantal verlopen toestellen en sinds wanneer, of dat er geen toestel is (`regels/kern.mjs:59-62`).
- **Gegevens:** leest `push_toestel`, `app_users`, `gebruiker`.
- **Toets:** `regels/toets.mjs:65-68`, `regels/toets.mjs:193`, `regels/toets.mjs:261`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.push_verlopen`, `leesToestellen` | `regels/kern.mjs:54`, `regels/routes.mjs:22` |
