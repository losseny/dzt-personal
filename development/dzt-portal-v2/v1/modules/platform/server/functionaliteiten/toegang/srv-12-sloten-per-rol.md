# SRV-12 Sloten per rol

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor zes soorten accounts bestaat alleen een vaste lijst van routes en bestanden, op elk adres. Wat er niet in staat, geeft 404. De routes zelf toetsen daarnaast hun eigen rechten.
- **Stand in v1:** aan.
- **Wie:** de rollen `stagiair`, `partner`, `marketing`, `klant`, `kantoorscherm` en de koppeling (agent).
- **Schermen:** geen eigen scherm; `/` geeft per rol een andere schil.
- **Routes, functie of taak:** de lijsten en functies in `server.mjs:324-393`; de controles in de afhandeling (`server.mjs:1542`, `server.mjs:1554-1576`, `server.mjs:1589`).
- **Regels:**

| Rol | Lijst | Pagina op `/` | Statische bestanden | Vindplaats |
|---|---|---|---|---|
| koppeling (agent) | `AGENT_ROUTES`, nooit wat op `AGENT_NOOIT` past | geen | geen eigen regel | `server.mjs:380-393`, `server.mjs:1542` |
| `partner` | `PARTNER_ROUTES` | `/werk` | `PARTNER_STATISCH` en elk statisch bestand dat geen `.html` of `.js` is | `server.mjs:341-345`, `server.mjs:1554-1558` |
| `marketing` | `MARKETING_ROUTES` | `/marketing` | `MARKETING_STATISCH` en elk statisch bestand dat geen `.html` of `.js` is | `server.mjs:348-351`, `server.mjs:1560-1564` |
| `klant` | `KLANT_ROUTES` | `/mijn` | `KLANT_STATISCH` en elk statisch bestand dat geen `.html` of `.js` is | `server.mjs:357-361`, `server.mjs:1566-1570` |
| `kantoorscherm` | `KANTOORSCHERM_ROUTES` (alleen `GET /api/dashboard`) | `/dashboard` | `KANTOORSCHERM_STATISCH` en elk statisch bestand dat geen `.html` of `.js` is | `server.mjs:364-366`, `server.mjs:1572-1576` |
| `stagiair` | `LEARNING_PAD`, `LEARNING_SCHIL` (alleen GET) en `STAGIAIR_ROUTES` | geen eigen regel | elk pad uit `STATISCH` met GET | `server.mjs:327-337`, `server.mjs:1589` |

  - Het slot van de stagiair geldt niet op Learning, de Uren-host, de Werk-hosts en het portaal; daar gelden de lijsten van het adres (`server.mjs:1588-1589`).
  - De lijst `ROLLEN` voor het beheer van accounts bevat negen rollen; `klant` en `agent` staan er niet in (`server.mjs:324`).
  - De controle van de koppeling staat voor de sloten van de andere rollen en voor de webofferte (`server.mjs:1541-1547`).
- **Gegevens:** geen tabellen.
- **Toets:** `urenapp/toets.mjs:395` (`stagiairMag`), `portaal/toets.mjs:50`; de rollen partner, marketing, klant en kantoorscherm hebben eigen toetsen in hun modules (`werk/toets-partner.mjs`, `marketing/toets.mjs`, `klantportaal/toets.mjs`, `kantoorscherm/toets.mjs`, alle in `package.json:18`). Niet gelezen wat die precies beweren `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de werking; de lijsten zijn niet route voor route vergeleken met de modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STAGIAIR_ROUTES`, `stagiairMag` | `server.mjs:327`, `server.mjs:337` |
| `PARTNER_ROUTES`, `partnerMag` | `server.mjs:341`, `server.mjs:344` |
| `MARKETING_ROUTES`, `marketingMag` | `server.mjs:348`, `server.mjs:350` |
| `KLANT_ROUTES`, `klantMag` | `server.mjs:357`, `server.mjs:358` |
| `KANTOORSCHERM_ROUTES`, `kantoorschermMag` | `server.mjs:364`, `server.mjs:365` |
| `AGENT_ROUTES`, `AGENT_NOOIT`, `agentMag` | `server.mjs:380`, `server.mjs:392`, `server.mjs:393` |
