# VRL-10 Het overzicht van één medewerker

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar opent van één medewerker het jaaroverzicht en de geschiedenis van zijn aanvragen.
- **Stand in v1:** flag `verlof` (true).
- **Wie:** alleen de eigenaar (`verlof/routes.mjs:179`).
- **Schermen:** Uren-app › Verlof › Team, een tik op een rij opent het venster `vPersoon` met de tegels, de geschiedenis zonder knoppen en een hint als er geen contracturen in HR staan (`urenapp/urenapp.js:1567-1572`, `urenapp/urenapp.js:1592`).
- **Routes, functie of taak:** `GET /api/verlof?wie=<gebruiker_id>&jaar=<jaar>` (`verlof/routes.mjs:178-182`).
- **Regels:** `wie` is een getal van hooguit negen cijfers en de vrager is de eigenaar, anders 404 (`verlof/routes.mjs:179`). Zonder actieve HR-map voor die gebruiker 404 (`verlof/routes.mjs:180`, `verlof/routes.mjs:145`). Het antwoord heeft dezelfde vorm als het eigen overzicht, met `eigenaar: true` en `wie` (`verlof/routes.mjs:181`). De notitie van elke rij gaat mee (`verlof/routes.mjs:135-136`).
- **Gegevens:** leest `hr_medewerker`, `verlof`, `uur`.
- **Toets:** `verlof/toets.mjs:122` (een ander overzicht niet); `verlof/toets.mjs:141` (de eigenaar ziet één persoon per jaar).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `wie` in `'GET /api/verlof'` | `verlof/routes.mjs:178` |
| `vPersoon` | `urenapp/urenapp.js:1567` |
