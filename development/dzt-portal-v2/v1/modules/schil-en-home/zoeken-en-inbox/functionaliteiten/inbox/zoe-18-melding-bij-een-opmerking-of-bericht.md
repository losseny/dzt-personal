# ZOE-18 Melding bij een opmerking of bericht

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een nieuwe opmerking op een ticket, item of projecttaak krijgt wie genoemd wordt een melding van de soort `genoemd` en krijgt wie het item heeft een melding van de soort `opmerking`.
- **Stand in v1:** aan.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de triggerfunctie `werkbericht_inbox` op `werkbericht` na `INSERT` (trigger `migraties/1080-inbox.sql:77`; geldende functie `migraties/1222-mijn-gesprek.sql:26-46`); de triggerfunctie `projectstap_opmerking_inbox` op `projectstap_opmerking` na `INSERT` (trigger `migraties/1080-inbox.sql:92`; geldende functie `migraties/1254-inbox-taak-open.sql:20-31`).
- **Regels:**
  - Werkbericht: alleen de soorten `notitie` en `portaal`; een bericht ouder dan twee dagen meldt niets (`migraties/1222-mijn-gesprek.sql:28`).
  - Werkbericht: `door` is de naam van het account van de auteur of anders `auteur_naam` (`migraties/1222-mijn-gesprek.sql:30`).
  - Eerst de genoemden (`inbox_genoemd`), behalve de auteur zelf; daarna wie het item heeft, als dat niet de auteur is. Beide meldingen hebben dezelfde sleutel `werkbericht:<id>`, dus wie allebei is, krijgt één regel: `genoemd` (`migraties/1222-mijn-gesprek.sql:32-39`; `migraties/1080-inbox.sql:60-61`).
  - Schrijft een account met de rol `klant`, dan meldt @naam niets (`migraties/1222-mijn-gesprek.sql:31-32`).
  - Schrijft een klant op een item zonder actieve eigenaar, dan gaat de melding naar elk actief account met de rol `techlead` en naar één account met een e-mailadres dat in de functie vastligt (`migraties/1222-mijn-gesprek.sql:40-44`; adres niet overgenomen).
  - Projecttaak: de titel is "Taak in <project>: <tekst>"; het pad is `#project/<project>/<taak>`; de sleutel is `stapopmerking:<id>` (`migraties/1254-inbox-taak-open.sql:23-28`).
  - Projecttaak: genoemden behalve de schrijver, niet als de schrijver de rol `klant` heeft; daarna wie de taak heeft, als dat niet de schrijver is (`migraties/1254-inbox-taak-open.sql:24-29`).
  - De tekst van de opmerking komt niet in de regel (`migraties/1080-inbox.sql:4`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `projectstap`, `projectstap_opmerking`, `project`, `gebruiker`; schrijft `inbox`.
- **Toets:** `inbox/toets.mjs` (regels 71-93, 255).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkbericht_inbox` (geldende versie) | `migraties/1222-mijn-gesprek.sql:26-46` |
| `werkbericht_inbox` (eerste versie) | `migraties/1080-inbox.sql:62-76` |
| `projectstap_opmerking_inbox` (geldende versie) | `migraties/1254-inbox-taak-open.sql:20-31` |
| Triggers | `migraties/1080-inbox.sql:77`, `migraties/1080-inbox.sql:92` |
