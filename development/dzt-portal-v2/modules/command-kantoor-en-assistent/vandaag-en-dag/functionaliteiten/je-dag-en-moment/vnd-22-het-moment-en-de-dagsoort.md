# VND-22 Het moment van de dag en de dagsoort

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de agenda van vandaag bepaalt de code de soort dag (kantoor, klant, training, reis of vrij) en het moment nu (bijvoorbeeld ochtend, nasport, onderweg, afronden, werkblok, meeting, lunch, afsluiten, avond, rustig). Op maandag ook de soort van elke werkdag van de week. Hierop draaien de opening van Chief en de bundels.
- **Stand in v1:** aan, regel zonder AI (`vandaag/moment.mjs:1-11`).
- **Wie:** alleen de eigenaar, anders 404 (`dag/routes.mjs:477`). Het agent-account mag de route lezen (`server.mjs:380`).
- **Schermen:** het startscherm (`app.js:6978-6996`); Je dag (`app.js:3636`); de bundels (`server.mjs:1680`); MCP `dag_lezen` (`mcp-tools.mjs:90-99`).
- **Routes, functie of taak:** `GET /api/moment` (`dag/routes.mjs:850`, `momentVan` `dag/routes.mjs:476-493`); `kiesMoment` (`vandaag/moment.mjs:183`), `dagsoort` (`vandaag/moment.mjs:72`), `lees` (`vandaag/moment.mjs:54`), `weekVan` (`vandaag/moment.mjs:91`), `morgenVan` (`vandaag/moment.mjs:170`).
- **Regels:**
  - Afgezegd of geweigerd telt niet; een rooster-item van een collega of een item van DZT Mail zegt niets over de dag (`vandaag/moment.mjs:56-60`, `dag/routes.mjs:466-469`).
  - Dagsoort, in deze volgorde: vrij (afwezig, vakantie), training (ook een training van drie uur of meer), reis (vlucht, of hotel zonder werk), weekend of feestdag, klant (afspraak op een plek of reisblok overdag), kantoor (`vandaag/moment.mjs:72-86`).
  - Een agenda-item wint van een tijdvenster; bij twijfel `rustig` (`vandaag/moment.mjs:7-10`, `vandaag/moment.mjs:204-266`).
  - Tijdvensters: nacht vóór 06:00 `rustig`, na 19:00 `avond`, na 17:00 of na de laatste afspraak vanaf 16:00 `afsluiten`, 12:00-14:00 zonder afspraak `lunch`, tot 10:30 na het sporten `nasport` (`vandaag/moment.mjs:208-265`).
  - Een reisblok direct na een afspraak op locatie is eerst `afronden` (`vandaag/moment.mjs:213-221`).
  - Onderweg zonder reisblok: vanaf de vertrektijd uit de laatste `/api/dag` tot de afspraak (`vandaag/moment.mjs:244-247`, `dag/routes.mjs:481`).
  - Privé (sport, privé-afspraak) bepaalt wel het moment maar zijn titel komt nooit mee (`vandaag/moment.mjs:11`, `vandaag/moment.mjs:205-206`).
  - Agenda niet gelezen: moment `rustig` met `niet: ['agenda']` (`dag/routes.mjs:479`).
  - Terug naar kantoor krijgt het bedrijfsadres uit de instelling `bedrijf` als plek, nooit een huisadres (`dag/routes.mjs:486-490`).
  - De vensters en woordenlijsten staan in de code (`vandaag/moment.mjs:20-31`); een vlucht alleen op een vluchtnummer of "flight to" (`vandaag/moment.mjs:26-28`).
- **Gegevens:** leest `gebruiker`, `instelling`; agenda via Google ([VND-54](../agenda/vnd-54-de-agenda-lezen.md)).
- **Toets:** `vandaag/toets-moment.mjs:28`, `vandaag/toets-moment.mjs:41`, `vandaag/toets-moment.mjs:118`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `soortVan`, `lees`, `dagsoort`, `weekVan` | `vandaag/moment.mjs:34-91` |
| `kiesMoment`, `morgenVan` | `vandaag/moment.mjs:170-267` |
| `momentVan`, `momentOpties` | `dag/routes.mjs:466-493` |
