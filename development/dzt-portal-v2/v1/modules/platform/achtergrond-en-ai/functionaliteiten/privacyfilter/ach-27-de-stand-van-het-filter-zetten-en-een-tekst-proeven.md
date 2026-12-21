# ACH-27 De stand van het filter zetten en een tekst proeven vanaf de opdrachtregel

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `npm run privacyfilter -- <opdracht>` leest of zet iemand op de server de stand van het filter, of laat een tekst gemaskeerd op het scherm zien.
- **Stand in v1:** aan.
- **Wie:** wie op de server een opdrachtregel heeft; het zetten opent de database met de rol `eigenaar`, de proef met de standaardrol (`privacyfilter.mjs:256`, `privacyfilter.mjs:263`).
- **Schermen:** geen scherm; de opdrachtregel (`package.json:125`).
- **Routes, functie of taak:** geen route; het blok voor de opdrachtregel in `privacyfilter.mjs:251-271`.
- **Regels:**
  - `stand` (ook zonder opdracht): toont de stand; zonder rij `uit` (`privacyfilter.mjs:252`, `privacyfilter.mjs:267-268`).
  - `uit`, `schaduw` of `aan`: schrijft `{ stand }` in de instelling; de melding zegt dat de server het binnen tien minuten overneemt (`privacyfilter.mjs:266-268`).
  - Een andere opdracht toont het gebruik en eindigt met een foutcode (`privacyfilter.mjs:265`).
  - `proef <bestand>`: bouwt het filter met de namen van nu, maskeert de tekst uit het bestand of uit de standaardinvoer en toont de tekst met het aantal schrijfwijzen en de codes per soort. Er wordt niets geschreven (`privacyfilter.mjs:254-261`).
- **Gegevens:** schrijft `instelling` (sleutel `privacyfilter`); de proef leest de tabellen van ACH-26.
- **Toets:** geen toets gevonden voor het blok van de opdrachtregel.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok voor de opdrachtregel | `privacyfilter.mjs:251` |
| Het script `privacyfilter` | `package.json:125` |
