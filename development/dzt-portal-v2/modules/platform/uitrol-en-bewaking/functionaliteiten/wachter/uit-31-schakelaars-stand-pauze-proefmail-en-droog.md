# UIT-31 Schakelaars, stand, pauze, proefmail en droog

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de wachter heeft opdrachten op de opdrachtregel: de stand tonen, de mail of het sluiten aan en uit zetten en een proefmail sturen. Een bestand zet de wachter op pauze en de vlag `--droog` laat een ronde lopen zonder iets te doen of te sturen.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft in de map van het portaal; niet achter het slot op productie.
- **Schermen:** geen scherm; `node wachter.mjs stand | mail aan|uit | sluiten aan|uit | proefmail`, `node wachter.mjs --droog` (`wachter.mjs:471`).
- **Routes, functie of taak:** geen route; het blok opdrachten (`wachter.mjs:452-476`).
- **Regels:**
  - De schakelaars zijn bestanden: bestaat `logs/wachter.mail-uit` of `logs/wachter.sluiten-uit`, dan staat dat deel uit. Het commentaar geeft als reden dat de wachter ook moet werken zonder server en database (`wachter.mjs:25`, `wachter.mjs:53`, `wachter.mjs:461-464`).
  - Met de mail uit wordt de mail niet verstuurd maar telt hij wel als verstuurd (`mail_uit` in het log) (`wachter.mjs:352`).
  - `stand` toont de schakelaars, de pauze, het probleem van nu, het aantal mails van vandaag, de AI-login en de laatste meting (`wachter.mjs:455-460`).
  - Pauze: staat `logs/wachter.pauze` er, dan logt een ronde `pauze` en stopt (`wachter.mjs:473`). Er is geen opdracht om de pauze te zetten; het bestand maakt iemand zelf.
  - `proefmail` meet echt en stuurt een mail met een verzonnen probleem `krap`, gemarkeerd als proef; de proefmail telt niet mee in het maximum per dag (`wachter.mjs:465-469`, `wachter.mjs:223`).
  - `--droog`: geen `schtasks`, geen `taskkill`, geen mail (de tekst gaat naar de console) en het standbestand wordt niet geschreven. De regel in `wachter-meting.jsonl` wordt wel geschreven (`wachter.mjs:35`, `wachter.mjs:311`, `wachter.mjs:351`, `wachter.mjs:402`, `wachter.mjs:409`, `wachter.mjs:446`).
  - Een onbekende opdracht toont de gebruiksregel (`wachter.mjs:470-471`).
  - De opdrachten lopen alleen als `wachter.mjs` het hoofdscript is; bij import (de toets) gebeurt er niets (`wachter.mjs:453-454`).
- **Gegevens:** geen tabellen; bestanden in `logs/`.
- **Toets:** geen toets gevonden voor de opdrachten.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schakelaar` | `wachter.mjs:53` |
| Het blok opdrachten | `wachter.mjs:452-476` |
| `DROOG` | `wachter.mjs:35` |
