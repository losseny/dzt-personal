# KTM-20 Zoek uit

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een mailzaak laat de eigenaar iets op internet uitzoeken. Een model zonder internet maakt er een neutrale vraag van zonder de klant; een tweede model met alleen WebSearch zoekt op die vraag; daarna antwoordt de medewerker zonder internet met wat er gevonden is, volgende stappen en een vraag.
- **Stand in v1:** alleen met `kantoor.motor` aan, anders 503 (`kantoor/routes.mjs:594`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het werkitem (`app.js:7983`); werkwoord "zoek uit" bij Chief (KTM-26); Ja op een voorstel `zoekuit` (`kantoor/motor.mjs:734-745`).
- **Routes, functie of taak:** `POST /api/kantoor {zoekuit: true, over, tekst?}` (`kantoor/routes.mjs:589-598`, `kantoor/routes.mjs:686-699`); `zoekUit` (`kantoor/motor.mjs:269-284`); `vraagClaudeOnderzoek` (`kantoor/motor.mjs:150-198`); de woordtoets in `kantoor/zoekvraag.mjs`; de hook `kantoor/zoekhook.mjs`.
- **Regels:** alleen op een zaak, hooguit `ZOEKUIT_DAG` = 10 per dag, één tegelijk per zaak (unieke index, anders 409) (`kantoor/kern.mjs:227`, `kantoor/routes.mjs:593-597`, `kantoor/routes.mjs:691-698`, `migraties/206-kantoor-onderzoek.sql:4`). Zonder tekst een vaste vraag (`kantoor/routes.mjs:595`). Een onderzoek dat na 30 minuten nog bezig is, telt als mislukt (`kantoor/routes.mjs:688-690`). De verboden woorden: naam, adres en domein van iedereen van buiten in het gesprek, ook de Van-regel van een doorgestuurde mail, plus de eindklanten (`kantoor/motor.mjs:901-905`, `kantoor/bronnen.mjs:403-409`, `kantoor/zoekvraag.mjs:60-77`); niemand van buiten = niets zoeken (`kantoor/motor.mjs:906-911`). De neutrale vraag 5 tot 400 tekens, zonder klantwoord, @ of link (`kantoor/zoekvraag.mjs:39-40`). Het zoekende model: alleen WebSearch, geen MCP, alleen de eigen hook, hooguit 6 minuten, nooit via bedrock (`kantoor/motor.mjs:150-197`); de hook keurt elke zoekvraag vóór hij vertrekt en staat alleen het veld `query` (en `mode`) toe (`kantoor/zoekhook.mjs:6-19`, `kantoor/zoekvraag.mjs:87-88`); vooraf een zelftest van de hook (`kantoor/motor.mjs:138-149`). Hooguit 8 zoekopdrachten (`kantoor/zoekvraag.mjs:82`, `kantoor/zoekvraag.mjs:112`). Achteraf moet elke zoekvraag gekeurd en door een geslaagde hook zijn gegaan (`kantoor/zoekvraag.mjs:130-136`). Elk getal in de bevindingen moet buiten de links in een zoekresultaat staan (`kantoor/motor.mjs:282`). Bevindingen hooguit 1500 tekens, hooguit drie stappen (`kantoor/motor.mjs:250`, `kantoor/motor.mjs:279-280`), het antwoord hooguit `MAX_ONDERZOEK` = 2500 (`kantoor/kern.mjs:227`). Hooguit twee pogingen en geen nieuwe poging na een stop van de controle (`kantoor/motor.mjs:931-932`). Vaste zinnen per fout (`ONDERZOEK_FOUT`, `kantoor/motor.mjs:365-375`). Doorzetten mag niet bij Zoek uit (`kantoor/motor.mjs:889-891`).
- **Gegevens:** schrijft `kantoor_bericht` (kolom `onderzoek`), `kantoor_open`, `kantoor_teller`; leest `mail_messages`, `klant`.
- **Toets:** `kantoor/toets.mjs:1240-1300`; `kantoor/toets-vraag.mjs:19` (de hook).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoekUit`, `neutraalPrompt`, `onderzoekPrompt`, `vraagClaudeOnderzoek`, `hookWerkt`, `verbodenWoorden`, `onderzoekStroom`, `onderzoekFout`, `zaakAdressen` | `kantoor/motor.mjs:269`, `kantoor/motor.mjs:237`, `kantoor/motor.mjs:252`, `kantoor/motor.mjs:150`, `kantoor/motor.mjs:138`, `kantoor/zoekvraag.mjs:60`, `kantoor/zoekvraag.mjs:94`, `kantoor/zoekvraag.mjs:130`, `kantoor/bronnen.mjs:403` |
