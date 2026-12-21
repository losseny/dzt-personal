# VSL-13 De uitkomst van een stemnotitie opvragen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laptop vraagt per notitie de stand op, met de klant als die gekoppeld of voorgesteld is, voor de melding op de laptop.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** alleen het toestel dat de notitie stuurde (`stemnotitie/routes.mjs:62`); dezelfde sleutelcontrole als VSL-12 (`server.mjs:1468-1469`).
- **Schermen:** geen scherm (laptopapp, VSL-10).
- **Routes, functie of taak:** `GET /api/stemnotitie/:uuid` vóór de identiteit (`server.mjs:1471`); `status` (`stemnotitie/routes.mjs:58-65`).
- **Regels:** een ongeldige uuid of een notitie van een ander toestel geeft 404 (`stemnotitie/routes.mjs:59`, `stemnotitie/routes.mjs:63`). Het antwoord bevat `status`, `notitie_id`, `klant` (de klant van de notitie) en `voorstel` (de voorgestelde klant) (`stemnotitie/routes.mjs:60-62`). Bij `gemarkeerd` alleen status en notitie-id, zonder klantnaam (`stemnotitie/routes.mjs:64`). Ook deze vraag telt mee in de rem van 120 per uur (`stemnotitie/routes.mjs:34-36`).
- **Gegevens:** leest `stem_notitie`, `notitie`, `klant`.
- **Toets:** `stemnotitie/toets.mjs:135` (gemarkeerd: melding zonder klantnaam).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `status` | `stemnotitie/routes.mjs:58` |
| Route | `server.mjs:1471` |
