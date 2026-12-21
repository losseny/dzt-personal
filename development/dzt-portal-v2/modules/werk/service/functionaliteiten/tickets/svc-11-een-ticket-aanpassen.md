# SVC-11 Een ticket aanpassen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** status (ook Wacht met op wie), titel, omschrijving, klant, project, wie, prioriteit, deadline, inkoopstap, labels, de titel voor de klant en Niet tonen in Mijn DZT. Eén schrijfpad voor het detail, Wie doet wat, het Dev-bord, de bulk en de koppeling.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` alle velden; `werk.eigen` alleen de status (en SVC-12) van zijn eigen item (`werk/routes.mjs:172-188`, `werk/scherm.js:1574`).
- **Schermen:** het blad Aanpassen (`werk/scherm.js:1522-1575`); Prio en Overdragen in Wie doet wat (SVC-45); slepen op het Dev-bord (SVC-52).
- **Routes, functie of taak:** `PUT /api/werk/:id` (`werk/routes.mjs:439`) via `wijzig()` (`werk/routes.mjs:169-245`).
- **Regels:** met `row_version`; verouderd geeft 409 (`werk/routes.mjs:133`). Status uit de vaste lijst; Wacht vraagt `wacht_op` (`werk/routes.mjs:173-174`). Een ticket naar een dichte status alleen met de sluitopmerking (SVC-14, `werk/routes.mjs:181-182`). Een pooltaak: Klaar van wie niet het team is wordt Review; die zet hem niet op Geannuleerd of Dubbel (`werk/routes.mjs:177-178`). Klant moet bestaan; een project moet van de klant zijn; past het project na een andere klant niet meer, dan gaat het eraf met de fase (`werk/routes.mjs:193-200`). Wie: iemand uit `TEAM`, niemand, of wie er al op staat (`werk/routes.mjs:202`). Prioriteit 0 tot 4, inkoop 1 tot 5 (`werk/routes.mjs:205`, `werk/routes.mjs:212`). Titel voor de klant hooguit 200 tekens (`werk/routes.mjs:209`). Labels: hooguit 20, uit de lijst en niet gearchiveerd, behalve wat er al op stond (`werk/routes.mjs:225-231`). Zonder echte wijziging geen schrijfactie (`werk/routes.mjs:234-235`). Een wijziging van status, toewijzing en andere velden wordt een gebeurtenis in het werklog; bij titel, omschrijving en klanttitel alleen dat ze wijzigden, niet de tekst (`werk/routes.mjs:238-242`). Bij overdragen staat de vorige eigenaar erbij (`werk/routes.mjs:239`). Audit `werkitem.gewijzigd` (`werk/routes.mjs:243`). Het scherm stuurt de omschrijving, klant en project alleen mee als ze echt wijzigden (`werk/scherm.js:1557-1561`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`; leest `klant`, `project`, `werklabel`, `gebruiker`.
- **Toets:** `werk/toets-service.mjs`; `werk/toets-b.mjs` (één schrijfpad).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wijzig`, `'PUT /api/werk/:id'` | `werk/routes.mjs:169`, `werk/routes.mjs:439` |
| `STATUSSEN`, `categorie`, `WACHT_OP` | `werk/kern.mjs:6-9`, `werk/routes.mjs:37` |
| `aanpasBlad` | `werk/scherm.js:1522` |
