# URN-26 De Uren-app als eigen schil

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een losse app met de schermen Mijn week, Rapport en Instellingen. Daarbij komen Ritten en bonnen, Ritten nalopen en Verlof uit andere modules. Te zetten op het beginscherm.
- **Stand in v1:** aan; geen flag voor de schil (`server.mjs:1215-1218`, `server.mjs:1583`). De Uren-app is het scherm waar Command `#uren`, `#beoordelen` en `#overzicht` naar doorsturen (`app.js:121-122`). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker; zonder `uur.eigen` opent Rapport en zijn Mijn week en Instellingen verborgen (`urenapp/urenapp.js:1710`, `urenapp/urenapp.js:1715`).
- **Schermen:** `/urenapp` op elke host; op `uren.dztechnologies.dev` is `/` de Uren-app (`server.mjs:1583`); op het portaal hoort `/urenapp` bij de schil (`server.mjs:268`).
- **Routes, functie of taak:** statisch: `/urenapp`, `/urenapp.js`, `/urenapp-logica.js`, `/uren-offline.js`, `/uren-sw.js`, `/urenapp.webmanifest` (`server.mjs:1215-1218`); start met `GET /api/ik`, `GET /api/lijsten` en `GET /api/urenoffline` (`urenapp/urenapp.js:1687`).
- **Regels:** op de host `uren.` bestaan alleen `UREN_PAD` en `UREN_SCHIL` (`server.mjs:239-242`, `server.mjs:1336`). Het scherm volgt de hash `#week/<datum>`, `#ritten`, `#ritnalopen`, `#rapport` en `#verlof` (`urenapp/urenapp.js:1676-1684`, `urenapp/urenapp.js:1629-1631`). Een nieuw getekend scherm vervangt een ouder dat nog onderweg is (`tekenNr`, `urenapp/urenapp.js:1648-1656`). Terug in beeld op een nieuwe dag laadt de app opnieuw, nooit met een open venster; na een half uur weg vraagt hij `GET /api/ik` en toont hij bij 401 een kaart Aanmelding verlopen (`urenapp/logica.js:174-177`, `urenapp/urenapp.js:1660-1674`). Een venster met gewijzigde invoer vraagt bij sluiten of de invoer weg mag (`urenapp/urenapp.js:142-157`). De dag van vandaag is de dag in Nederland (`urenapp/urenapp.js:89-91`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `urenapp/toets.mjs:45`, `urenapp/toets.mjs:344`.
- **Zekerheid:** `[gecontroleerd]`; `dzt-schil.js` en `inbox.js` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `UREN_PAD`, `UREN_SCHIL`, `urenMag`, `STATISCH`, `teken`, de start | `server.mjs:239`, `server.mjs:241`, `server.mjs:242`, `server.mjs:1215`, `urenapp/urenapp.js:1649`, `urenapp/urenapp.js:1685` |
