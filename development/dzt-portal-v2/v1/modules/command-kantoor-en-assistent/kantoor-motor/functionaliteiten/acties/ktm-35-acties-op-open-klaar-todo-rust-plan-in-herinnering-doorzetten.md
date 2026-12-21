# KTM-35 Acties op Open: klaar, todo, rust, plan in, herinnering en doorzetten

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat een vast werkwoord of een actiepunt uit notities voorstelt, voert het Kantoor na Ja uit via de bestaande route van een andere module: een mail op Klaar in DZT Mail, een todo op Done of een nieuwe todo, een zaak laten rusten op Open, een werkblok in de agenda, een herinneringsconcept bij Je wacht op, een ticket doorzetten, of Zoek uit starten.
- **Stand in v1:** aan als `intern` is aangesloten; anders een vaste zin "niet aangesloten" (`kantoor/motor.mjs:671`, `kantoor/motor.mjs:685`, `kantoor/motor.mjs:696`, `kantoor/motor.mjs:723`, `kantoor/motor.mjs:735`). `[gecontroleerd]`
- **Wie:** alleen voorstellen die de code op een rij maakte (`KIES_SOORTEN`, `kantoor/kern.mjs:622`); Ja van de eigenaar.
- **Schermen:** het gesprek met Chief.
- **Routes, functie of taak:** `doeZelf` takken `klaar` (`kantoor/motor.mjs:578-591`, `POST /api/v1/threads/:id/done`), `todoklaar` (`kantoor/motor.mjs:670-682`, `POST /api/todo`), `todo` (`kantoor/motor.mjs:684-694`, `POST /api/todo {actie: 'nieuw'}`), `doorzetten` (`kantoor/motor.mjs:695-705`, `POST /api/doorzetten`), `rust` (`kantoor/motor.mjs:722-733`, `POST /api/open`), `zoekuit` (`kantoor/motor.mjs:734-745`, `POST /api/kantoor`), `planin` en `herinner_wacht` (`kantoor/motor.mjs:746-766`, `POST /api/v1/werkblok` en `POST /api/v1/threads/:id/herinnering`).
- **Regels:** Klaar alleen met de versie uit het voorstel; `done:false` is geen succes (`kantoor/motor.mjs:580-587`). Een todo die al dicht stond telt als gelukt (`kantoor/motor.mjs:678-679`). Een werkblok komt onder voorbehoud, zonder genodigden; een bezet moment geeft een vaste zin (`kantoor/motor.mjs:749-761`). Elke schrijfactie naar DZT Mail heeft een vaste sleutel per voorstel (`kantoor/motor.mjs:580`, `kantoor/motor.mjs:751-752`). Doorzetten: titel 1 tot 200 en tekst hooguit 1800 tekens bij Aanpassen, alleen naar de drie ticketcollega's (`kantoor/kern.mjs:747-753`). Een nieuwe todo: naam 3 tot 200 tekens (`kantoor/kern.mjs:742-745`). In het log alleen ids en codes (`kantoor/motor.mjs:667-669`).
- **Gegevens:** via de routes van Vandaag en dag, Mail en communicatie en Notion; geen eigen tabel.
- **Toets:** `kantoor/toets-werkwoord.mjs:182`.
- **Zekerheid:** `[gecontroleerd]` voor het Kantoor-deel; wat de aangeroepen routes doen staat in hun eigen modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `doeZelf` takken `klaar`, `todoklaar`, `todo`, `doorzetten`, `taakmail`, `rust`, `zoekuit`, `planin` | `kantoor/motor.mjs:578`, `kantoor/motor.mjs:670`, `kantoor/motor.mjs:684`, `kantoor/motor.mjs:695`, `kantoor/motor.mjs:708`, `kantoor/motor.mjs:722`, `kantoor/motor.mjs:734`, `kantoor/motor.mjs:746` |
