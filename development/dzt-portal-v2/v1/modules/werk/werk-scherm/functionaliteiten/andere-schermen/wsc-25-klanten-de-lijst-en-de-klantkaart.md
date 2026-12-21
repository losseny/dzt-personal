# WSC-25 Klanten: de lijst en de klantkaart voor het team

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk hoort dit scherm bij de module klanten (de routes in `klanten/team.mjs`, commentaar `werk/scherm.js:686`). Hier staat alleen wat het scherm in de schil doet.

- **Wat:** een lijst van klanten met zoeken; per klant een kaart: de kop met logo, de projecten en hun stand, Care, documentatie, rapporten, pakbonnen, contacten, tickets en taken; voor wie Sales mag lezen ook de kansen.
- **Stand in v1:** aan; de knop Klanten staat in de lade en de zijbalk voor iedereen (`werk/scherm.js:4949-4950`). `[gecontroleerd]` voor het scherm.
- **Wie:** iedereen ziet de lijst; met `werk.gebruiken` de actieve klanten met een project of open werk, anders "De klanten waar jij werk hebt" (`werk/scherm.js:702`). Het zicht van een document wijzigen alleen met `cc.eigenaar` (`werk/scherm.js:743`); technisch contact aanvinken met `contact_schrijven` uit het antwoord (`werk/scherm.js:799-802`); de knop Ticket met `werk.gebruiken` na de overstap (`werk/scherm.js:838`); kansen niet voor een partner (`werk/scherm.js:722`).
- **Schermen:** `#klanten` (`klantenLijst`, `werk/scherm.js:689-703`), `#klant/<id>` (`klantKaart`, `werk/scherm.js:735-922`).
- **Routes, functie of taak:** `GET /api/werkklanten` (`werk/scherm.js:690`); `GET /api/werkklant/:id` (`werk/scherm.js:736`); `GET /api/werkklant/:id/logo` (`werk/scherm.js:708`); `GET /api/werkklant/:id/document?d=` (`werk/scherm.js:741`); `POST /api/werkklant/:id/documentzicht` (`werk/scherm.js:743`); `POST /api/werkklant/:id/technisch` (`werk/scherm.js:802`); `GET /api/kansen?klant=` (`werk/scherm.js:723`).
- **Regels:**
  - Zoeken filtert in de browser op naam, integrator en plaats, zonder server (`werk/scherm.js:692-694`).
  - Het logo is de favicon van de website via de server; zonder logo de initialen zonder rechtsvorm (`werk/scherm.js:704-709`).
  - Drie soorten kaart: een directe klant, een integrator met zijn klanten eronder of een klant via een integrator zonder eigen kansen (`werk/scherm.js:744-749`).
  - Een project linkt naar de projectpagina alleen met `werk.gebruiken` en als het in het projectenportaal staat (`werk/scherm.js:752`).
  - De kansen tonen een waarde in euro en linken naar DZT Sales (`werk/scherm.js:727-731`).
- **Gegevens:** de tabellen achter de routes horen bij de module klanten.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels (686-760, 796-858); de rest van `klantKaart` (760-922) is niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantenLijst`, `klantLogo`, `kansenKaart`, `klantKaart` | `werk/scherm.js:689`, `werk/scherm.js:705`, `werk/scherm.js:721`, `werk/scherm.js:735` |
