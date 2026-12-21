# MLW-29 De conceptenstapel lezen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één plek met alle open Gmail-concepten van de gebruiker, rechtstreeks uit Gmail (ook concepten die een sessie of de koppeling maakte), plus de voorstellen die nog alleen in DZT staan. Per kaart: aan wie (met organisatie), onderwerp, waarom (het werkitem of de vraag), de tekst in delen, de bijlagen, een adrescontrole, privé, verborgen en of hij al zelf antwoordde. Daarbij de stand van Verstuur en Verwijder en het blok Verwijderd.
- **Stand in v1:** aan (`mail/routes.mjs:777-795`). `[gecontroleerd]`.
- **Wie:** wie `mail.gebruiken` heeft (`server.mjs:1608`); de Gmail-concepten alleen met een eigen Gmail-koppeling voor concepten (`mail/stapel.mjs:125`); de voorstellen alleen met een `editor`-grant (`mail/stapel.mjs:277-279`). Het agent-account mag de lijst lezen (`server.mjs:381`).
- **Schermen:** Command `#concepten` (`app.js:4627`, `app.js:4658`, MLW-44); het portaal `/#concepten` (`portaal/portaal.js:2067`, MLW-45); de teller in het menu van Command (`app.js:341`); Home, Volgende, de sectie en DZT Sales lezen de lijst ook (`portaal/portaal.js:166`, `volgende/volgende.mjs:39`, `sectie/sectie.mjs:163`, `server.mjs:1001`); het losse venster (`mailclient/scherm.js:233`); de MCP-tool `concepten_lezen` (`mcp-tools.mjs:122-135`).
- **Routes, functie of taak:** `GET /api/v1/concepten` en `GET /api/v1/concepten?teller=1` (`mail/routes.mjs:777-795`); `stapel` (`mail/stapel.mjs:124-152`), `voorstellen` (`mail/stapel.mjs:276-297`), `aantalVoorstellen` (`mail/stapel.mjs:271`), `leesConcept` (`mail/stapel.mjs:64-72`), `deelConcept` (`mail/stapel.mjs:51-62`), `conceptHash` (`mail/stapel.mjs:78-79`), `contextVan` (`mail/stapel.mjs:108-118`), `verwijderdLijst` (`mail/verwijder.mjs:174-183`).
- **Regels:**
  - De voorstellen worden eerst gelezen en blijven zichtbaar bij een Gmail-fout (`mail/routes.mjs:778-787`).
  - Gmail: hooguit 60 concepten worden gelezen, in groepjes van zes tegelijk; `volledig` alleen als de lijst compleet en niet langer dan 60 is (`mail/stapel.mjs:136`, `mail/stapel.mjs:151`). Gelezen concepten staan in een cache in het geheugen op bericht-id, hooguit 300 (`mail/stapel.mjs:81-90`).
  - De tekst wordt gesplitst in eigen tekst, handtekening en citaat; de eerste regel van de eigen handtekening telt als begin van de handtekening (`mail/stapel.mjs:47-62`).
  - De hash over aan, cc, bcc, onderwerp en tekst gaat mee voor Verstuur en Verwijder (`mail/stapel.mjs:74-79`, `mail/stapel.mjs:147`).
  - Waarom: het open werkitem of de vraag uit de weging, nooit bij privé (`mail/stapel.mjs:142`, `mail/stapel.mjs:148`). Bron: `ai`, `dzt` of `gmail` (`mail/stapel.mjs:149`).
  - Al beantwoord: zijn laatste eigen verzonden bericht in het gesprek ligt na het concept (`mail/stapel.mjs:97-106`).
  - Verborgen rijen van concepten die niet meer in Gmail staan, worden opgeruimd bij een volledige lijst (`mail/stapel.mjs:129-133`).
  - De teller doet één verzoek naar Gmail en telt de open voorstellen mee (`mail/stapel.mjs:134`, `mail/routes.mjs:793`).
  - De stand van Verstuur en Verwijder volgt dezelfde volgorde als de functies zelf: lokaal, geen Access, niet de eigenaar, geen toestemming, geen kluis (`mail/routes.mjs:788-791`).
  - Voorstellen: hooguit 60, nieuwste eerst; bij een voorstel van de securitybot de klant, de tussenklant en het aantal updates (`mail/stapel.mjs:279-287`); geen hash of bericht-id, dus geen Verstuur (`mail/stapel.mjs:272-275`).
  - In het log alleen codes (`mail/stapel.mjs:14`, `mail/routes.mjs:784-785`).
- **Gegevens:** leest `mail_concept_verborgen` (en ruimt op), `mail_threads`, `mailbox_grants`, `mail_weging`, `mail_werkitem`, `mail_messages`, `mail_drafts`, `advisory_treffer`, `klant`, `mail_concept_verwijderd`, `klant_contact` (adrescontrole).
- **Toets:** `mail/toets.mjs:3140` (Concepten-stapel, onderdeel 1 op `mail/toets.mjs:3179`); `voorstel-toets.mjs:95`.
- **Zekerheid:** `[gecontroleerd]`. De Gmail-functies `conceptGesprekken`, `conceptLees`, `gekoppeld` en `handtekeningVan` staan in `gmail.mjs` en zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stapel`, `voorstellen`, `leesConcept`, `conceptHash`, `contextVan` | `mail/stapel.mjs:124`, `mail/stapel.mjs:276`, `mail/stapel.mjs:64`, `mail/stapel.mjs:78`, `mail/stapel.mjs:108` |
| De route | `mail/routes.mjs:777` |
