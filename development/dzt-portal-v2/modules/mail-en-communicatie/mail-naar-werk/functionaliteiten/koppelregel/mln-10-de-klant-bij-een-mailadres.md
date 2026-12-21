# MLN-10 De klant bij een mailadres

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gedeelde hulp die per klant de adressen en domeinen verzamelt plus alle bekende contactadressen. De koppelregel en Nieuwe klant? gebruiken hem.
- **Stand in v1:** aan, zonder eigen flag (`mail/koppelregel.mjs:70-80`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `klantSleutels` (`mail/koppelregel.mjs:70-80`); gebruikt door `context` (`mail/koppelregel.mjs:85`) en `klanten/nieuw.mjs:94`.
- **Regels:** klanten en contacten komen via `leesNotionBron` met `BRONNEN.klant` en `BRONNEN.contact`; een klant telt via zijn verwijzing in `externe_ref` (bron `notion`, type `klant`); de toewijzing maakt `toewijzing` uit `klanten/kern.mjs` (`mail/koppelregel.mjs:71-79`).
- **Gegevens:** leest `externe_ref` en de klantbronnen.
- **Toets:** geen eigen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor deze functie; of `leesNotionBron` uit Notion of uit PostgreSQL leest is hier `[onbekend]` (niet gelezen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantSleutels` | `mail/koppelregel.mjs:70` |
| `leesNotionBron`, `toewijzing` | `koppeling.mjs`, `klanten/kern.mjs` (imports op `mail/koppelregel.mjs:5-6`) |
