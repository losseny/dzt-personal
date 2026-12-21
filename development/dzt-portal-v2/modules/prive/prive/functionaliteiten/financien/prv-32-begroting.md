# PRV-32 Financiën: de begroting zetten en het voorstel overnemen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per maand en per regel (een uitgavencategorie of het omzetdoel) een begroot bedrag zetten of weghalen. Het scherm toont het
  kwartaal begroot tegen werkelijk en een voorstel voor de komende drie maanden dat met één knop over te nemen is.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar; ook met de tool `begroting_zet` in het eigen gesprek (PRV-38).
- **Schermen:** Command `#financien`, de kaart Begroting (`financien/scherm.js:164-182`): één veld per regel geldt voor elk van de
  komende drie maanden; Neem voorstel over (`financien/scherm.js:168-170`).
- **Routes, functie of taak:** `POST /api/financien` met `{ begroting: [...] }` (`financien/routes.mjs:137-155`); het voorstel en de
  stand uit `begrotingStand` (`financien/kern.mjs:338-363`).
- **Regels:**
  - 1 tot 200 regels per keer (`financien/routes.mjs:140`).
  - Maand `JJJJ-MM`; regel `omzet`, een actieve categorie uit `geld_categorie` of `Nog niet ingedeeld` (`financien/routes.mjs:141`,
    `financien/routes.mjs:144`); bron 2 tot 200 tekens (`financien/routes.mjs:145`).
  - Bedrag `null` haalt de regel weg (`financien/routes.mjs:146`); geen negatief bedrag (`financien/routes.mjs:148`); bestaand = overschrijven
    (`financien/routes.mjs:149-150`).
  - Zonder bron wordt de bron een naam met de dag (`financien/routes.mjs:150`).
  - Audit `financien.begroting` met alleen het aantal regels (`financien/routes.mjs:153`).
- **Gegevens:** schrijft `finance.begroting`; leest `geld_categorie`.
- **Toets:** `financien/toets.mjs:129`, `financien/toets.mjs:261`.
- **Zekerheid:** `[gecontroleerd]` voor de route; hoe het voorstel wordt berekend, is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `if (b.begroting)` | `financien/routes.mjs:137` |
| `begrotingStand` | `financien/kern.mjs:338` |
| kaart Begroting, `neemOver` | `financien/scherm.js:164`, `168` |
