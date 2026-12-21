# KNS-29 De vaste opvolgmail als concept in Gmail

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een stille kans een vaste, vriendelijke opvolgmail als concept in de Gmail van de eigenaar zetten, aan het e-mailadres van de kans. Het concept wordt nooit verstuurd.
- **Stand in v1:** achter de flag `cc.opvolgen` (false) en alleen als Gmail gekoppeld is (`opvolgen/routes.mjs:95`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar) met de flag `cc.opvolgen` aan; anders 404 (`opvolgen/routes.mjs:25-27`). Vanuit DZT Sales gaat de knop via `POST /api/salesappdeal`, die daarvoor ook de eigenaar eist (`salesapp/routes.mjs:82`, `salesapp/routes.mjs:97`).
- **Schermen:** Command `#opvolgen`, knop Opvolgmail met een voorbeeld (`app.js:8648-8659`, `app.js:8710`); DZT Sales › Vandaag, knop Vaste opvolgmail (`salesapp/salesapp.js:299`).
- **Routes, functie of taak:** `POST /api/opvolgen { opdracht, concept: { deal } }` (`opvolgen/routes.mjs:93-112`); `POST /api/salesappdeal` met `veld: concept` stuurt door (`salesapp/routes.mjs:97`). Tekst: `opvolgTaal`, `opvolgOnderwerp`, `opvolgTekst` (`opvolgen/kern.mjs:101-122`); adres: `keurKlantAdres` (`opvolgen/kern.mjs:125-132`).
- **Regels:** hooguit één concept per kans per dag (Amsterdamse dag, klok van de app) (`opvolgen/routes.mjs:96-97`, `opvolgen/routes.mjs:104-105`). Het adres komt vers uit de kans: één geldig adres, geen domein van een gebruiker, niet op de spamlijst (`opvolgen/routes.mjs:98-101`). Taal Nederlands bij land leeg, Onbekend, NL of BE, anders Engels (`opvolgen/kern.mjs:101`). Onderwerp met het documentnummer of de verzenddatum (`opvolgen/kern.mjs:103-109`). Vaste tekst zonder bedrag of namen (`opvolgen/kern.mjs:111-122`). Eerst de claim in `deal_opvolging`, dan het concept in Gmail; een weigering van Gmail geeft 502 (`opvolgen/routes.mjs:103-108`). Het id van het concept gaat in `deal_opvolging.extern_id`; audit `deal.opvolgconcept` met opdracht en concept-id (`opvolgen/routes.mjs:109-110`).
- **Gegevens:** schrijft `deal_opvolging`, `audit_event`; leest `deal`, `gebruiker`, `mail_afzender_regels`. Extern: een Gmail-concept via `gmail.concept` (`opvolgen/routes.mjs:107`).
- **Toets:** `opvolgen/toets.mjs:150`.
- **Zekerheid:** `[gecontroleerd]`. Of de claim in `deal_opvolging` blijft staan als Gmail weigert, hangt af van de transactie rond de route; niet nagegaan `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok `concept`, `keurKlantAdres`, `opvolgTekst`, `opvolgOnderwerp`, `opvolgTaal` | `opvolgen/routes.mjs:93`, `opvolgen/kern.mjs:125`, `opvolgen/kern.mjs:115`, `opvolgen/kern.mjs:103`, `opvolgen/kern.mjs:101` |
| `opvolgmail` in het scherm | `app.js:8649` |
