# CAR-08 Factuurvoorstel: termijnen en meerwerk

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met één klik maakt het systeem een conceptfactuur voor een contract met alle begonnen termijnen zonder factuur en het meerwerk van afgelopen periodes waarvan alle uren zijn goedgekeurd.
- **Stand in v1:** aan (`care.mjs:232-256`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`care.mjs:234`).
- **Schermen:** Facturen, Care-contracten, knop Voorstel; daarna opent de factuur (`sales/schermen.js:1832-1836`, `sales/schermen.js:1847`). Een melding als er meerwerkregels zonder verkooptarief zijn overgeslagen (`sales/schermen.js:1834`).
- **Routes, functie of taak:** `POST /api/care/:id/voorstel` (`care.mjs:233`).
- **Regels:** twee voorstellen voor hetzelfde contract lopen na elkaar via `pg_advisory_xact_lock(4021, id)` (`care.mjs:236`). Niets te factureren geeft 409, met de namen van de periodes die op goedkeuring wachten (`care.mjs:238`). De factuur gaat naar `factuur_klant_id` of anders naar de klant van het contract, met de btw-behandeling van die klant (`care.mjs:239-242`). Per termijn een regel met bron `termijn`, de omschrijving, de naam van de periode en de inbegrepen uren, het bedrag per periode, `care_contract_id` en `care_van` (`care.mjs:244-247`). Per meerwerkuur een regel met bron `uur`, volgorde vanaf 100, de minuten boven de bundel, het verkooptarief en het bedrag (`bedragVan`, `facturen.mjs:90`) (`care.mjs:249-253`). Een uur zonder verkooptarief wordt overgeslagen en geteld (`care.mjs:250`). Omschrijvingen worden op 500 tekens afgekapt (`care.mjs:246`, `care.mjs:252`). Een termijn kan per contract en periode maar één niet-vrije regel hebben (`migraties/023-care-contracten.sql:23`). Audit `factuur.concept` (`care.mjs:254`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`; leest `care_contract`, `klant`, `uur`, `taak`.
- **Toets:** `toets.mjs:854-859`, `toets.mjs:867` (na annuleren weer open), `toets.mjs:879`.
- **Zekerheid:** `[gecontroleerd]`; wat er na het concept met de factuur gebeurt, hoort bij de module facturen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/care/:id/voorstel'`, `teFactureren` | `care.mjs:233`, `care.mjs:57` |
| Unieke reservering | `migraties/023-care-contracten.sql:20-23` |
