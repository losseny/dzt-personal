# SRV-38 De eigen kring

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één definitie van wie bij het team hoort, voor onderdelen als Je dag, profiel, seizoen, eigen todo's en de teamkoppeling.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; gebruikt door modules.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `BUITEN_KRING`, `inKring(ik)`, `KRING_SQL` (`hulp.mjs:12-15`).
- **Regels:**
  - Buiten de kring: de koppeling en de rollen `finance`, `partner`, `marketing`, `klant`, `kantoorscherm` (`hulp.mjs:13-14`).
  - `KRING_SQL` is dezelfde regel als SQL op de alias `g` van `gebruiker`, met de eis dat het account actief is (`hulp.mjs:15`).
  - Gebruikt in onder meer `releases/releases.mjs`, `urenmcp/mcp.mjs`, `kantoorscherm/routes.mjs`, `seizoen/routes.mjs`, `teambord/routes.mjs`, `verlof/routes.mjs`, `profiel/routes.mjs`, `huisstijl/routes.mjs`, `eigentodo/routes.mjs`, `wieiswaar/routes.mjs` (zoeken op `inKring`; de plekken zelf zijn niet gelezen).
- **Gegevens:** `gebruiker` (via `KRING_SQL`).
- **Toets:** geen eigen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de definitie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BUITEN_KRING`, `inKring`, `KRING_SQL` | `hulp.mjs:13-15` |
