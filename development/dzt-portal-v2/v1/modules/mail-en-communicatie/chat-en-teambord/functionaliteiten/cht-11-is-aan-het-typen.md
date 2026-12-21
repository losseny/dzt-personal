# CHT-11 Is aan het typen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie in een gesprek typt, verschijnt bij de anderen als "<voornaam> typt…".
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek.
- **Schermen:** de regel onder het gesprek (`werk/scherm.js:4472`, `werk/scherm.js:4592`, `werk/scherm.js:4640`); het schrijfvak meldt het typen (`werk/scherm.js:4538-4541`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ typt: true }` (`chat/routes.mjs:268-276`); `typt` in het antwoord van `GET /api/chat/:id` (`chat/routes.mjs:99`, `chat/routes.mjs:202`, `chat/routes.mjs:211`).
- **Regels:**
  - Het verzoek bevat alleen `typt` (`chat/routes.mjs:270`).
  - Alleen in het geheugen van het proces (`typen`, `chat/routes.mjs:97-98`), hooguit `TYPT_MS` (6000 ms) na de laatste melding (`chat/routes.mjs:28`, `chat/routes.mjs:273`); geen database, geen audit (`chat/routes.mjs:268`).
  - Opgeslagen is de voornaam (`chat/routes.mjs:273`); de aanvrager ziet zichzelf niet (`chat/routes.mjs:99`).
  - Wie een bericht plaatst, valt eruit (`chat/routes.mjs:293`).
  - Het scherm meldt hooguit eens per 3000 ms en alleen als het veld tekst heeft (`werk/scherm.js:4540`).
  - Na een herstart van de server is alles weg (`chat/routes.mjs:97`).
- **Gegevens:** geen tabel; leest `gebruiker.naam`.
- **Toets:** `chat/toets.mjs:270`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `typen`, `typtNu` | `chat/routes.mjs:98-99` |
| `chatTypt` | `werk/scherm.js:4472` |
