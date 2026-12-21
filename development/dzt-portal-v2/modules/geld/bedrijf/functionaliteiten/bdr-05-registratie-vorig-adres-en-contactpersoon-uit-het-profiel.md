# BDR-05 Registratie, vorig adres en contactpersoon uit het bedrijfsprofiel

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de tekst van de archiefpagina met het bedrijfsprofiel haalt de import de rechtsvorm, het SBB-nummer, het vorige adres met de verhuisdatum en de contactpersoon met functie.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:32-39`).
- **Wie:** de import (BDR-04); lezen in het overzicht alleen de eigenaar.
- **Schermen:** het scherm Bedrijf in Sales, rubrieken Registratie, Adres en Contact.
- **Routes, functie of taak:** `uitArchief` (`bedrijf/bedrijf.mjs:29`) met de hulp `regel` (`bedrijf/bedrijf.mjs:21`) en `zet` (`bedrijf/bedrijf.mjs:31`).
- **Regels:**
  - Een veld wordt gevonden als een regel in de tekst begint met `- <label>:`; vetmarkeringen `**` worden weggehaald (`bedrijf/bedrijf.mjs:21`).
  - `Rechtsvorm` en `SBB-nummer` onder registratie (`bedrijf/bedrijf.mjs:33-34`). Het KvK-nummer en het IBAN uit het profiel worden bewust niet overgenomen, Beheer is de bron (`bedrijf/bedrijf.mjs:26-27`).
  - `Vorig adres` onder adres: invulplekken in de vorm `· <...>` worden weggehaald; de notitie is `verhuisd op <datum>`, met `(nog bevestigen)` als de verhuisdatum in de bron het woord `controleer` bevat (`bedrijf/bedrijf.mjs:35-37`).
  - `Contactpersoon` onder contact: naam en functie met een komma ertussen (`bedrijf/bedrijf.mjs:38-39`).
  - Elke rij krijgt de titel, het id en de bewerkdatum van de archiefpagina als bron en een oplopende `volgorde` (`bedrijf/bedrijf.mjs:31`).
  - Een veld zonder waarde of een ontbrekende pagina geeft geen rij (`bedrijf/bedrijf.mjs:31`).
- **Gegevens:** leest `notion_archief` (via BDR-04); schrijft `bedrijf_gegeven`.
- **Toets:** `bedrijf/toets.mjs:21-24`, `bedrijf/toets.mjs:32-33`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitArchief` | `bedrijf/bedrijf.mjs:29-55` |
| `regel` | `bedrijf/bedrijf.mjs:21` |
| `zet` | `bedrijf/bedrijf.mjs:31` |
| vorig adres en verhuisdatum | `bedrijf/bedrijf.mjs:35-37` |
