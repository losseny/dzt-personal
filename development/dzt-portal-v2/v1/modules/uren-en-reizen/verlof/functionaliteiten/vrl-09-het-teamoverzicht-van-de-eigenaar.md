# VRL-09 Het teamoverzicht van de eigenaar

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet per jaar een tabel van iedereen met een HR-map: recht, opgenomen, ingepland, over en saldo. Een tik op een rij opent het overzicht van die persoon (VRL-10).
- **Stand in v1:** flag `verlof` (true).
- **Wie:** alleen de eigenaar (`verlof/routes.mjs:184`).
- **Schermen:** Uren-app › Verlof, blok "Team <jaar>" (`urenapp/urenapp.js:1590-1594`). De jaarkiezer staat bij dit blok alleen als de eigenaar zelf geen HR-map heeft (`urenapp/urenapp.js:1590`); anders bij "Mijn verlof".
- **Routes, functie of taak:** `GET /api/verlof`, het veld `mensen` voor de eigenaar (`verlof/routes.mjs:185-190`).
- **Regels:** `mensen` = alle actieve HR-mappen met een gekoppeld account, op naam (`verlof/routes.mjs:187`). Per persoon het jaaroverzicht uit dezelfde rekenregel (`verlof/routes.mjs:189-190`, VRL-02). De route leest daarvoor alle rijen van `verlof` (`verlof/routes.mjs:188`). Zonder contracturen toont het scherm "geen contract" in plaats van het recht (`urenapp/urenapp.js:1593`).
- **Gegevens:** leest `hr_medewerker`, `verlof`.
- **Toets:** `verlof/toets.mjs:136-141` (het team ziet geen `mensen`; de eigenaar wel). `[onbekend]` of de inhoud van `mensen` apart getoetst wordt; in de gelezen kopregels niet gezien.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mensen` in `'GET /api/verlof'`, `MEDEWERKER` | `verlof/routes.mjs:187-190`, `verlof/routes.mjs:137` |
| Tabel Team | `urenapp/urenapp.js:1591` |
