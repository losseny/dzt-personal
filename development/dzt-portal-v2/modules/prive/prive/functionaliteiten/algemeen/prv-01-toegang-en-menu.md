# PRV-01 Toegang en menu van de privé-onderdelen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de vijf onderdelen bestaan alleen voor de eigenaar. De server zegt in `GET /api/ik` welke onderdelen aan staan; het menu
  toont alleen die. Voor ieder ander geeft elke route 404 alsof het onderdeel niet bestaat.
- **Stand in v1:** aan. Per onderdeel geldt daarnaast de schakelaar (zie [flags-en-instellingen](../../flags-en-instellingen.md)).
- **Wie:** de eigenaar: recht `cc.eigenaar` én e-mailadres gelijk aan `EIGENAAR` (`fit/routes.mjs:17`).
- **Schermen:** Command, Alles, groep Privé met Groei, Fit 2027 en Verbouwing (`app.js:564-567`) en Financiën onder Uren en geld
  (`app.js:561`); de lijst van schermen in de zijbalk (`app.js:251-253`); het menu van de schil op het portaal: Strategie
  (`dzt-schil.js:687`) en Groei, Fit 2027 en Financiën onder Privé (`dzt-schil.js:691`).
- **Routes, functie of taak:** `GET /api/ik`, het deel met `fit`, `verbouwing`, `groei`, `leren` en `financien` (`server.mjs:656-665`);
  de poort in elk onderdeel (`fit/routes.mjs:22-24`, `verbouwing/routes.mjs:40`, `groei/routes.mjs:64`, `groei/leren.mjs:516`,
  `financien/routes.mjs:93`, `strategie/routes.mjs:20`, `server.mjs:991`).
- **Regels:**
  - Elke poort geeft 404 `onbekend`, nooit 403 (`fit/routes.mjs:23`, `verbouwing/routes.mjs:40`, `groei/routes.mjs:64`,
    `strategie/routes.mjs:20`).
  - De agent komt er nooit bij: `AGENT_NOOIT` (`server.mjs:392-393`); Financiën en Strategie weigeren `ik.agent` ook in de route
    (`financien/routes.mjs:93`, `strategie/routes.mjs:20`); `financien` in `/api/ik` ook (`server.mjs:665`).
  - Op het portaal mogen alleen de routes van Strategie en `GET /api/financienkort` (`server.mjs:287`, `server.mjs:305`).
  - Het menu-item Verbouwing in Alles heeft geen voorwaarde (`app.js:567`), terwijl `/api/ik` de vlag `verbouwing` wel zet
    (`server.mjs:658`). Met de schakelaar uit toont het scherm "Verbouwing staat uit." (`app.js:9313`).
  - Strategie heeft geen eigen vlag in `/api/ik`; het portaal toont het scherm bij `ik.command` (`portaal/portaal.js:2790`).
  - Geen bon (`command_receipt`) voor Fit, Verbouwing, Groei, leren en de historie van Financiën (`server.mjs:1116`, `server.mjs:1137-1138`).
- **Gegevens:** leest `feature_flag` (via `vlag`) en de gebruiker uit de sessie.
- **Toets:** `fit/toets.mjs:41`, `verbouwing/toets.mjs:38`, `groei/toets.mjs:156`, `groei/toets.mjs:240`, `financien/toets.mjs:245`,
  `strategie/toets.mjs:81`.
- **Zekerheid:** `[gecontroleerd]`. Wie `ik.command` krijgt, is niet nagelopen (module Schil) `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isFitEigenaar` | `fit/routes.mjs:17` |
| `AGENT_NOOIT`, `agentMag` | `server.mjs:392-393` |
| `PORTAAL_EIGENAAR_ROUTES` | `server.mjs:281-310` |
| `GET /api/ik` | `server.mjs:656-665` |
| `ALLES` (groep Privé) | `app.js:564-567` |
