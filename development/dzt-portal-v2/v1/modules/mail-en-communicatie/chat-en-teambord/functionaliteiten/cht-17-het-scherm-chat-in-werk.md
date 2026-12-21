# CHT-17 Het scherm Chat in Werk

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm waarin de chat staat: de lijst van gesprekken en een open gesprek, op de computer naast elkaar en op de telefoon na elkaar.
- **Stand in v1:** aan. Het item Chat staat in de tabbalk van de Werk-schil zonder voorwaarde (`werk/scherm.js:4949-4951`, `werk/scherm.js:4953`).
- **Wie:** wie de Werk-schil opent; de routes beslissen wat er te zien is (CHT-01).
- **Schermen:** `/werk#chat` (de lijst) en `/werk#chat/<id>` (een gesprek) (`werk/scherm.js:4995`, `werk/scherm.js:5006`); `portaal#chat` stuurt door naar `/werk#chat` (`portaal/portaal.js:2788`). Opmaak in `werk/werk.html:254-276`.
- **Routes, functie of taak:** `chatLijst` (`werk/scherm.js:4564-4568`), `chatGesprek` (`werk/scherm.js:4578-4691`), `chatStroom` (`werk/scherm.js:4475-4530`), `chatSchrijf` (`werk/scherm.js:4533-4552`), `chatGesprekken` (`werk/scherm.js:4555-4563`); de routes van CHT-02 tot en met CHT-15.
- **Regels:**
  - Vanaf `CHAT_BREED` (1000 px breed) de gesprekken links en het gesprek rechts, met een open draadje ernaast; smaller één kolom met de link "Alle gesprekken" (`werk/scherm.js:4462`, `werk/scherm.js:4566-4567`, `werk/scherm.js:4685`, `werk/scherm.js:4690`).
  - De titel in de appbalk is de naam van de groep of de collega (`werk/scherm.js:4684`).
  - Onder de lijst de tekst dat alleen leden het gesprek lezen en dat berichten een jaar blijven staan (`werk/scherm.js:4562`).
  - Bovenaan een gesprek: de balk voor scherm delen (CHT-13) en de regel voor Claude (CHT-15); onderaan typen, focus en het schrijfvak (`werk/scherm.js:4685-4689`).
  - Een leeg gesprek toont "Nog geen berichten. Zeg hallo." (`werk/scherm.js:4626`).
  - De hulp van de Werk-schil heeft een regel over Chat (`werk/scherm.js:4789`).
  - Gesprekken en berichten worden op het toestel niet bewaard voor offline (`werk/offline.js:37-42`; `werk/toets-offline.mjs:28`).
- **Gegevens:** geen eigen; via de routes.
- **Toets:** geen toets van het scherm zelf gevonden; `werk/toets-offline.mjs:28` toetst dat `/api/chat` niet bewaard wordt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHERMEN`, de routering van de hash | `werk/scherm.js:4949`, `werk/scherm.js:4995`, `werk/scherm.js:5006` |
| `chatGesprek`, `chatLijst` | `werk/scherm.js:4578`, `werk/scherm.js:4564` |
