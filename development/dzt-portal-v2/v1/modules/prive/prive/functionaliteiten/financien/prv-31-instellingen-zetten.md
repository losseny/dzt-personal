# PRV-31 Financiën: instellingen zetten

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het kwartaaldoel, de kans per status van de pipeline, de marge, de drempel voor het netto per maand en het bedrag vanaf
  wanneer een eenmalige uitgave een melding geeft zetten; ook een handmatig aantal voor de investeringspoort.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#financien`: Instellingen en historie (`financien/scherm.js:211-217`), de kans per status in de tabel van de
  pipeline (`financien/scherm.js:143-144`).
- **Routes, functie of taak:** `POST /api/financien` met `{ instelling }` (`financien/routes.mjs:118-136`).
- **Regels:**
  - Precies één handeling per POST (`financien/routes.mjs:116-117`); alleen de velden `doel`, `kansen`, `marge_pct`, `drempel`,
    `grote_uitgave`, `neryx_partijen` (`financien/routes.mjs:121`).
  - Bedragen als tekst in euro's of hele euro's, omgezet naar centen (`financien/routes.mjs:24`).
  - Kans per bekende status 0 tot 100 (`financien/routes.mjs:124`, `financien/kern.mjs:17`); marge 0 tot 100 procent, bewaard in
    basispunten (`financien/routes.mjs:128`); grote uitgave meer dan nul (`financien/routes.mjs:130`); aantal 0 tot 1000
    (`financien/routes.mjs:131`). Leeg (`null`) zet de melding van de drempel uit (`financien/routes.mjs:129`, `financien/scherm.js:216`).
  - Bij doel en kansen wordt ook de bron gezet, met een naam en de dag (`financien/routes.mjs:122`, `financien/routes.mjs:126`).
  - Er wordt geen `row_version` gecontroleerd; de rij krijgt wel een nieuwe (`financien/routes.mjs:133`).
  - Audit `financien.instelling` met alleen de veldnamen, nooit een bedrag (`financien/routes.mjs:134`).
- **Gegevens:** schrijft `finance.instelling`.
- **Toets:** `financien/toets.mjs:261`, `financien/toets.mjs:287`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `if (b.instelling)` | `financien/routes.mjs:118` |
| `centUitEuro` | `financien/routes.mjs:24` |
| `instRij` | `financien/scherm.js:211` |
