# Uren: regels en harde grenzen

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Weekslot.** In een ingediende of goedgekeurde week kan geen regel erbij, eruit of worden gewijzigd (`uren.mjs:39-44`, aangeroepen in `uren.mjs:61` en `uren.mjs:106`). Indienen, beoordelen en schrijven in dezelfde week wachten op elkaar via een advisory lock op medewerker en week (`uren.mjs:33-38`).
- **Vergrendeld is vast.** De server weigert een vergrendelde regel (`uren.mjs:105`); de database weigert het ook met de trigger `uur_slot`, behalve als `app.import` op `aan` staat (`migraties/001-basis.sql:78-86`).
- **Goedgekeurd gaat niet meer open.** Terugsturen kan alleen vanuit `ingediend` (`uren.mjs:846`); na goedkeuren kan alleen een correctieregel (`uren.mjs:855-878`).
- **Nooit de eigen week.** Goedkeuren en corrigeren van eigen uren kan alleen de eigenaar (`uren.mjs:771`, `uren.mjs:828`, `uren.mjs:860`).
- **Hooguit 24 uur per dag** per medewerker over alle regels samen (`uren.mjs:63-64`).
- **Gelijktijdig wijzigen.** `PUT` en `DELETE` op een uur vragen `row_version`; een verschil geeft 409 (`server.mjs:709-711`, `server.mjs:722-725`).
- **Idempotentie.** Elke `POST` vraagt een `Idempotency-Key` in de vorm van een UUID (`server.mjs:1139-1141`); dezelfde sleutel met hetzelfde verzoek geeft het eerste antwoord, met een ander verzoek 409 (`server.mjs:1155-1162`). `POST /api/urenvoorbeeld` is uitgezonderd (`server.mjs:1116`).
- **Eén transactie per mutatie.** De route en de audit lopen in één transactie; een fout draait alles terug (`server.mjs:1149-1169`). Hooguit drie mutaties tegelijk, wachten hooguit 60.000 ms (`server.mjs:1127-1131`).
- **Account van de wachtrij.** Een verzoek met de kop `x-dzt-als` wordt geweigerd als een ander account is aangemeld (`server.mjs:1144-1145`).
- **CSRF.** Een `POST` of `PUT` moet JSON zijn en mag geen vreemde herkomst hebben (`server.mjs:1173-1177`).
- **Niet van jou is niet gevonden.** Een uur van een ander geeft 404 in plaats van 403 (`uren.mjs:13`, `uren.mjs:104`).
- **Audit.** Acties die de gelezen code schrijft: `uur.aangemaakt`, `uur.gewijzigd`, `uur.gewist`, `uur.gecorrigeerd`, `week.ingediend`, `week.goedgekeurd`, `week.teruggestuurd`, `week.ingetrokken`, `timer.gestart`, `timer.weggegooid`, `tarief.toegevoegd`, `uurvoorstel.nee`, `agenda.auto_aan`, `agenda.auto_uit`, `<soort>.gekoppeld`, `<soort>.ontkoppeld`, `uren.geimporteerd`, `plek.adres` (vindplaatsen bij de functionaliteiten). Zonder eigen audit-aanroep in de gelezen code: `POST /api/urenpush` (`urenapp/routes.mjs:436-458`), het zetten van `timer.plek` (`urenapp/routes.mjs:314`), het zetten van `rit.reis`, `rit.doel` en `uur.reis_van` (`urenapp/routes.mjs:63`, `urenapp/routes.mjs:69`, `urenapp/routes.mjs:87`), het antwoord `auto` in `uur_assistent` (`uren.mjs:715`, `uren.mjs:975`).
- **Tarieven alleen toevoegen** (`migraties/009-uren-week.sql:63`, `migraties/009-uren-week.sql:76`); een goedgekeurde regel houdt het tarief van het moment van goedkeuren (`uren.mjs:783`).
- **Automaten schrijven alleen wat zeker is**; twijfel blijft een voorstel of vraag (`uren.mjs:541`, `uren.mjs:709`).
- **Privacy.** De herinnering heeft een vaste tekst zonder inhoud (`urenapp/herinnering.mjs:17`). Zeg het geeft het model alleen de zin, de datum en projectnamen met klantnaam (`urenapp/zeg.mjs:13-21`). De kopie op het toestel bevat geen tarieven, bedragen, adressen of accounts van anderen (`urenapp/offline.js:35-42`). Privétitels uit de agenda worden nooit een voorstel (`uren.mjs:135`, `uren.mjs:146`). Het adres van een plek gaat niet terug naar het scherm (`urenapp/routes.mjs:426`).
- **Alleen de eigen agenda.** Een agenda telt alleen als het adres dat van de gebruiker is (`uren.mjs:415`).

## Ingang voor het vervolgonderzoek: de mutatielaag

Geldt voor alle schrijvende functionaliteiten.

| Functie of onderdeel | Bestand en regel |
|---|---|
| `muteer`, `mutatieBeurt`, `csrf`, `audit`, `vlag`, `mag`, `rechtenNa` | `server.mjs:1134`, `server.mjs:1127`, `server.mjs:1173`, `hulp.mjs:18`, `hulp.mjs:33`, `hulp.mjs:11`, `hulp.mjs:59` |
