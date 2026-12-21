# PUI-03 Bijwerken uit de sheet

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal leest het ingestelde tabblad van de Google Sheet en voegt de items per sleutel samen met wat er al staat.
- **Stand in v1:** achter de flag `voortgang` (true); geweigerd zodra het project plekken in Documentatie heeft (409, `voortgang/routes.mjs:188`). `[gecontroleerd]`.
- **Wie:** de eigenaar of de projectleider (`voortgang/routes.mjs:187`).
- **Schermen:** knop Bijwerken uit sheet in het vak Voortgang, alleen met een sheet en zonder plekken (`werk/scherm.js:3694`); het scherm wacht hooguit 120000 ms (`werk/scherm.js:3690`).
- **Routes, functie of taak:** `POST /api/voortgang/:id/bijwerken` (`voortgang/routes.mjs:184-195`); `leesSheet` (`voortgang/routes.mjs:62-77`), `rijenUitBlad` (`voortgang/voortgang.mjs:40-67`), `voegSamen` (`voortgang/routes.mjs:80-105`). Ook de dagronde gebruikt dit (PUI-06).
- **Regels:**
  - De sheet wordt als xlsx geëxporteerd via de Drive-API met de sleutel `google-drive-lezen`, met een wachttijd van 60000 ms en hooguit 8000000 bytes (`voortgang/routes.mjs:23-24`, `voortgang/routes.mjs:62-74`).
  - Fouten krijgen een code: `geen_toestemming`, `niet_gevonden`, `drive_fout`, `geen_kopregel`, `geen_tabblad`, `onleesbaar` (`voortgang/routes.mjs:64-76`, `voortgang/voortgang.mjs:43`). De code gaat buiten de transactie in `voortgang_bron.fout` (`voortgang/routes.mjs:151`).
  - De kopregel is de eerste rij met een cel `#`, `id`, `nr` of `no` en een naamkolom; kolommen worden op de koptekst herkend, de eerste passende wint (`voortgang/voortgang.mjs:16-25`, `voortgang/voortgang.mjs:41-49`).
  - Een rij zonder sleutel of naam telt niet; een dubbele sleutel telt alleen de eerste keer en het aantal dubbele gaat terug (`voortgang/voortgang.mjs:57-58`, `voortgang/routes.mjs:194`). Een sleutel `1.0` wordt `1` (`voortgang/voortgang.mjs:56`).
  - De stand komt uit de kolom Status met vaste woorden; zonder die kolom: diagnose OK is ok, diagnose of actie ingevuld is bezig, anders open (`voortgang/voortgang.mjs:28-34`, `voortgang/voortgang.mjs:62`).
  - Hooguit 2000 items; tekst wordt per veld afgekapt (`voortgang/voortgang.mjs:13-14`, `voortgang/voortgang.mjs:65`).
  - Samenvoegen: nieuw wordt ingevoegd, gewijzigd bijgewerkt, wat niet meer in de sheet staat krijgt `in_bron = false`; er wordt niets gewist (`voortgang/routes.mjs:80-104`).
  - Audit `voortgang.bijgewerkt` met de tellingen (`voortgang/routes.mjs:193`).
- **Gegevens:** schrijft `voortgang_rij`, `voortgang_bron` (`gelezen_op`, `fout`); leest `projectdoc_punt`.
- **Toets:** `voortgang/toets.mjs:11-55` (puur), `voortgang/toets.mjs:123`, `voortgang/toets.mjs:140`.
- **Zekerheid:** `[gecontroleerd]`; `leesXlsx` (`werk/engineering.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/voortgang/:id/bijwerken'`, `leesSheet`, `voegSamen`, `metFout` | `voortgang/routes.mjs:184`, `voortgang/routes.mjs:62`, `voortgang/routes.mjs:80`, `voortgang/routes.mjs:151` |
| `rijenUitBlad`, `standUit`, `KOLOM` | `voortgang/voortgang.mjs:40`, `voortgang/voortgang.mjs:28`, `voortgang/voortgang.mjs:16` |
