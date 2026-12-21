# PRJ-48 Een notitie bewerken of opnieuw laten verwerken

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** je eigen notitie bewerken: is er nog niets uit toegepast, dan gaat hij opnieuw de verwerking in met nieuwe voorstellen; anders verandert alleen de tekst. Een notitie die mislukte of bleef hangen opnieuw laten verwerken.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectnotitie.mjs:124`).
- **Wie:** bewerken: alleen wie de notitie schreef en niet een stuk uit Meetings (`werk/projectnotitie.mjs:224`). Opnieuw: wie de notitie mag zien (`werk/projectnotitie.mjs:237`).
- **Schermen:** Werk, Documentatie, Notitie: knop Bewerken bij je eigen notitie, alleen met verbinding (`werk/scherm.js:4036-4054`); knop Opnieuw bij "Verwerken lukte niet" (`werk/scherm.js:4057`).
- **Routes, functie of taak:** `PUT /api/projectnotitie/:id` (`werk/projectnotitie.mjs:221-233`); `POST /api/projectnotitie/:id/opnieuw` (`werk/projectnotitie.mjs:235-242`).
- **Regels:** bewerken: tekst 1 tot 4000; niet terwijl hij `bezig` is (`werk/projectnotitie.mjs:225-226`); zonder toegepaste voorstellen terug naar `wacht` zonder voorstellen (`werk/projectnotitie.mjs:227-229`). Opnieuw: alleen bij `fout` of `bezig` langer dan 10 minuten (`werk/projectnotitie.mjs:236-238`). Beide wekken de ronde (`werk/projectnotitie.mjs:231`, `werk/projectnotitie.mjs:240`). Audit `projectnotitie.bewerkt`; opnieuw heeft geen audit (`werk/projectnotitie.mjs:230`, `werk/projectnotitie.mjs:235-242`).
- **Gegevens:** schrijft `projectnotitie`, `audit_event`.
- **Toets:** `werk/toets-projectdoc.mjs:414-421`, `werk/toets-projectdoc.mjs:493`; `werk/toets-partner.mjs:171`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectnotitie/:id'`, `'POST /api/projectnotitie/:id/opnieuw'` | `werk/projectnotitie.mjs:221`, `werk/projectnotitie.mjs:235` |
