# IDT-25 Het portaal: de lijst voor iedereen en de lijst voor de eigenaar

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op `portal.` bestaat voor iedereen een vaste lijst paden. Wat daar niet in staat (Sales, geld, Command) bestaat alleen voor de eigenaar. Sinds 20 december 2026 leest een rol met `offerte.lezen` of `deal.lezen` daar ook de offertelijst, de PDF en de kansen.
- **Stand in v1:** aan (`server.mjs:1404`, `server.mjs:1550-1552`).
- **Wie:** iedereen op `portal.`; de eigenaar voor de tweede lijst.
- **Schermen:** het portaal op `/` (`server.mjs:1586`); Command op `/command`, alleen de eigenaar (`server.mjs:1587`).
- **Routes, functie of taak:** geen route; `portaalMag` (`server.mjs:276-277`), `portaalEigenaarMag` (`server.mjs:309`), `commandOpPortaal` (`server.mjs:1258`), `portaalLeesMag` (`server.mjs:315`); de controles in `server.mjs:1404` en `server.mjs:1550-1552`.
- **Regels:** Eerste slot, voor de identiteit: een pad dat niet in `portaalMag`, `portaalEigenaarMag`, `commandOpPortaal`, de webofferte of de paden van het tweede slot valt, is 404 (`server.mjs:1404`). `commandOpPortaal` laat `/command`, elk pad onder `/api/` en elke `GET` uit `STATISCH` voorbij dit eerste slot (`server.mjs:1258`). Tweede slot, na de identiteit: wat niet in `portaalMag` staat, is 404 voor wie niet de eigenaar is en voor het agent-account, tenzij `portaalLeesMag` het toelaat (`server.mjs:1550`). `portaalLeesMag` kent twee regels: met `offerte.lezen` de `GET` op de offertelijst en de PDF, met `deal.lezen` de `GET` op de kansen (`server.mjs:314-315`). Wie zo leest krijgt `zonderConcept` mee in `ik` (`server.mjs:1552`). `portaalMag` is de som van de lijsten van het portaal, Uren, Werk en Learning (`server.mjs:276-277`). De eigenaar wordt hier bepaald met `isFitEigenaar` uit `fit/routes.mjs` (`server.mjs:71`, `server.mjs:1550`); die functie is niet gelezen. Op `portal.` telt alleen Access (`server.mjs:434`, `server.mjs:1486`).
- **Gegevens:** geen.
- **Toets:** `portaal/toets.mjs:41` (een lijst paden die op het portaal niet mogen bestaan; de rest van het bestand is niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de controles; `isFitEigenaar` is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PORTAAL_PAD`, `PORTAAL_SCHIL`, `portaalMag` | `server.mjs:267`, `server.mjs:268`, `server.mjs:276` |
| `PORTAAL_EIGENAAR_SCHIL`, `PORTAAL_EIGENAAR_ROUTES`, `portaalEigenaarMag` | `server.mjs:280`, `server.mjs:281`, `server.mjs:309` |
| `PORTAAL_LEES_ROUTES`, `portaalLeesMag` | `server.mjs:314-315` |
| Het eerste en het tweede slot | `server.mjs:1404`, `server.mjs:1550-1552` |
