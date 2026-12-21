# BNK-17 Een AMEX-periode bekijken

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels van één afschriftperiode met hun indeling en voorstel, de totalen (zakelijk, privé, nog indelen), de vergoeding en wat er te kiezen valt.
- **Stand in v1:** aan (`amex/amex.mjs:368-379`).
- **Wie:** alleen de eigenaar; ieder ander krijgt 404 (`amex/amex.mjs:361`, `amex/amex.mjs:369`).
- **Schermen:** AMEX (`amexMaandKaart`, `sales/schermen.js:1114-1231`).
- **Routes, functie of taak:** `GET /api/amexmaand?maand=jjjj-mm` (`amex/amex.mjs:368`); `regelsVan`, `totalen`, `btwCent` (`amex/amex.mjs:320`, `amex/amex.mjs:60`, `amex/amex.mjs:51`).
- **Regels:**
  - Zonder `maand` de periode van vandaag in Amsterdam; een ongeldige maand geeft 400 (`amex/amex.mjs:363-365`, `amex/amex.mjs:29`).
  - Regels met datum, omschrijving, bedrag, soort en bron, categorie, project en klant, land, btw-soort, het voorstel en een indicatief btw-bedrag (`amex/amex.mjs:314-319`, `amex/amex.mjs:373`).
  - Totalen: terugboekingen tellen in hun eigen soort; nog indelen telt in geen van beide (`amex/amex.mjs:59-68`).
  - Het btw-bedrag is indicatief, uit het bedrag inclusief btw, alleen bij `nl21` en `nl9` (`amex/amex.mjs:50-57`).
  - Perioden om uit te kiezen: de gevraagde plus de laatste 24 met regels (`amex/amex.mjs:371-375`). Verder: bijgewerkt tot (`amex/amex.mjs:376`), actieve categorieën (`amex/amex.mjs:377`) en hooguit 1000 projecten (`amex/amex.mjs:378`).
  - De vergoeding van de periode en de eigen rekening van de ontvanger gaan mee (`amex/amex.mjs:374`, `amex/amex.mjs:322-323`).
- **Gegevens:** leest `amex_transactie`, `geld_categorie`, `project`, `klant`, `amex_vergoeding`, `instelling`.
- **Toets:** `amex/toets.mjs:124`, `amex/toets.mjs:127`, `amex/toets.mjs:167`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/amexmaand'`, `REGELS`, `totalen` | `amex/amex.mjs:368`, `amex/amex.mjs:314`, `amex/amex.mjs:60` |
