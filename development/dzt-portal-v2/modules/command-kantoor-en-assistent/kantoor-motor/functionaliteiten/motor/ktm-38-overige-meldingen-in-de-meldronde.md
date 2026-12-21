# KTM-38 Overige meldingen in de meldronde

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** dezelfde meldronde meldt ook een leveranciersofferte op een eigen aanvraag, een offerteaanvraag van een klant, een klaargezette offertewijziging en één keer per werkdag de offertedossiers die vandaag aandacht vragen. De inhoud daarvan hoort bij de module Kantoor-hulp; hier staat alleen wat de motor doet.
- **Stand in v1:** de offertemelding achter `kantoor.offerte` (beginwaarde false, `migraties/507-kantoor-offerte.sql:8`; `kantoor/motor.mjs:1122`); de prijsaanvraag zolang het recht `prijsaanvraag` van de secretaris niet uit staat (`kantoor/motor.mjs:1134-1135`); offertewijziging en dossier zonder eigen flag (`kantoor/motor.mjs:1143-1161`). De pushes (`kantoor.push.offerte`, `cc.push.opvolging`) gaan niet: `server.mjs` geeft `push: null` mee (`server.mjs:1814-1816`, `kantoor/motor.mjs:1128`, `kantoor/motor.mjs:1153`). `[gecontroleerd]`
- **Wie:** het systeem.
- **Schermen:** het gesprek van de secretaris.
- **Routes, functie of taak:** `meldRonde` (`kantoor/motor.mjs:1120-1161`); `pushDennie` en `pushOfferte` (`kantoor/motor.mjs:1165-1181`).
- **Regels:** één melding per gesprek en versie, per aanvraag, per offertewijziging en per dag (`kantoor_gemeld`, `kantoor/motor.mjs:1124`, `kantoor/motor.mjs:1136`, `kantoor/motor.mjs:1146`, `kantoor/motor.mjs:1158`). Offertewijzigingen van de laatste zeven dagen (`kantoor/motor.mjs:1144-1145`). De dossiermelding alleen op een werkdag vanaf `STIL_VOOR` = 8 uur (`kantoor/motor.mjs:1155-1156`, `push.mjs:16`). Een push zou alleen naar de eigen toestellen gaan, niet in de rust, met afgekapte titel en regel (`kantoor/motor.mjs:1170-1181`).
- **Gegevens:** schrijft `kantoor_gemeld` (soorten `offerte`, `prijsaanvraag`, `offertewijziging`, `dossier`), `kantoor_bericht`; leest `mail_actie`, `mail_threads`, `push_toestel`.
- **Toets:** `kantoor/toets-offerte.mjs`, `kantoor/toets-prijsaanvraag.mjs`, `kantoor/toets-dossier.mjs` (module Kantoor-hulp; niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de motor; wat `zoekOffertesBinnen`, `zoekAanvragen` en `dossierRonde` doen staat in Kantoor-hulp.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| offerteblok, aanvraagblok, wijzigingsblok, dossierblok in `meldRonde`, `pushDennie` | `kantoor/motor.mjs:1121`, `kantoor/motor.mjs:1133`, `kantoor/motor.mjs:1143`, `kantoor/motor.mjs:1152`, `kantoor/motor.mjs:1171` |
