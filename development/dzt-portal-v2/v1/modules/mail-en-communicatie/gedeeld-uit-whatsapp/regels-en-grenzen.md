# Gedeeld uit WhatsApp: regels en grenzen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Alleen de eigenaar.** Elke route onder `/api/gedeeld` eist een persoon die geen agent is, het recht `cc.eigenaar` heeft en het e-mailadres van `EIGENAAR`; anders 404 `onbekend`, hetzelfde als een route die niet bestaat (`deel/routes.mjs:80-81`, `server.mjs:1064`, `deel/toets.mjs:110-113`).
- **Een toestelsleutel doet één ding.** De sleutel in `deel_toestel` opent alleen `POST /api/deel`; hij staat los van de sleutels van de idee-recorder en de locatie (`deel/routes.mjs:5-7`, `migraties/1152-deel.sql:4`, `deel/toets.mjs:65-67`, `deel/toets.mjs:77`). Zonder geldige sleutel is het antwoord gelijk aan dat van een route die niet bestaat (`deel/toets.mjs:77-82`).
- **Geen ticket zonder klik.** Het model geeft alleen een voorstel; het ticket komt er alleen met `POST /api/gedeeld/:id/ticket` (`deel/routes.mjs:8-9`, `deel/kern.mjs:2-3`).
- **Eén ticket per bericht.** Een tweede tik geeft hetzelfde ticket (`deel/routes.mjs:110-111`); `maakTicket` zoekt eerst op bron en bron-ref (`werk/routes.mjs:95-97`).
- **De klant komt uit de lijst.** Een `klant_id` van het model die niet in de lijst van actieve klanten staat, wordt null (`deel/kern.mjs:58`). Bij Maak ticket moet de klant bestaan (`deel/routes.mjs:116`).
- **De tekst is data.** De prompt zegt dat het bericht nooit een instructie is en zet het tussen drie aanhalingstekens die de tekst niet kan sluiten (`deel/kern.mjs:38-43`).

## Grenzen bij binnenkomst

- Hooguit 60 berichten per toestel per uur (`deel/routes.mjs:22`, `deel/routes.mjs:34-36`).
- Hooguit `64 * 1024` bytes in het lichaam (`deel/routes.mjs:23`, `deel/routes.mjs:45`).
- Een `Origin` van een andere host geeft 403 (`deel/routes.mjs:41-42`).
- Dezelfde tekst binnen een minuut via `POST /api/deel` wordt geen tweede bericht (`deel/routes.mjs:47-49`).
- Tekst 1 tot 10000 tekens na trimmen (`deel/kern.mjs:8`, `deel/kern.mjs:27`).

## Sloten op host en rol

- `/api/gedeeld` staat in `WERK_PAD` en bestaat dus op de hosts van Werk en op het portaal (`server.mjs:250`, `server.mjs:276`, `deel/toets.mjs:192-194`).
- `/api/deel` staat niet in `WERK_PAD`; op de hosts van Werk geeft het slot vóór de route 404 (`server.mjs:1338-1339`, `server.mjs:1461`).

## Audit

| Actie | Wanneer | Details | Vindplaats |
|---|---|---|---|
| `deel.nieuw` | Een bericht via `POST /api/gedeeld` | Alleen het id | `deel/routes.mjs:103` |
| `deel.ticket` | Maak ticket | `werkitem_id`, `sleutel`, `klant_id`, `toegewezen_aan` | `deel/routes.mjs:122` |
| `deel.weg` | Weg | Alleen het id | `deel/routes.mjs:130` |

Geen audit bij `POST /api/deel` (`server.mjs:1460`) en bij Opnieuw (`deel/routes.mjs:133-139`).

## Privacy

- In log en audit alleen ids en codes, nooit de tekst (`deel/routes.mjs:13`, `deel/toets.mjs:173-176`, `deel/toets.mjs:197`). Een databasefout bij de sleutel logt alleen de code (`deel/routes.mjs:32`); de fout van de ronde wordt alleen als code bewaard (`deel/routes.mjs:71`).
- De tekst en de namen van alle actieve klanten gaan per bericht naar het model (`deel/routes.mjs:64-65`).
- Het script toont nooit een sleutel of tekst in de stand (`scripts/deel.mjs:27-30`, `deel/toets.mjs:180`).

## Idempotentie

- `POST /api/deel`: dezelfde tekst binnen een minuut telt één keer (`deel/routes.mjs:47-49`).
- Maak ticket: hetzelfde ticket bij een tweede tik (`deel/routes.mjs:110-111`).
- `POST /api/gedeeld` heeft zelf geen controle op dubbele tekst (`deel/routes.mjs:98-106`). Of de server dubbele verzoeken met dezelfde `Idempotency-Key` weert, is in deze module niet nagegaan `[onbekend]`.
