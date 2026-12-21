# PRJ-21 Een taak toevoegen (+ Taak)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een projecttaak achteraan een fase of in Zonder fase zetten, met een tekst en optioneel bespreken met de klant. Van buiten (Claude) ook met een bron en extern id en een eigenaar zonder account.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:179`, `werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`, of een partner op zijn eigen project zonder extern id of `eigenaar_naam` (`werk/projecten.mjs:807-811`). Via Claude met `taak_aanmaken` (`urenmcp/mcp.mjs:858`).
- **Schermen:** Werk, projectpagina, het veld "+ Taak toevoegen" onder elke open fase en onder Zonder fase: typen en Enter, de cursor blijft in het veld (`nieuweTaak`, `werk/scherm.js:4131-4141`, `werk/scherm.js:2167`, `werk/scherm.js:2240`). Ook bij het toepassen van een voorstel uit een notitie (`werk/scherm.js:4017`; zie PRJ-47).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/stappen` (`werk/projecten.mjs:806-832`).
- **Regels:**
  - `extern_bron` en `extern_id` samen en volgens een vast patroon (`werk/projecten.mjs:173`, `werk/projecten.mjs:812`); `eigenaar_naam` 1 tot 80 tekens (`werk/projecten.mjs:813`); tekst 1 tot 500 (`werk/projecten.mjs:814`); `bespreek_tekst` hooguit 300 (`werk/projecten.mjs:824`).
  - De fase hoort bij dit project of is null; het project is niet afgerond (`werk/projecten.mjs:815-820`).
  - Het nummer in de fase komt uit `volgendNr` onder één slot per project; hooguit 999 (`werk/projecttaken.mjs:24-27`, `werk/projecten.mjs:821-822`).
  - De taak krijgt bron `hand`; de sleutel `PRO-<n>` komt uit een trigger in de database (`werk/projecten.mjs:825-826`, `migraties/1164-projectstap-nummer-wacht-tags.sql:23-36`). Dezelfde bron en extern id een tweede keer botst op een unieke index (`migraties/1175-projecttaak-extern.sql:12`).
  - Audit `projectstap.nieuw` (`werk/projecten.mjs:830`).
- **Gegevens:** schrijft `projectstap`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:563` (blok projectsoort en taken); `werk/toets-partner.mjs`; `urenmcp/toets.mjs:541`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/stappen'`, `volgendNr` | `werk/projecten.mjs:806`, `werk/projecttaken.mjs:24` |
| `nieuweTaak` | `werk/scherm.js:4131` |
| trigger `projectstap_nummer` | `migraties/1164-projectstap-nummer-wacht-tags.sql:26-36` |
