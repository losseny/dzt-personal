# ASS-17 Het agent-account en zijn routes

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de koppeling op afstand praat met het portaal als een eigen account "Claude (agent)" met vaste rechten en alleen de routes van de gesprekstools. Het werkt namens de eigenaar (zijn mailbox en todo's) maar is in de audit herkenbaar.
- **Stand in v1:** het account begint inactief; Actief in Beheer is de schakelaar en de noodknop (`migraties/951-scherm.sql:15-21`, `server.mjs:492-494`). Of het op het meetpunt actief is, is `[onbekend]`. `[gecontroleerd]` voor de code.
- **Wie:** alleen een aanvraag van 127.0.0.1 zonder Cloudflare-koppen met de kop `x-dzt-agent` en het juiste geheim (`server.mjs:376`, `server.mjs:421-424`, `server.mjs:367`).
- **Schermen:** Beheer (Actief aan of uit) hoort bij de module server; het account kan zijn rol en adres niet verliezen en niet gewist worden (`server.mjs:762`, `server.mjs:773-774`, `server.mjs:816`).
- **Routes, functie of taak:** `maakWie` (`server.mjs:410-424`); `gebruiker` voor het agent-account (`server.mjs:490-495`); `agentMag` met `AGENT_ROUTES` en `AGENT_NOOIT` (`server.mjs:375-393`); het slot in de router (`server.mjs:1541-1542`).
- **Regels:**
  - Rechten vast in de code: `cc.eigenaar` en `mail.gebruiken` (`server.mjs:377`).
  - Alleen de routes in `AGENT_ROUTES`: het scherm, de dag, Open, todo's, project, gespreksnotities, boardtips, concepten en drafts van DZT Mail, de mailkoppeling, `learningstatus` en de webversie van een offerte (`server.mjs:380-388`). Alles daarbuiten 404 (`server.mjs:1542`).
  - Nooit, ook als de lijst ooit ruimer wordt: content, groei, leren, fit, verbouwing, financiën, offboarding, strategie, HR en chatkoppeling (`server.mjs:392`).
  - De routes van orders, PO en offerte-akkoord staan er sinds 18 december 2026 niet meer in (`server.mjs:386-387`).
  - Het account heeft de rol `agent`, die nooit in `rol_permissie` staat; het adres eindigt op `.invalid` (`migraties/951-scherm.sql:15-21`).
  - Het agent-account komt nooit binnen via Google, Access of lokaal (`server.mjs:518`).
- **Gegevens:** leest `gebruiker` (de rij van het agent-account en van de eigenaar).
- **Toets:** `scherm/toets.mjs:301` (geen pad buiten de agentroutes, geen verzend- of verwijderpad), `scherm/toets.mjs:318` (het agent-slot).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AGENT`, `AGENT_RECHTEN`, `AGENT_ROUTES`, `AGENT_NOOIT`, `agentMag` | `server.mjs:375`, `server.mjs:377`, `server.mjs:380`, `server.mjs:392`, `server.mjs:393` |
| `maakWie` (de kop `x-dzt-agent`) | `server.mjs:422` |
| Het geheim bij de start | `server.mjs:1751-1752` |
