# HRO-18 De uurlijkse ronde

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest de Notion-pagina elk uur op werkdagen, zodat het scherm, de teller en de chip een recente stand hebben.
- **Stand in v1:** aan; geen vlag (`server.mjs:2272-2273`).
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** achtergrondtaak `offboarding`, `elke('offboarding', 3600e3, ...)` (`server.mjs:2273`), soort `regel` (`achtergrond.mjs:44`); functie `offboardingRonde` (`offboarding/routes.mjs:69-72`).
- **Regels:**
  - Op zaterdag, zondag en een feestdag doet de ronde niets (`offboarding/routes.mjs:70-71`; feestdagen uit `mail/planblok.mjs`, `offboarding/routes.mjs:16`).
  - Verder dezelfde lezing als de knop Ververs (HRO-17).
  - De Notion-client is `notionTodo`, gemaakt met het geheim `notion-cc` (`server.mjs:1719-1721`).
  - De ronde kijkt niet naar de laatste werkdag: na die dag leest hij elk werkuur door (`offboarding/routes.mjs:69-72`).
- **Gegevens:** schrijft `instelling` (sleutel `offboarding`).
- **Toets:** `offboarding/toets.mjs:303` (alleen op werkdagen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offboardingRonde`, `elke('offboarding')` | `offboarding/routes.mjs:69`, `server.mjs:2273` |
