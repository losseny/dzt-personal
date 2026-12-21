# KTM-47 Ticket- en mailhulpen voor andere modules

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** functies in de bestanden van deze module die andere modules gebruiken zonder dat het Kantoor erbij is: een nieuw ticket in Linear maken, lezen wat er doorgezet is, de open tickets van team Service en het toegewezen werk lezen, een antwoordconcept in Gmail zetten, het adres van een mailontvanger opzoeken, de privétoets op de agenda, de JSON uit een modelantwoord halen en de onderzoeker van Zoek uit.
- **Stand in v1:** aan; geen eigen flag. Na de overstap naar DZT Service (`werk.schrijver` aan) lezen `doorgezet`, `leesService` en `leesToegewezen` uit het portaal (`kantoor/linear.mjs:121-122`, `werk/lezers.mjs:107-108`). `[gecontroleerd]`
- **Wie:** de aanroepende module.
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `maakIssue` (`kantoor/linear.mjs:87-111`; gebruikt door `vandaag/doorzet.mjs:20`, `mail/notion-todo.mjs:20`, `klus/templates.mjs:15`); `doorgezet` (`kantoor/linear.mjs:119-133`); `leesService` en `leesToegewezen` (`kantoor/linear.mjs:150-181`; `werk/lezers.mjs:12`); `isIntern` (`vandaag/open.mjs:12`); `zetConcept` (`kantoor/motor.mjs:483-494`; `ketens/routes.mjs:13`); `mailCollega` (`kantoor/motor.mjs:501-506`; `server.mjs:193`); `zakelijkVoorChief` (`amex/amex.mjs:175`, `dag/routes.mjs:39`, `groei/rapport.mjs:15`); `jsonUit` (`content/routes.mjs:19`, `deel/kern.mjs:6`, `idee/kern.mjs:8`, `werk/projectnotitie.mjs:10`); `vraagClaudeOnderzoek` (`dag/denktank.mjs:152`, `groei/leren.mjs:239`, `learning/stof.mjs:204`, `werk/troubleshoot.mjs:140`, `server.mjs:1689`); `noemtKlant` (`werk/aanvulling.mjs:13`); `openLeads` en `stilleKlanten` (`salesapp/routes.mjs:19-20`).
- **Regels:** `maakIssue`: alleen voor de drie vaste collega's, titel hooguit 200, omschrijving hooguit 2000, een markering in vaste vorm; eerst zoeken op de markering (ook gearchiveerd), dan maken, dan teruglezen; team en leden live uit Linear (`kantoor/linear.mjs:87-111`). `doorgezet`: issues met een markering `doorzet:` die de laatste 14 dagen bijgewerkt zijn, niet geannuleerd (`kantoor/linear.mjs:113-133`). `leesService` hooguit elke 5 minuten, `leesToegewezen` hooguit elke 10 minuten; een mislukte lezing geeft de vorige (`kantoor/linear.mjs:150-181`). `zetConcept`: alleen een concept, nooit versturen (`kantoor/motor.mjs:479-494`).
- **Gegevens:** via Linear, DZT Mail en `werkitem`.
- **Toets:** `kantoor/toets.mjs:271`, `kantoor/toets.mjs:291`, `kantoor/toets.mjs:299`.
- **Zekerheid:** `[gecontroleerd]` voor de functies; hoe de andere modules ze inzetten staat in die modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakIssue`, `doorgezet`, `leesService`, `leesToegewezen`, `zetConcept`, `mailCollega`, `zakelijkVoorChief`, `jsonUit` | `kantoor/linear.mjs:87`, `kantoor/linear.mjs:119`, `kantoor/linear.mjs:150`, `kantoor/linear.mjs:171`, `kantoor/motor.mjs:483`, `kantoor/motor.mjs:501`, `kantoor/bronnen.mjs:172`, `kantoor/werkwoord.mjs:242` |
