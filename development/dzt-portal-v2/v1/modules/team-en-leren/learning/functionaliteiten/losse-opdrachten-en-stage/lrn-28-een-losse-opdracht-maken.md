# LRN-28 Een losse opdracht maken en inleveren

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht die de eigenaar aan een paar mensen geeft, los van hun route: een inleiding, vragen en soms filmpjes per blok. De deelnemer beantwoordt elke vraag, bewaart tussendoor en levert in; daarna is de opdracht dicht tot de beoordelaar hem terugstuurt.
- **Stand in v1:** aan. De opdrachten staan vast in de code, zonder editor: vier stuks (`learning/extra.mjs:10`, `learning/extra.mjs:52`, `learning/extra.mjs:86`, `learning/extra.mjs:127`; de ids van twee bevatten een naam, niet overgenomen) `[gecontroleerd]`.
- **Wie:** de deelnemers op e-mail in de code (`learning/extra.mjs:46`, `learning/extra.mjs:80`, `learning/extra.mjs:120`, `learning/extra.mjs:214`; e-mailadressen niet overgenomen). Een deelnemer hoeft geen profiel te hebben (`learning/routes.mjs:95-97`).
- **Schermen:** `#extra/<id>` (`learning.js:710-737`); de kaarten op het startscherm (`learning.js:706-709`); de taak in het dagplan (LRN-22).
- **Routes, functie of taak:** `POST /api/learning` met `extra` (`learning/routes.mjs:562-583`); de deelnemerskant van `GET /api/learning` via `extraZelf` en `extraVoorZelf` (`learning/routes.mjs:68-73`, `learning/routes.mjs:245-249`).
- **Regels:**
  - Evenveel antwoorden als vragen, elk hooguit 4000 tekens; inleveren vraagt bij elke vraag een antwoord (`learning/routes.mjs:567-569`, `learning/extra.mjs:218`).
  - Alleen bij stand `bezig` of `terug`; anders 409 (`learning/routes.mjs:570-571`).
  - De beoordelaars worden per rij als `keurders` (gebruiker-id's, zonder de deelnemer zelf) vastgelegd, zodat RLS het nog eens afdwingt (`learning/routes.mjs:572`, `migraties/993-learning-extra.sql:4-5`, `migraties/993-learning-extra.sql:22-31`).
  - De titel uit de code gaat mee voor de regel in de inbox (`learning/routes.mjs:574-578`, `migraties/1105-inbox-breed.sql:30-31`).
  - De deelnemer ziet nooit de antwoordrichting en de AI-controle (`learning/routes.mjs:67`, `learning/extra.mjs:6`).
  - Inleveren vinkt de taak op het dagplan vanzelf af en start de AI-controle als de opdracht er een heeft (`learning/routes.mjs:579-581`; LRN-30).
- **Gegevens:** schrijft `learning.extra`, `learning.dagtaak`; via de trigger `inbox` (`migraties/1105-inbox-breed.sql:50-61`).
- **Toets:** `learning/toets.mjs:559` (losse opdracht).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `EXTRA`, `EXTRA_ANTWOORD_MAX` | `learning/extra.mjs:8`, `learning/extra.mjs:218` |
| `case 'extra'`, `extraVoorZelf`, `extraZelf` | `learning/routes.mjs:562`, `learning/routes.mjs:68`, `learning/routes.mjs:245` |
| `extraScherm`, `extraKaarten` | `learning.js:710`, `learning.js:706` |
