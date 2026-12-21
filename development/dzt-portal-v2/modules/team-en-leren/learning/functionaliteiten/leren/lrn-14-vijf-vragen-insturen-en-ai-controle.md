# LRN-14 Vijf vragen beantwoorden, insturen en de AI-controle

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een stuk met vragen beantwoordt de stagiair vijf kennisvragen. Tussendoor wordt stil bewaard; insturen sluit de vragen en markeert het stuk als gelezen. Daarna vergelijkt het model elk antwoord met de antwoordrichting (klopt, deels of mist met één zin) en ziet de stagiair de richting. Lukt de controle niet, dan kan hij of zijn begeleider hem opnieuw starten.
- **Stand in v1:** aan, voor stukken met `vragen` (`migraties/1001-learning-vragen.sql:6-7`) `[gecontroleerd]`.
- **Wie:** de stagiair schrijft; de stagiair, zijn begeleider en de eigenaar lezen (RLS, `migraties/1001-learning-vragen.sql:23-26`). Opnieuw controleren: de stagiair of zijn begeleider, niet de agent (`learning/routes.mjs:605-610`).
- **Schermen:** `#stuk/<id>` (`learning.js:574-608`); in het overzicht per stagiair (`learning.js:835-838`).
- **Routes, functie of taak:** `POST /api/learning` met `vragen` (`learning/routes.mjs:597-603`), met `gelezen` en `vragen` (`learning/routes.mjs:447-449`), met `vragencontrole` (`learning/routes.mjs:605-615`); `vragenControle`, `vragenStart`, `controleVerder` (`learning/routes.mjs:115-139`).
- **Regels:**
  - Precies vijf teksten van hooguit 4000 tekens; insturen vraagt bij elke vraag een antwoord; na insturen 409 (`learning/routes.mjs:418-427`).
  - Een stuk met vragen telt pas als gelezen na insturen (`learning/routes.mjs:447-449`).
  - De richting en de controle gaan pas na insturen naar de schil, ook niet via de API (`learning/routes.mjs:51-57`).
  - De controle draait na de transactie, zonder dat insturen erop wacht; een advisory lock wacht op de transactie die hem startte; het resultaat wordt alleen geschreven als de antwoorden niet veranderden (`learning/routes.mjs:105-139`).
  - Een antwoord dat op een wachtwoord lijkt, gaat niet naar het model (`learning/extra.mjs:229-244`, `learning/stof.mjs:51`).
  - De schil vraagt elke 4 seconden opnieuw, hooguit 30 keer; daarna toont hij "duurt erg lang" (`learning.js:600-607`).
- **Gegevens:** schrijft `learning.stukvragen` (antwoorden, `ingestuurd_op`, `controle`); leest `learning.stuk.vragen`.
- **Toets:** `learning/toets.mjs:628`.
- **Zekerheid:** `[gecontroleerd]`. Wat er gebeurt met een controle die `{"bezig": true}` blijft na een herstart: alleen opnieuw controleren via de knop `[gecontroleerd]`; hoe vaak dat voorkomt `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vragenBewaar`, `case 'vragen'`, `case 'vragencontrole'` | `learning/routes.mjs:418`, `learning/routes.mjs:597`, `learning/routes.mjs:605` |
| `vragenblok`, `controleVerder`, `vragenStart` | `learning/routes.mjs:52`, `learning/routes.mjs:115`, `learning/routes.mjs:133` |
| `controlePrompt`, `leesControle` | `learning/extra.mjs:229`, `learning/extra.mjs:246` |
| `vragenBlok`, `vragenUitslag`, `vragenLijst` | `learning.js:574`, `learning.js:600`, `learning.js:590` |
