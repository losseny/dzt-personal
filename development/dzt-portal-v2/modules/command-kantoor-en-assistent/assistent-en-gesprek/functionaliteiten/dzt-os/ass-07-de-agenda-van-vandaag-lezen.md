# ASS-07 De agenda van vandaag lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app van DZT OS haalt alle afspraken van vandaag (Amsterdamse tijd) op, ook hele-dag-items en reistijd, zonder wat de gebruiker afwees.
- **Stand in v1:** aan; aangesloten bij de start (`server.mjs:1670`). Zonder aangesloten agenda een lege lijst met `mode: 'demo'` (`assistent/api.mjs:107`). `[gecontroleerd]`.
- **Wie:** zoals ASS-02; de agenda wordt alleen gelezen voor het account van de eigenaar, ook privé-afspraken (`server.mjs:1666-1667`, `assistent/briefing.mjs:4`). Voor een ander account is er geen agenda en geeft de route 503 (`assistent/briefing.mjs:226-227`, `assistent/api.mjs:108`).
- **Schermen:** geen scherm in het portaal.
- **Routes, functie of taak:** `GET /api/assistant/v1/agenda` (`assistent/api.mjs:102-108`); `maakAgenda` (`assistent/briefing.mjs:223-229`) en `agendaVanDag` (`assistent/briefing.mjs:50-57`).
- **Regels:** hooguit 60 aanvragen per minuut per gebruiker, met een eigen teller naast de briefing (`assistent/api.mjs:62`, `assistent/api.mjs:103-105`); hele dag eerst, dan op begintijd; elk item met `all_day` (`assistent/briefing.mjs:53-55`); dezelfde uitsluitingen als ASS-06 voor afgezegd, afgewezen, werklocatie en afwezigheid (`assistent/briefing.mjs:27-28`).
- **Gegevens:** de Google-agenda via de agendalezer van de server; geen tabel.
- **Toets:** `assistent/toets-briefing.mjs:46` (de agendalijst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAgenda`, `agendaVanDag`, `afspraak` | `assistent/briefing.mjs:223`, `assistent/briefing.mjs:50`, `assistent/briefing.mjs:31` |
| `eigenAgenda` | `server.mjs:1667` |
