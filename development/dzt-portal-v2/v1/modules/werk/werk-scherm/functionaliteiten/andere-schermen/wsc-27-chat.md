# WSC-27 Chat

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk hoort dit scherm bij de module chat-en-teambord (`chat/`). Hier staat alleen wat het scherm in de schil doet.

- **Wat:** gesprekken met een collega of een groep van het team. Op de computer de gesprekken links en het gesprek rechts; berichten per persoon met foto en een kopje per dag; reacties, draadjes van één laag, "is aan het typen", gelezen, een ticketsleutel als link en een nieuw gesprek of een groep.
- **Stand in v1:** aan; de knop Chat staat in de tabbalk voor iedereen (`werk/scherm.js:4949`). `[gecontroleerd]` voor het scherm.
- **Wie:** alleen wie in het gesprek zit, ook voor de eigenaar (commentaar `werk/scherm.js:4455`); de route beslist.
- **Schermen:** `#chat` (`chatLijst`, `werk/scherm.js:4564-4568`), `#chat/<id>` (`chatGesprek`, `werk/scherm.js:4578-4692`), het blad Nieuw gesprek (`werk/scherm.js:4569-4577`).
- **Routes, functie of taak:** `GET /api/chat`, `POST /api/chat` (nieuw gesprek); `GET /api/chat/:id` met `?na=` en `?draad=`; `POST /api/chat/:id` met `tekst`, `ouder`, `gelezen`, `typt`, `reactie` of `dringend`; `POST /api/chat/:id/koppelbaar` (`werk/scherm.js:4484`, `werk/scherm.js:4540`, `werk/scherm.js:4565`, `werk/scherm.js:4574`, `werk/scherm.js:4580`, `werk/scherm.js:4593`, `werk/scherm.js:4606`, `werk/scherm.js:4631`, `werk/scherm.js:4667`, `werk/scherm.js:4679`).
- **Regels:**
  - Zolang het gesprek in beeld is, vraagt het scherm elke 3000 ms om nieuwe berichten (`CHAT_MS`, `werk/scherm.js:4462`, `werk/scherm.js:4682`).
  - Het brede beeld begint bij 1000 px (`CHAT_BREED`, `werk/scherm.js:4462`, `werk/scherm.js:4566`).
  - Gelezen staat onder je laatste bericht zolang dat het laatste is: bij één collega Gelezen of Verstuurd, bij een groep wie het las (`werk/scherm.js:4583-4592`).
  - Een sleutel als SER-412 in een bericht wordt een link (`werk/scherm.js:4463`).
- **Gegevens:** de tabellen achter `/api/chat` horen bij de module chat-en-teambord.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor 4455-4475 en 4564-4600; de rest alleen op de aanroepen van `api(`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chatStroom`, `chatSchrijf`, `chatGesprekken`, `chatLijst`, `nieuwGesprekBlad`, `chatGesprek` | `werk/scherm.js:4475`, `werk/scherm.js:4533`, `werk/scherm.js:4555`, `werk/scherm.js:4564`, `werk/scherm.js:4569`, `werk/scherm.js:4578` |
