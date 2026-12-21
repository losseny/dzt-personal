# VSL-03 De klant bij een Wispr-notitie

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de Wispr-lezer zoekt het project bij een meeting alleen aan de titel. Is er geen zeker project, dan krijgt de notitie geen project en wacht ze tot de eigenaar zelf de klant kiest.
- **Stand in v1:** flag `wispr` (true), als deel van VSL-02. `[gecontroleerd]`.
- **Wie:** het systeem, op naam van de eigenaar.
- **Schermen:** geen eigen scherm; de klant kiezen gebeurt in de notitie (module `notities`).
- **Routes, functie of taak:** `projectUitTitel(db, eigenaar.id, titel)` uit `uren.mjs:217` (`wispr/lezer.mjs:134`), binnen de taak `wispr`.
- **Regels:** alleen de titel telt; de deelnemerslijst van Wispr wordt niet gebruikt (`wispr/lezer.mjs:132`). Een kale titel ("Meeting") of een deeltekst van een uurnotitie koppelt nooit (commentaar van 12 november 2026, `wispr/lezer.mjs:133`); hoe `projectUitTitel` dat doet, is niet gelezen `[onbekend]`. Met een project gaat de notitie met `ai_rv` en `ai_op` leeg in; zonder project met `ai_rv = 1` en `ai_op = now()`, zodat het dossier hem overslaat tot de klant gekozen is (`wispr/lezer.mjs:138-140`, `wispr/lezer.mjs:14-15`). Het aantal notities zonder klant staat in `zonderKlant` van de uitkomst (`wispr/lezer.mjs:147`). De notitie krijgt geen `klant_id`; de klant volgt uit het project (`wispr/lezer.mjs:139`, `verslag/verslag.mjs:236`).
- **Gegevens:** schrijft `notitie.project_id`, `notitie.ai_rv`, `notitie.ai_op`.
- **Toets:** `wispr/toets.mjs:77-88` (kale titel en deeltekst), `wispr/toets.mjs:108` (het dossier pakt alleen notities met klant).
- **Zekerheid:** `[gecontroleerd]` voor de lezer; `[onbekend]` voor de herkenning binnen `projectUitTitel` (module `uren`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Aanroep `projectUitTitel` | `wispr/lezer.mjs:134` |
| `projectUitTitel` | `uren.mjs:217` |
| De notitie zonder klant laten wachten | `wispr/lezer.mjs:138-140` |
