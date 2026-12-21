# PRV-36 Financiën kort op Je dag en op Home

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte samenvatting: wat nog betaald moet worden, wat nog binnenkomt, wat er nu op de bank staat en een raming over zes
  maanden, plus de zin over het kwartaal en de meldingen.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar; op het portaal toegestaan via `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:287`).
- **Schermen:** Je dag in Command, een kaart met de kwartaalzin (`Financien.kort`, `financien/scherm.js:228-237`, aangeroepen in
  `app.js:3774`); Home op het portaal, drie regels Geld (`portaal/portaal.js:177-191`, module Home).
- **Routes, functie of taak:** `GET /api/financienkort` (`financien/routes.mjs:102-113`); `geldVooruit` (`financien/kern.mjs:373-410`).
- **Regels:**
  - De stand met een horizon van zes maanden (`financien/routes.mjs:104`).
  - Te betalen: open inkoopfacturen van DZT, geen schaduw, niet betaald, geen overzicht zonder factuur; een creditnota telt af
    (`financien/routes.mjs:105-108`, `financien/kern.mjs:375-382`).
  - Bank nu: het laatste eindsaldo per rekening, opgeteld (`financien/routes.mjs:109-110`, `financien/kern.mjs:391-397`).
  - Over zes maanden is altijd een RAMING met de rekensom, alleen als er een saldo en zes maanden prognose zijn
    (`financien/kern.mjs:403-408`); wat ontbreekt komt als zin in `nodig` (`financien/kern.mjs:383`, `financien/kern.mjs:392-399`).
  - Meldingen zonder de soort `data` (`financien/routes.mjs:112`).
  - De kaart op Je dag gebruikt `fetch` zonder cache, zodat het niet in de kopie op het toestel komt (`financien/scherm.js:227`,
    `financien/scherm.js:230`).
- **Gegevens:** leest wat PRV-30 leest plus `inkoopfactuur` en `bank_afschrift`.
- **Toets:** `financien/toets.mjs:146`.
- **Zekerheid:** `[gecontroleerd]`; het portaal-deel is alleen op de aanroep gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/financienkort'` | `financien/routes.mjs:102` |
| `geldVooruit` | `financien/kern.mjs:373` |
| `kort` | `financien/scherm.js:228` |
| Home Geld | `portaal/portaal.js:180` |
