# HAR-18 De punten voor de overgang

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de vier punten van de overstapcheck die advies zijn en niet blokkeren: of iedereen een keer is ingelogd, of de Harvest-uren zijn ingelezen, of er al uren direct in het portaal worden geschreven en of de doorbelastingstarieven er zijn.
- **Stand in v1:** aan, als deel van `GET /api/overstap` (HAR-16).
- **Wie:** zoals HAR-16.
- **Schermen:** het blok Overstap (HAR-19).
- **Routes, functie of taak:** `GET /api/overstap` (`overstap.mjs:12`), deel: de punten `accounts`, `harvest`, `eigen_uren`, `doorbelasten`.
- **Regels:**
  - `accounts`: actieve accounts, behalve de rol `agent`, zonder koppeling met Access en zonder koppeling met Google; de namen staan als voorbeelden (`overstap.mjs:47-49`).
  - `harvest`: de laatste datum en het aantal uren met een `harvest_id`; klaar als die datum op of na 26 november 2026 ligt (`overstap.mjs:52`, `overstap.mjs:54`). De uitleg noemt de laatste import op 28 november om 07:00 en het afkoppelen daarna (`overstap.mjs:51`, `overstap.mjs:54`).
  - `eigen_uren`: het aantal uren zonder `harvest_id` in de laatste 30 dagen; klaar als dat meer dan nul is (`overstap.mjs:53`, `overstap.mjs:55`).
  - `doorbelasten`: er is ten minste één rij in `rit_doorbelasting` en een instelling `bon_opslag` (`overstap.mjs:57-58`).
- **Gegevens:** leest `gebruiker`, `uur`, `rit_doorbelasting`, `instelling`.
- **Toets:** `toets.mjs:2681-2684` (`doorbelasten` klaar; alle punten bestaan).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `accounts`, `harvest`, `eigen_uren`, `doorbelasten` | `overstap.mjs:48`, `overstap.mjs:52`, `overstap.mjs:53`, `overstap.mjs:57` |
