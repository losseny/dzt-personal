# UIT-16 De code buiten de machine

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij de eerste back-up van een dag gaat ook een versleuteld pakket met de code naar dezelfde Drive-map: een git-bundel van de hele repo met alle branches, `config.json`, de map `kantoor-kennis` en uit een tweede map de bestanden `CLAUDE.md`, `mail-toets.md` en de map `plannen`.
- **Stand in v1:** aan, als deel van de Drive-kopie (UIT-15).
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de uitkomst staat achter `; code ...` in het veld `drive` van `laatste.json` (`backup.mjs:198`).
- **Routes, functie of taak:** geen route; `codeNaarDrive` (`backup.mjs:212-230`).
- **Regels:**
  - Eén keer per dag: de dag staat in het geheugen van het proces (`codeDag`); na een herstart gaat er die dag nog een kopie met dezelfde naam (`backup.mjs:211`, `backup.mjs:213`, `backup.mjs:226`).
  - De bundel komt van `git bundle create ... --all`; tijdslimiet 5 minuten (`backup.mjs:217`).
  - Een bestand of map die ontbreekt wordt overgeslagen (`backup.mjs:218`).
  - De tweede map is een vaste waarde in het profiel van een gebruiker, te verleggen met `UREN_REGELS_MAP` (`backup.mjs:209`; pad niet overgenomen).
  - Alles gaat in één tar (`tar.exe` van Windows), versleuteld met dezelfde zin, met de naam `dzt_code-<dag>.tar.enc` (`backup.mjs:210`, `backup.mjs:222-224`).
  - Daarna `drive.ruimCodeOp` als die bestaat (`backup.mjs:225`; `drive.mjs:189`).
  - Een fout geeft `fout: ...` terug en maakt de back-up van de database niet ongeldig (`backup.mjs:228`). Een uitkomst `...; code fout: ...` begint niet met `fout`, dus `driveFout` ziet hem niet (`backup.mjs:49`, `backup.mjs:198`).
- **Gegevens:** geen tabellen.
- **Toets:** `toets.mjs:1544` (de code gaat één keer per dag mee, versleuteld, met de git-bundel erin).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `codeNaarDrive`, `codeNaam`, `REGELS_MAP`, `codeDag` | `backup.mjs:212`, `backup.mjs:210`, `backup.mjs:209`, `backup.mjs:211` |
| `ruimCodeOp` | `drive.mjs:189` |
