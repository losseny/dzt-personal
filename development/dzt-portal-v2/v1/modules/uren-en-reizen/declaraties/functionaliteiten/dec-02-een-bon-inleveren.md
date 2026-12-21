# DEC-02 Een bon inleveren

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een medewerker legt een bon vast op een dag: soort, omschrijving, bedrag inclusief btw, eventueel het btw-bedrag, waarmee betaald, eventueel een project, een toelichting en een foto of PDF.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:82-93`).
- **Wie:** `decl.eigen`, alleen voor zichzelf (`declaraties.mjs:83`, `declaraties.mjs:87-88`).
- **Schermen:** het bonvenster in Command (`app.js:1911-1955`, DEC-10); het bonvenster in de Uren-app (`urenapp/urenapp.js:232-270`, DEC-12); Kosten toevoegen op de tab Reiskosten (`werk/scherm.js:3908-3931`, DEC-13).
- **Routes, functie of taak:** `POST /api/declaraties` (`declaraties.mjs:82`); keuring in `invoer` (`declaraties.mjs:18-28`) en `bonUit` (`declaraties.mjs:30-36`).
- **Regels:**
  - De soort komt uit `SOORT`: eten en drinken, parkeren, OV of taxi, brandstof of laden, materiaal, hotel, overig, vlucht, dagvergoeding, verzending (`declaraties.mjs:13`, `declaraties.mjs:20`).
  - Omschrijving 2 tot 300 tekens na trimmen (`declaraties.mjs:21`).
  - Bedrag in hele centen als tekst van 1 tot 9 cijfers en groter dan 0 (`declaraties.mjs:16`, `declaraties.mjs:22`).
  - Btw is leeg of hooguit het bedrag (`declaraties.mjs:23`).
  - Betaald met: `prive`, `amex`, `zakelijk`, `tankpas` of `anders` (`declaraties.mjs:14`, `declaraties.mjs:24`).
  - Toelichting hooguit 500 tekens (`declaraties.mjs:26`).
  - Het bestand is JPEG, PNG of PDF en de eerste bytes moeten bij het type passen; hooguit 6 MB; de server bewaart een SHA-256 (`declaraties.mjs:15`, `declaraties.mjs:32-35`).
  - De week moet open zijn (`declaraties.mjs:85`, `uren.mjs:39-44`).
  - Met een `rit_id` gelden de regels van DEC-06 (`declaraties.mjs:86`).
  - De datum wordt alleen op geldigheid gekeurd; een datum in de toekomst houdt de server niet tegen (`declaraties.mjs:19`).
  - Na het opslaan: Amex koppelen (DEC-09, `declaraties.mjs:89`), opnieuw beoordelen (DEC-17, `declaraties.mjs:90`) en een regel in het logboek `declaratie.aangemaakt` met datum, soort, betaald, de SHA van het bestand en `rit_id` (`declaraties.mjs:91`).
  - De body mag op deze route hooguit 9.000.000 bytes zijn (`server.mjs:1621`).
- **Gegevens:** schrijft `declaratie`, `audit_event` (via `audit`); leest `uur_week`, `rit`.
- **Toets:** `toets.mjs:2144-2160` (goedgekeurde week, type bij inhoud, bedrag 0, btw boven bedrag, Amex gekoppeld, bestand terug).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/declaraties` | `declaraties.mjs:82-93` |
| `invoer`, `bonUit`, `BON_TYPE` | `declaraties.mjs:18`, `declaraties.mjs:30`, `declaraties.mjs:15` |
| `weekOpen` | `uren.mjs:39` |
