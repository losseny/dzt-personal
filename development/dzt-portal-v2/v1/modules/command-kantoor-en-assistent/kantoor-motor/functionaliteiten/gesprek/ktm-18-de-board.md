# KTM-18 De Board

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een raad van advies. Op een vraag geeft elk lid in één aanroep een kort advies vanuit zijn eigen invalshoek; de voorzitter vat samen.
- **Stand in v1:** aan met `kantoor.motor` (zie KTM-36). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het paneel Board in het scherm Kantoor; namen met "in de geest van" (`app.js:9961`).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'board', tekst}`; `boardPrompt` (`kantoor/motor.mjs:339-354`); `keurBoard` (`kantoor/kern.mjs:803-819`); schrijven `kantoor/motor.mjs:945-954`.
- **Regels:** acht leden in de geest van bekende ondernemers (`BOARD`, `kantoor/kern.mjs:215-225`); het model mag hen geen citaten in de mond leggen (`kantoor/motor.mjs:343-344`). Minstens drie bekende leden, elk één keer, advies hooguit `MAX_BOARDLID` = 600 tekens, voorzitter hooguit 900, beide met de getallentoets (`kantoor/kern.mjs:228`, `kantoor/kern.mjs:803-818`). Afgekeurd geeft een vaste zin (`kantoor/motor.mjs:947-949`). De Board ziet de eerste vijf meldingen die voorgaan (`kantoor/kern.mjs:364`), heeft geen rechten, geen lessen en geen tussenstand (`kantoor/motor.mjs:887`, `kantoor/motor.mjs:896`, `kantoor/motor.mjs:917`). Zoek uit bij de Board gaat naar de secretaris (`kantoor/routes.mjs:626`).
- **Gegevens:** schrijft `kantoor_bericht` (kolom `lid`).
- **Toets:** `kantoor/toets.mjs:386`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BOARD`, `boardPrompt`, `keurBoard` | `kantoor/kern.mjs:215`, `kantoor/motor.mjs:339`, `kantoor/kern.mjs:803` |
