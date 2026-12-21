# CAR-29 Techneut en aanspreekvorm per contract

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vanuit een rapport kiest de eigenaar de vaste techneut (of niemand) en de aanspreekvorm (je, u of Engels) van het contract; dat geldt vanaf het volgende concept.
- **Stand in v1:** aan (`care/rapport.mjs:634-644`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:636`).
- **Schermen:** `/carerapport#<id>`, kaart "Voor de volgende rapporten van deze klant", alleen voor de eigenaar (`care/rapport-scherm.js:147`, `care/rapport-scherm.js:164-177`).
- **Routes, functie of taak:** `POST /api/carerapporten/:id/contract` (`care/rapport.mjs:635`).
- **Regels:** `techneut_id` is `null` of een id; de vorm moet `je`, `u` of `en` zijn (`care/rapport.mjs:638-639`). Een techneut moet actief zijn met de rol admin, manager, medewerker, techlead of stagiair (`care/rapport.mjs:640`); dat is een andere keuring dan bij `POST /api/care` (`TEAM`, CAR-06) en bij het akkoord (`sales.mjs:326`). Werkt op het contract van het rapport (`care/rapport.mjs:641`). Audit `care.rapport_contract` (`care/rapport.mjs:642`).
- **Gegevens:** schrijft `care_contract`; leest `gebruiker`.
- **Toets:** `care/toets-rapport.mjs:254`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten/:id/contract'`, `contractKaart` | `care/rapport.mjs:635`, `care/rapport-scherm.js:164` |
