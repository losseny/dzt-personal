# FAC-22 Een factuur als concept in Gmail zetten

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een uitgegeven factuur (of creditnota) een mailconcept in de eigen Gmail maken, met precies de bewaarde PDF als bijlage. De route verstuurt niets; wat er gebeurt staat in `factuur_mail`.
- **Stand in v1:** aan; zonder gekoppelde Gmail 409 (`facturen.mjs:610-630`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:612`) en een gekoppelde Gmail van de gebruiker zelf (`facturen.mjs:613`).
- **Schermen:** knop Versturen… op een uitgegeven factuur zonder klaarstaand concept, of de knop Koppel Gmail (`sales/schermen.js:1964-1965`); automatisch na Uitgeven bij een factuur (`sales/schermen.js:1962`). Het venster met Aan (met keuzelijst), onderwerp en tekst in de taal van de factuur, met de knoppen Alleen klaarzetten in Gmail en Versturen… (`sales/schermen.js:2156-2168`, `sales/schermen.js:2180-2189`). De mailkaart toont de stand (`sales/schermen.js:2039-2063`).
- **Routes, functie of taak:** `POST /api/facturen/:id/mailconcept` (`facturen.mjs:611`); `gmail.concept` en `gmail.conceptBestaat` (module Mail).
- **Regels:**
  - Alleen een uitgegeven factuur, anders 409 (`facturen.mjs:616`).
  - `aan` hooguit vijf adressen met komma's; onderwerp hooguit 300 en tekst hooguit 5000 tekens (`facturen.mjs:617-618`, `hulp.mjs:38`).
  - Staat er al een concept klaar dat in Gmail nog bestaat, dan 409; bestaat het niet meer, dan wordt de oude rij `weggegooid` (`facturen.mjs:619-623`). De database laat per factuur één rij `klaar` toe (`migraties/015-factuur-mail-betaling.sql:45`).
  - Bijlage `factuur-<nummer>.pdf` met de bewaarde PDF; de rij bewaart aan, onderwerp, bestandsnaam, de sha256 van de PDF en het id van het concept, nooit de mailtekst (`facturen.mjs:624-627`, `migraties/015-factuur-mail-betaling.sql:28`).
  - Het antwoord geeft een link naar het concept in Gmail (`facturen.mjs:629`).
  - Audit `factuur.mailconcept` (`facturen.mjs:628`).
- **Gegevens:** schrijft `factuur_mail`; leest `factuur`.
- **Toets:** `toets.mjs:1919-1938` (concept-factuur weigert, finance krijgt 403, een tweede concept geeft 409).
- **Zekerheid:** `[gecontroleerd]` voor de route; wat `gmail.concept` toevoegt (zoals een handtekening) is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/mailconcept'` | `facturen.mjs:611` |
| `factuurMailVenster`, `conceptVenster`, `mailKaart` | `sales/schermen.js:2156`, `sales/schermen.js:2180`, `sales/schermen.js:2039` |
