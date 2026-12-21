# CHT-04 Een gesprek openen en verversen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gesprek openen met zijn laatste berichten; zolang het in beeld is steeds alleen de nieuwe berichten en de veranderde reacties en draadjes ophalen.
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek (CHT-01).
- **Schermen:** het gesprek in het scherm Chat (`chatGesprek`, `werk/scherm.js:4578-4691`).
- **Routes, functie of taak:** `GET /api/chat/:id` zonder of met `?na=<id>` (`chat/routes.mjs:192-212`); met `?draad=` zie CHT-10.
- **Regels:**
  - Zonder `na`: de laatste 200 berichten die niet in een draadje staan, oplopend, met naam en `met` van het gesprek, de vaste set `emoji`, `typt`, `gelezen`, `scherm`, `koppel` en bij een gesprek met één collega in focus ook `focus` (`chat/routes.mjs:197-211`).
  - Met `na`: alleen berichten met een hoger id, plus `stand` met de reacties en het aantal antwoorden van de laatste `STAND_N` (100) berichten; `koppel` en `focus` worden dan niet opnieuw gevraagd, `scherm` wel (`chat/routes.mjs:28`, `chat/routes.mjs:190-191`, `chat/routes.mjs:201`, `chat/routes.mjs:210-211`).
  - Elk bericht krijgt `eigen`, `reacties`, `antwoorden` en bij antwoorden `draad` met het laatste moment en de voornamen (`chat/routes.mjs:81-96`, `chat/routes.mjs:198`).
  - Het scherm ververst elke `CHAT_MS` (3000 ms) zolang de hash `#chat/<id>` is en het tabblad zichtbaar is; daarna stopt de klok (`werk/scherm.js:4462`, `werk/scherm.js:4627-4629`, `werk/scherm.js:4682`). Op de computer ververst de lijst links mee, eens per vijf rondes (`werk/scherm.js:4649-4654`).
  - Wie omhoog leest, krijgt de knop "Nieuwe berichten" in plaats van naar onderen te springen (`werk/scherm.js:4594-4596`, `werk/scherm.js:4637`).
  - Berichten van dezelfde persoon binnen vijf minuten op dezelfde dag worden gegroepeerd; elke dag krijgt een kopje Vandaag, Gisteren of de datum (`werk/scherm.js:4465-4470`, `werk/scherm.js:4493-4495`).
  - Een ticketsleutel van twee tot vijf hoofdletters met een nummer wordt een link (`werk/scherm.js:4463`).
  - Oudere berichten dan de laatste 200 zijn in het scherm niet op te halen: er is geen route om terug te bladeren (`chat/routes.mjs:192-212`) `[gecontroleerd]`.
- **Gegevens:** leest `chat_gesprek`, `chat_bericht`, `chat_lid`, `chat_reactie`, `gebruiker`, `scherm_sessie`; schrijft `scherm_sessie` als een sessie verloopt (CHT-13).
- **Toets:** `chat/toets.mjs:54` (lezen, verversen met `?na=`), `chat/toets.mjs:270` (draadjes, reacties en typen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/chat/:id'`, `verrijk` | `chat/routes.mjs:192`, `chat/routes.mjs:81` |
| `chatGesprek`, `ververs`, `chatStroom` | `werk/scherm.js:4578`, `werk/scherm.js:4627`, `werk/scherm.js:4475` |
