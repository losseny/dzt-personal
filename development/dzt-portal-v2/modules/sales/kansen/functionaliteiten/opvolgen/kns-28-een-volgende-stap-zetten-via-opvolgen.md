# KNS-28 Een volgende stap zetten via Opvolgen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Opvolgen kiezen wat de volgende stap is (Bellen, Mailen, Langsgaan, Offerte bijwerken of eigen tekst) en wanneer (morgen, volgende week, over twee weken of een gekozen dag). Tot die dag verdwijnt de kans uit Opvolgen.
- **Stand in v1:** achter de flag `cc.opvolgen` (false). Command `#opvolgen` is doorgestuurd (KNS-26). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar) met de flag `cc.opvolgen` aan; anders 404 (`opvolgen/routes.mjs:25-27`). Het Kantoor gebruikt `keurActie` en dezelfde route (`kantoor/kern.mjs:563`, `server.mjs:604`).
- **Schermen:** Command `#opvolgen`, de hoofdknop Volgende stap en het venster met knop "Zet in Notion" (`app.js:8614-8642`).
- **Routes, functie of taak:** `POST /api/opvolgen { opdracht, actie: { deal, actie, deadline } }` (`opvolgen/routes.mjs:84-91`); `keurActie` (`opvolgen/kern.mjs:74-83`); schrijven via `zetActie` (KNS-18).
- **Regels:** de stap is één regel van hooguit 200 tekens; de datum is verplicht, niet in het verleden en hooguit `MAX_DAGEN_VOORUIT` (365) dagen vooruit (`opvolgen/kern.mjs:15`, `opvolgen/kern.mjs:74-83`). Idempotent op `opdracht` (`opvolgen/routes.mjs:69-70`). Daarna een regel `deal_opvolging` soort `actie` met `tot` (`opvolgen/routes.mjs:89`). Het antwoord bevat de link naar de kans in DZT Sales (`opvolgen/routes.mjs:90`). Het scherm schuift een vooraf gekozen dag in het weekend naar maandag (`app.js:8620-8621`).
- **Gegevens:** schrijft `deal_actie`, `deal_historie`, `deal_opvolging`, `audit_event`.
- **Toets:** `opvolgen/toets.mjs:140`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok `actie`, `keurActie`, `MAX_DAGEN_VOORUIT` | `opvolgen/routes.mjs:84`, `opvolgen/kern.mjs:74`, `opvolgen/kern.mjs:15` |
| `volgendeStap` in het scherm | `app.js:8615` |
