# MKT-07 De status schuiven als schrijver

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een schrijver zet een post van idee naar concept, naar een van de twee reviewstatussen of terug. Verder dan de review van de eigenaar komt een schrijver niet.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** een schrijver: een lid of de rol `marketing` (iedereen in Marketing behalve de eigenaar).
- **Schermen:** de knoppen op `/marketing#post/<id>` uit `STAPPEN.schrijver` (`marketing/scherm.js:38-40`, `marketing/scherm.js:221`, `marketing/scherm.js:241`). Voor de statuswissel slaat het scherm eerst de open wijzigingen op (`marketing/scherm.js:203-204`).
- **Routes, functie of taak:** `POST /api/marketing/:id/status` (`marketing/routes.mjs:106-125`), met `statusFout` (`marketing/kern.mjs:21-29`).
- **Regels:** de statussen staan in `STATUSSEN` (`marketing/kern.mjs:9`): idee, concept, twee reviewstatussen (de namen bevatten voornamen, niet overgenomen), aanpassen, akkoord en gepubliceerd. Een schrijver mag van idee, concept, een reviewstatus of aanpassen naar idee, concept of een reviewstatus (`marketing/kern.mjs:17-18`, `marketing/kern.mjs:28`). Akkoord en aanpassen mag een schrijver niet zetten (`marketing/kern.mjs:27`); gepubliceerd ook niet (`marketing/kern.mjs:24`); een gepubliceerde post niet terugzetten (`marketing/kern.mjs:25`); vanaf akkoord niets (`marketing/kern.mjs:28`). Dezelfde status opnieuw geeft een fout (`marketing/kern.mjs:23`). Een geweigerde overgang van een schrijver geeft 403, een onbekende status 400 (`marketing/routes.mjs:113`). `row_version` moet kloppen (`marketing/routes.mjs:109`). Audit `marketing.post.status` met van en naar (`marketing/routes.mjs:119`). Naar de reviewstatus van de eigenaar volgt een melding (MKT-09).
- **Gegevens:** schrijft `marketing_post` (`status`, `row_version`, `gewijzigd`).
- **Toets:** `marketing/toets.mjs:10`, `marketing/toets.mjs:130`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/marketing/:id/status'` | `marketing/routes.mjs:106` |
| `statusFout`, `STATUSSEN`, `SCHRIJF`, `SCHRIJF_NAAR` | `marketing/kern.mjs:21`, `marketing/kern.mjs:9`, `marketing/kern.mjs:17`, `marketing/kern.mjs:18` |
| `STAPPEN`, `zetStatus` | `marketing/scherm.js:34`, `marketing/scherm.js:196` |
