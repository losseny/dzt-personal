# ACH-08 Een uitkomst buiten een ronde vastleggen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** werk dat niet als ronde van het register loopt (een AI-aanroep die een route los laat lopen, een ronde buiten het portaal) kan zijn uitkomst toch onder een taaknaam vastleggen. Die telt dan als een ronde van die taak.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; de code van andere modules roept het aan.
- **Schermen:** geen eigen scherm; de taak verschijnt in ACH-13.
- **Routes, functie of taak:** geen route; `legVast(naam, code, op)` (`achtergrond.mjs:267`), uitgevoerd door `huidige` (`achtergrond.mjs:233-243`). Aanroepen: `mail/routes.mjs:29-30` (taak `mail-concept-opdracht`), `kantoor/feedback.mjs:98` (taak `feedback-indeling`), `server.mjs:2229` (taak `feedback-ronde`, binnen de ronde `feedback-kijker`).
- **Regels:**
  - Een code die eindigt op `ai_uit` wordt niet vastgelegd (`achtergrond.mjs:234`).
  - Bestaat de taak nog niet, dan wordt hij gemaakt met de soort uit `SOORT`; de taak wordt als actief gemarkeerd (`achtergrond.mjs:235-237`).
  - Een tijdstip dat gelijk is aan of ouder is dan de laatste poging telt niet (`achtergrond.mjs:238`).
  - Zonder code: poging en succes op dat tijdstip, uitkomst en stand `ok`, de reeks op 0 (`achtergrond.mjs:240`).
  - Met code: uitkomst `fout`, de code afgekapt op 80 tekens, `modelfout` waar als de soort `ai` is en de reeks één omhoog (`achtergrond.mjs:241-242`).
  - Zonder lopend register doet `legVast` niets (`achtergrond.mjs:247`, `achtergrond.mjs:267`).
  - Zo'n taak heeft geen interval; de regel `stil` van ACH-05 geldt daardoor niet (`achtergrond.mjs:124`).
- **Gegevens:** de stand in het geheugen, bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:380-390`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `legVast`, `huidige` | `achtergrond.mjs:267`, `achtergrond.mjs:233` |
| De ronde `feedback-kijker` | `server.mjs:2227-2231` |
