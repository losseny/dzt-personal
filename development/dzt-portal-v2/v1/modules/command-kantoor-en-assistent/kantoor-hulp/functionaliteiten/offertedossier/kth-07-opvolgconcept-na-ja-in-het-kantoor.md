# KTH-07 Opvolgconcept na Ja in het Kantoor

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een voorstel in het Kantoor van de soort `opvolgconcept` (met een eventueel aangepaste tekst) zet na Ja van de eigenaar één opvolgmail als concept in het gesprek met de leverancier, dit keer ook in Gmail.
- **Stand in v1:** de afhandeling staat aan (`kantoor/motor.mjs:641-645`); een voorstel van deze soort heeft altijd een knop (`ALTIJD_KNOP`, `kantoor/motor.mjs:451`). Welke code zo'n voorstel in productie aanmaakt, is in de gelezen code niet gevonden: alleen de toets maakt er een (`kantoor/toets-dossier.mjs:114-116`) `[onbekend]`.
- **Wie:** de eigenaar, via de knop Ja in het Kantoor (`POST /api/kantoor`, `kantoor/routes.mjs:495`, `kantoor/routes.mjs:511`).
- **Schermen:** het Kantoor in Command; de tekst van de knop "Ja, zet opvolgmail klaar" en het blok "Opvolgmail aan … over …" staan in `app.js:10479` en `app.js:10463`; het veld Tekst bij Aanpassen in `app.js:10311` (module kantoor-motor).
- **Routes, functie of taak:** `POST /api/kantoor` met `{ doe }` of `{ doe, aangepast }` (`kantoor/routes.mjs:130-170`, module kantoor-motor) → `doeZelf` → `maakOpvolgconcept` zonder `voorstel` (`kantoor/motor.mjs:642`, `kantoor/dossier.mjs:149`).
- **Regels:** dezelfde poorten als KTH-06: alleen op `wacht`, nooit een tweede concept, sleutel per inkoopvraag en tekst (`kantoor/dossier.mjs:155-162`). Zonder `voorstel` gaat het concept ook naar Gmail (`POST /api/v1/drafts/:id/gmail`, `kantoor/dossier.mjs:169`) en telt het pas als gelukt als het in Gmail de huidige versie is (`kantoor/dossier.mjs:171`). De gebruiker krijgt een vaste zin per uitkomst (`kantoor/dossier.mjs:175-178`). Met Aanpassen mag alleen het veld `tekst` veranderen (`kantoor/kern.mjs:690`). Bij Nee zet het Kantoor `opvolg_code` van `voorstel` op `nee` (`kantoor/routes.mjs:140`).
- **Gegevens:** leest en schrijft `offerte_inkoop.opvolg_code`; maakt een concept via DZT Mail.
- **Toets:** `kantoor/toets-dossier.mjs:114-120`.
- **Zekerheid:** `[gecontroleerd]` voor de afhandeling; de bron van het voorstel `[onbekend]`. De waarde `voorstel` in `opvolg_code` wordt door geen gelezen code geschreven (zie [knelpunten](../../knelpunten.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `doeZelf`, tak `opvolgconcept` | `kantoor/motor.mjs:641` |
| `beslis` | `kantoor/routes.mjs:130` |
| `ALTIJD_KNOP`, `magKnop` | `kantoor/motor.mjs:451`, `kantoor/motor.mjs:452` |
