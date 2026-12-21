# RIT-29 De tab Reiskosten van een project

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eigen pagina per project met alles over reiskosten op één rekening: budget, besteed, te bevestigen, gepland, prognose en rest; per soort, per persoon, per maand en per reis; alle posten; geplande reizen; de eindafrekening; instellingen voor de eigenaar; en een knop om kosten toe te voegen.
- **Stand in v1:** aan; geen flag (`reiskosten.mjs:298-301`).
- **Wie:** zoals het vak (RIT-28): de projectleider en de eigenaar (`reiskosten.mjs:299`). `mag_instellen` alleen voor de eigenaar, `mag_plannen` altijd waar voor wie de pagina ziet (`reiskosten.mjs:300`).
- **Schermen:** Werk, `#project/<id>/reiskosten` (`werk/scherm.js:3831-3903`, `werk/scherm.js:5004`; module Projecten). Kosten toevoegen is een eigen bon op het project via `POST /api/declaraties` (`werk/scherm.js:3908-3931`; module Declaraties).
- **Routes, functie of taak:** `GET /api/projectreiskosten/:id/overzicht` (`reiskosten.mjs:298`); de rekening `reisOverzicht` (`reiskosten.mjs:193-266`).
- **Regels (de rekening):**
  - Bonnen op het project, behalve afgewezen: kosten = bedrag min btw; met de opslag van het project, behalve een dagvergoeding (`reiskosten.mjs:179`, `reiskosten.mjs:199-205`).
  - Reisuren: uren op de taak met de naam `Travel hours` tegen het reisuurtarief van het project, anders het verkooptarief van het uur; uren zonder tarief tellen als 0 en worden geteld (`reiskosten.mjs:207-215`).
  - Ritten met een auto en km: km maal het doorbelastingstarief van die dag (`reiskosten.mjs:216-222`). Ritten zonder auto met kosten en een betaalwijze: de kosten met opslag als vlucht of OV (`reiskosten.mjs:223-227`). De kosten van een huurauto naast de km tellen niet (`reiskosten.mjs:224`).
  - Afschrijvingen op de zakelijke kaart met dit project en soort `zakelijk` zonder bon of rit; de omschrijving ziet alleen de eigenaar (`reiskosten.mjs:229-234`).
  - Reizen: reizen op het project of met een bon op het project; een post hoort bij een reis via de bon of van dezelfde persoon binnen de reisdagen (`reiskosten.mjs:237-246`).
  - Concepten tellen niet als besteed maar apart; gepland telt alleen als de reis niet voorbij is; prognose = besteed + concepten + gepland; rest = budget min besteed (`reiskosten.mjs:247-255`, `reiskosten.mjs:259-260`).
  - Doorbelast: de som van posten op een factuurregel die niet vrij is (`reiskosten.mjs:200`, `reiskosten.mjs:260`).
  - Groepen per soort, persoon en maand, gesorteerd op bedrag of maand (`reiskosten.mjs:251-253`, `reiskosten.mjs:261-262`); de soortnamen in `REIS_SOORT` (`reiskosten.mjs:178`).
  - Het dagtarief uit `reis_dagtarief` gaat mee (`reiskosten.mjs:256`, `reiskosten.mjs:258`).
  - Opslag afgerond op hele centen (`reiskosten.mjs:179`).
- **Gegevens:** leest `project`, `klant`, `gebruiker`, `declaratie`, `factuur_regel`, `uur`, `taak`, `rit`, `rit_doorbelasting`, `amex_transactie`, `reis`, `reis_gepland`, `instelling`.
- **Toets:** `reiskosten-toets.mjs:136-176` (één rekening, verzending, OV, kaart, reisuren, afgewezen bon, omschrijving van de kaart, reizen, concepten, gepland en prognose).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reisOverzicht`, `opslagOp`, `REIS_SOORT`, `reiskostenPagina`, `kostenBlad` | `reiskosten.mjs:193`, `reiskosten.mjs:179`, `reiskosten.mjs:178`, `werk/scherm.js:3831`, `werk/scherm.js:3908` |
