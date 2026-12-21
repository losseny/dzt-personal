# DEL-10 Opnieuw laten voorstellen

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** mislukte het voorstel, of blijft een bericht lang op bezig staan, dan zet de eigenaar het terug in de rij voor een nieuw voorstel.
- **Stand in v1:** aan; geen flag in de code (`deel/routes.mjs:133-139`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`deel/routes.mjs:134`).
- **Schermen:** Werk, `#gedeeld`, knop Opnieuw bij een bericht op `fout` of dat hangt (`werk/scherm.js:962-964`).
- **Routes, functie of taak:** `POST /api/gedeeld/:id/opnieuw` (`deel/routes.mjs:133-139`).
- **Regels:**
  - Alleen bij `fout`, of bij `bezig` met `bezig_op` meer dan tien minuten geleden; anders 409 "alleen een bericht dat mislukte of bleef hangen" (`deel/routes.mjs:83`, `deel/routes.mjs:136`, `deel/toets.mjs:130-138`).
  - Het bericht krijgt `wacht`; `fout_code`, `voorstel` en `bezig_op` worden leeg (`deel/routes.mjs:137`).
  - De route wekt de taak `deel` niet en schrijft geen audit (`deel/routes.mjs:133-139`); het bericht wacht op de volgende ronde van de taak (`server.mjs:2307`) of op een wekker van een ander bericht.
- **Gegevens:** schrijft `deelbericht`.
- **Toets:** `deel/toets.mjs:130-138`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gedeeld/:id/opnieuw'` | `deel/routes.mjs:133` |
| `rij` (met `hangt`) | `deel/routes.mjs:82` |
