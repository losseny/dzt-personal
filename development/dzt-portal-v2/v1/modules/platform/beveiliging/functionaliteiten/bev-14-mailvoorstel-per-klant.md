# BEV-14 Mailvoorstel per klant aan het technisch contact

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem zet per klant één mailvoorstel klaar in de mailbox van de eigenaar in Command, gericht aan de contactpersonen die op de klantkaart technisch contact zijn, met alle open updates van die klant in de opmaak van de huisstijl. Er wordt niets in Gmail gezet en niets verstuurd.
- **Stand in v1:** schaduw: achter de flag `beveiliging.voorstel` (beginwaarde true, `migraties/1460-securitybot-voorstel-uit.sql:6`) en alleen in de stand `aan` (`beveiliging/bot.mjs:229-231`).
- **Wie:** niemand start het; het voorstel komt in de mailbox waar de eigenaar `editor` is (`beveiliging/melding.mjs:132-134`, `voortgang/routes.mjs:108`).
- **Schermen:** geen eigen scherm. Het voorstel staat in de stapel met voorstellen in Command (module Mail) met het label "beveiligingsupdate" en op de kaart de klant, de klant waar hij via loopt en het aantal updates (`app.js:4609`, `mail/stapel.mjs:282-287`).
- **Routes, functie of taak:** geen route; `voorstelRonde` (`beveiliging/melding.mjs:126-157`) vanuit `beveiligingRonde` (`beveiliging/bot.mjs:231`); `klantMail` (`beveiliging/melding.mjs:96-119`).
- **Regels:**
  - Niet zonder eigenaar en niet met de vlag uit (`beveiliging/melding.mjs:127`). Zonder mailbox voor de eigenaar: geen voorstellen, met de code `geen_mailbox` (`beveiliging/melding.mjs:133-134`).
  - Alleen treffers met de stand `nieuw` of `ticket` waarvan `mail_voorstel` leeg is, gegroepeerd per klant; er is geen filter op contract (`beveiliging/melding.mjs:128-130`, `beveiliging/melding.mjs:136`).
  - Hooguit `VOORSTEL_MAX` (10) voorstellen per ronde (`beveiliging/melding.mjs:87`, `beveiliging/melding.mjs:139`).
  - Ontvangers: de contactpersonen van de klant en van de klant waar hij via loopt met het veld Technisch contact aan. Zonder zo'n contact komt er geen voorstel; de klant wordt geteld in `zonder_technisch` (`beveiliging/melding.mjs:140-141`, `voortgang/routes.mjs:57-58`).
  - Twee varianten van de tekst: met contract ("wij plannen ze voor jullie in") en zonder contract (eerst een offerte); de variant volgt het contract van de eerste treffer van de klant (`beveiliging/melding.mjs:101-114`, `beveiliging/melding.mjs:145`).
  - De mail noemt per update de titel, of hij misbruikt wordt, de uiterste datum en de namen van de apparaten; hooguit acht updates; geen IP-adres, login of wachtwoord (`beveiliging/melding.mjs:94`, `beveiliging/melding.mjs:109`, `beveiliging/melding.mjs:142-144`). De uiterste datum telt vanaf de dag waarop de treffer is gemaakt (`beveiliging/melding.mjs:143`).
  - Het onderwerp bevat de klantnaam zonder het nummer ervoor (`beveiliging/melding.mjs:101`). De mail sluit af met een link naar het tabblad Security van My DZT voor die klant (`beveiliging/melding.mjs:115`).
  - Het concept wordt gemaakt met een vaste sleutel per klant en hoogste treffer-id, zodat dezelfde ronde geen tweede maakt; de tekst wordt alleen gezet als het concept nog op revisie 1 staat (`beveiliging/melding.mjs:146-150`).
  - Het concept krijgt `bron = 'ai'` en `voorstel = 'beveiliging'`; de opgemaakte versie alleen bij het eerste klaarzetten (`beveiliging/melding.mjs:152`).
  - De treffers krijgen het id van het concept in `mail_voorstel` (`beveiliging/melding.mjs:153`).
  - Een fout in deze stap houdt de ronde niet tegen: de uitkomst is dan nul voorstellen met een code (`beveiliging/bot.mjs:231`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `gebruiker`, `projectdoc`, `feature_flag` en via andere modules de contactpersonen en de mailbox; schrijft `mail_drafts` en `advisory_treffer.mail_voorstel`.
- **Toets:** `beveiliging/toets.mjs:216-259`.
- **Zekerheid:** `[gecontroleerd]`; `maakConcepten`, `metTransactie`, `mailHtml` en `mailTekst` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstelRonde`, `klantMail`, `VOORSTEL`, `VOORSTEL_MAX` | `beveiliging/melding.mjs:126`, `beveiliging/melding.mjs:96`, `beveiliging/melding.mjs:23`, `beveiliging/melding.mjs:87` |
| `contactenVan`, `mailboxVan` (module Voortgang) | `voortgang/routes.mjs:57`, `voortgang/routes.mjs:108` |
| Het vinkje technisch contact (module Klanten) | `klanten/routes.mjs:399`, `werk/scherm.js:799` |
| De kaart in de stapel (module Mail) | `mail/stapel.mjs:282` |
| De soort `beveiliging` op `mail_drafts` en de kolom `mail_voorstel` | `migraties/1445-securitybot-melding.sql:32-39`, `migraties/1445-securitybot-melding.sql:9` |
