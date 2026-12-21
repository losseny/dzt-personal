# SVC-07 In het kort

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zeven vaste regels op de titelkaart: Probleem, Waar, Apparaat, Beoogde oplossing, Op afstand en Inloggen (uit de projectdocumentatie), Opgepakt door en Binnengekomen. Alleen wat vastligt; de rest heet "niet vastgelegd".
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** wie het ticket ziet; de documentatie (logins, toegang) alleen voor het team (`werk/routes.mjs:366`, `werk/routes.mjs:376`).
- **Schermen:** het ticketdetail (`werk/scherm.js:1131-1165`).
- **Routes, functie of taak:** deel `kort` van `GET /api/werk/:id` (`werk/routes.mjs:365-387`).
- **Regels:** bij een ticket uit een storing: het apparaat uit `bron_ref`, met meldingen van de reeks en de hardware uit de documentatie (`werk/routes.mjs:368-379`). De documentatie: het project van het ticket, anders het enige lopende project van de klant (`werk/routes.mjs:381-382`). Van een login staat alleen dat hij er is en of er een wachtwoord is, nooit het wachtwoord (`werk/routes.mjs:383-385`, `werk/scherm.js:1136-1138`). Binnengekomen volgt de bron (`werk/scherm.js:1128-1130`). Het probleem is de laatste melding of de eerste alinea van de omschrijving, hooguit 300 tekens (`werk/scherm.js:1134`, `werk/scherm.js:1151-1152`). De knoppen Leg uit met AI (SVC-26), Leg vast (SVC-12) en Wijs toe staan alleen als het portaal schrijft en het ticket open is (`werk/scherm.js:1140-1161`).
- **Gegevens:** leest `apparaat`, `apparaat_melding`, `projectdoc`, `project`, `werk_uitleg`, `werkbericht`.
- **Toets:** geen eigen toetsblok gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inKort`, `apparaat`, `doc` | `werk/routes.mjs:387`, `werk/routes.mjs:367`, `werk/routes.mjs:383` |
| `kortRijen`, `BRON` | `werk/scherm.js:1131`, `werk/scherm.js:1128` |
