# URN-21 Agenda automatisch overnemen per medewerker

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie dat zelf aanzet, krijgt elke dag de zekere afspraken van de voorgaande dagen automatisch als uren, herkenbaar aan de bron `agenda-automatisch`.
- **Stand in v1:** aan, per medewerker te zetten: geen flag voor de automaat zelf, wel de kolom `gebruiker.agenda_auto` met beginwaarde false (`migraties/010-agenda-per-persoon.sql:4`, `uren.mjs:740`). De taak wordt niet aangemaakt als de omgevingsvariabele `UREN_PG` gezet is (`server.mjs:2262`, `server.mjs:2386`). Met de flag `uren.automatisch` aan (beginwaarde false, `migraties/029-uren-assistent.sql:20-21`) slaat de automaat de eigenaar over (`uren.mjs:736`, `uren.mjs:744`). `[gecontroleerd]`.
- **Wie:** een actieve gebruiker met `agenda_auto` aan en `uur.eigen`; aanzetten vraagt een gekoppelde agenda (`uren.mjs:1024`).
- **Schermen:** de vink Elke ochtend automatisch overnemen in Command (`app.js:1285-1288`); verder geen scherm.
- **Routes, functie of taak:** `POST /api/agendakoppeling` met `actie: 'auto'` (`uren.mjs:1022-1031`); de taak `agenda-automaat` (`server.mjs:2386-2391`); functie `agendaAutomaat` (`uren.mjs:734-764`).
- **Regels:** aanzetten legt de zeven dagen voor vandaag vast als gedaan (`uren.mjs:1027-1028`). De taak draait niet voor 06:00 Nederlandse tijd (`server.mjs:2387`). Per medewerker gaat de automaat de laatste drie dagen langs, oudste eerst (`uren.mjs:734`, `uren.mjs:745-746`); een dag die al in `agenda_auto_run` staat wordt overgeslagen (`uren.mjs:749-751`); is de agenda niet meer gekoppeld, dan wordt niets vastgelegd (`uren.mjs:753`); een fout draait die dag terug (`uren.mjs:757-759`). Staat `uren.automatisch` aan, dan slaat deze automaat de eigenaar over (`uren.mjs:735-736`, `uren.mjs:744`). Het schrijven zelf is `neemAgendaOver` met bron `agenda-automatisch` (`uren.mjs:752`, `uren.mjs:548`). Audit `agenda.auto_aan` en `agenda.auto_uit` (`uren.mjs:1029`).
- **Gegevens:** schrijft `agenda_auto_run`, `uur`, `gebruiker.agenda_auto`; leest `gebruiker`, `rol_permissie`, `gebruiker_uit`.
- **Toets:** `toets.mjs:1067`, `toets.mjs:1075`, `toets.mjs:1287`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `agendaAutomaat`, de taak `agenda-automaat`, de tak `auto` | `uren.mjs:734`, `server.mjs:2386`, `uren.mjs:1022` |
