# PRJ-09 Projecten samenvoegen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een project gaat op in een ander lopend project van dezelfde klant. Fases, taken, tickets, documentatie, rapporten en elke andere tabel met een verwijzing naar het project verhuizen; het oude project wordt gearchiveerd met "(samengevoegd in N)" in de naam. Er wordt niets verwijderd.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:572`).
- **Wie:** alleen de eigenaar (`isBaas`: `cc.eigenaar` en het e-mailadres van de eigenaar, `werk/projecten.mjs:183`, `werk/projecten.mjs:573`).
- **Schermen:** Werk, projectpagina, onder Meer de knop Samenvoegen, alleen als er een project is om in op te gaan (`werk/scherm.js:2222`, `samenvoegBlad`, `werk/scherm.js:4362-4370`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/samenvoegen` (`werk/projecten.mjs:571-578`), met `voegSamen` (`werk/dubbel.mjs:35-67`).
- **Regels:**
  - Niet in zichzelf; beide projecten bestaan, van dezelfde klant en actief (`werk/dubbel.mjs:36-41`).
  - Niet als het oude project aan Harvest hangt, of uren, facturen of een oplevering heeft (`werk/dubbel.mjs:24-25`, `werk/dubbel.mjs:42-43`).
  - Fases en taken zonder fase krijgen nummers achter die van het doel (`werk/dubbel.mjs:49-55`); urentaken die het doel nog niet heeft komen erbij (`werk/dubbel.mjs:46-48`); de rest volgt de verwijzingen in de database waarop de app UPDATE-recht heeft, dus het projectlog blijft bij het oude project (`werk/dubbel.mjs:56-63`).
  - Audit `project.samengevoegd` met de tellingen (`werk/projecten.mjs:576`).
- **Gegevens:** schrijft `project`, `project_taak`, `projectfase`, `projectstap` en elke tabel met een verwijzing naar `project` waarop UPDATE mag.
- **Toets:** `werk/toets-nieuwproject.mjs:70-86`.
- **Zekerheid:** `[gecontroleerd]`; welke tabellen precies meegaan hangt af van de rechten in de database en is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/samenvoegen'`, `voegSamen`, `NIET_MEE` | `werk/projecten.mjs:571`, `werk/dubbel.mjs:35`, `werk/dubbel.mjs:25` |
| `samenvoegBlad` | `werk/scherm.js:4362` |
