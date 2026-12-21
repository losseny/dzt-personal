# VND-35 De deelnemerslijst van een training

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de deelnemers uit de schema-mail van een training als lijst (naam en organisatie, per dag en dagdeel). Eerst uit de tekst van de mail; staat de dag daar niet in, dan leest een model het plaatje één keer.
- **Stand in v1:** aan (`dag/routes.mjs:824-842`, `dag/lijst.mjs:1-10`).
- **Wie:** alleen de eigenaar.
- **Schermen:** `#qr?soort=lijst` (`toonLijst`, `app.js:3892`); de regel Deelnemers in de trainingskaart (`app.js:3524-3534`); het plaatje zelf via `GET /api/qr?soort=lijst` (`app.js:3907`).
- **Routes, functie of taak:** `GET /api/lijst?id=&dag=&van=` (`dag/routes.mjs:824`); `leesTabel` (`dag/lijst.mjs:36`), `vraagBeeld` (`dag/lijst.mjs:111`), `keurBeeld` (`dag/lijst.mjs:68`), `maakLijstLezer` (`dag/lijst.mjs:155`), `voorTraining` (`dag/lijst.mjs:93`).
- **Regels:**
  - Dezelfde grenzen als de QR (`dag/routes.mjs:818-830`).
  - Met `van` alleen de groep van die training; middag vanaf 12:00 (`dag/routes.mjs:821`, `dag/routes.mjs:841`).
  - Nooit e-mailadressen bewaren of tonen; alleen in het geheugen per bericht (`dag/lijst.mjs:7-9`).
  - Hooguit `MAX_DEELNEMERS` = 40 (`dag/lijst.mjs:19`). De namen van de trainers staan hard in de code (`dag/lijst.mjs:23`, namen niet overgenomen).
  - Het model zonder gereedschap, het plaatje als base64 (`dag/lijst.mjs:6`).
  - De app haalt de lijst met `fetch` en `no-store`, nooit in de kopie; één nieuwe poging na 3 seconden (`app.js:3510-3521`).
- **Gegevens:** leest de mail via `QR_SQL`; niets bewaard.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/lijst`, `lijstLezer` | `dag/routes.mjs:824`, `dag/routes.mjs:276` |
| `leesTabel`, `keurBeeld`, `vraagBeeld`, `maakLijstLezer` | `dag/lijst.mjs:36-183` |
