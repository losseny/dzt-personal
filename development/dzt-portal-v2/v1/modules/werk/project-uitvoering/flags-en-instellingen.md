# Project-uitvoering: flags en instellingen

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen en beleid

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `voortgang` | Alle routes van Voortgang, de dagronde en Voortgang in Mijn DZT | true | `migraties/1316-voortgang.sql:38-40`; `voortgang/routes.mjs:22`, `voortgang/routes.mjs:144`, `voortgang/routes.mjs:212`, `klantportaal/routes.mjs:365` |
| `werk` (`WERK_VLAG`) | De routes van oplevering, pakbon en Onderweg en `GET /api/projectdocrapport/:id` | false | `migraties/1020-werk.sql:135`; `werk/spiegel.mjs:19`; `oplevering/oplevering.mjs:214`, `oplevering/oplevering.mjs:323`, `pakbon/pakbon.mjs:90`, `ontvangst/ontvangst.mjs:115` |
| `oplevering.akkoord.mail` | Of de uitnodiging en de code van het online akkoord echt verstuurd worden; uit = stand `schaduw` | false | `migraties/1290-oplevering-akkoord.sql:64-66`; `oplevering/akkoord.mjs:23`, `oplevering/akkoord.mjs:77` |
| `licentie.mail` | De afloopmail aan de eigenaar | true | `migraties/1495-licentie-mail.sql:13-14`; `licentie/licentie.mjs:302`, `licentie/licentie.mjs:320` |
| beleid `ontvangst.verzendmail` | Verzendmail op Onderweg: uit, schaduw of aan | schaduw | `migraties/1260-ontvangst.sql:32`; `ontvangst/ontvangst.mjs:22`, `mail/acties.mjs:345` |
| beleid `orders.inkoopstatus` | Licentie vanzelf binnen: uit, schaduw of aan (hoort bij Orders) | `[onbekend]` in deze module | `licentie/licentie.mjs:165`, `orders/inkoopstatus.mjs:22` |

## Instellingen per project of bron

| Instelling | Wat | Beginwaarde | Vindplaats |
|---|---|---|---|
| `oplevering.aan` | De oplevering bestaat voor dit project; gezet met `npm run oplevering` | true bij een nieuwe rij; zonder rij bestaat hij niet | `migraties/1229-oplevering.sql:13`, `scripts/oplevering.mjs:16` |
| `voortgang_bron.dagstatus` | Elke dag om 17:30 een status-PDF en mailvoorstel | false | `migraties/1316-voortgang.sql:27` |
| `voortgang_bron.taal` | Taal van de status-PDF en de mail | `en` | `migraties/1316-voortgang.sql:26` |
| `pakbon.taal` | Taal van de pakbon; standaard die van de klant | `nl` | `migraties/1337-pakbon-taal.sql:3`, `pakbon/pakbon.mjs:126` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Items in Voortgang | hooguit 2000 | `voortgang/voortgang.mjs:13` |
| Sheet als xlsx | hooguit 8000000 bytes; wachttijd Drive 60000 ms | `voortgang/routes.mjs:24`, `voortgang/routes.mjs:68` |
| Dagronde Voortgang | vanaf 17:30 Amsterdam | `voortgang/routes.mjs:214` |
| Mastersheet | `leesXlsx` met hooguit 20000000 | `scope/scope.mjs:25` |
| Eigen punten per oplevering | hooguit 100 | `oplevering/oplevering.mjs:37` |
| Handtekening | 200 tot 200000 bytes; verzoek hooguit 300000 bytes | `oplevering/oplevering.mjs:37`, `oplevering/oplevering.mjs:74`, `server.mjs:1621` |
| Opmerking per punt, algemene opmerking | 1000 en 2000 tekens | `oplevering/oplevering.mjs:338`, `oplevering/oplevering.mjs:365` |
| Online akkoord | link 30 dagen, code 10 minuten, sessie 60 minuten, 3 codemails per uur, 5 pogingen per code, 10 uitnodigingen per dag, 10 foute codes in 24 uur | `oplevering/akkoord.mjs:25` |
| Publieke akkoordroutes | 20 verzoeken per IP in 600000 ms; verzoek hooguit 4096 bytes | `server.mjs:1266-1273`, `server.mjs:1395-1396` |
| Pakbon | 1 tot 200 regels, aantal 1 tot 100000, datum hooguit 366 dagen terug en 31 dagen vooruit | `pakbon/pakbon.mjs:25`, `pakbon/pakbon.mjs:57`, `pakbon/pakbon.mjs:123` |
| Getekende pakbon | hooguit 10 MB; verzoek hooguit 14500000 bytes | `pakbon/pakbon.mjs:26`, `server.mjs:1621` |
| Lijst van pakbonnen | hooguit 500 | `pakbon/pakbon.mjs:101` |
| Foto bij Binnen | hooguit 4000000 bytes; scherm verkleint tot 1600 px; verzoek hooguit 7100000 bytes | `ontvangst/ontvangst.mjs:24`, `ontvangst/scherm.js:14`, `server.mjs:1621` |
| Onderweg | Binnen van de laatste 14 dagen; Ongedaan tot 7 dagen; hooguit 50 losse pakketten | `ontvangst/ontvangst.mjs:24`, `ontvangst/ontvangst.mjs:143-144` |
| Verwachte datum | tot 60 dagen vooruit | `ontvangst/ontvangst.mjs:54` |
| Push bij Binnen | hooguit 20 per ronde | `ontvangst/ontvangst.mjs:235` |
| Licentieronde | 20 nieuwe berichten per ronde, 100 per zoekvraag, binnen alleen bij een agreement van de laatste 45 dagen | `licentie/licentie.mjs:30`, `licentie/licentie.mjs:237` |
| Care-kleur | oranje bij minder dan 60 dagen | `licentie/licentie.mjs:108` |
| Herinnering en afloopmail | 90 dagen vooraf en op de einddatum tot 30 dagen erna; mail niet van 20:00 tot 08:00 | `regels/kern.mjs:140-146`, `licentie/licentie.mjs:320` |

## Op het toestel

Niets. De opleverpagina houdt naam, namens en tekenvlak alleen in het geheugen tot een ander project of het tekenen (`oplevering/scherm.js:8`, `oplevering/scherm.js:207`); de akkoordpagina bewaart niets in de browser (`oplevering/akkoord.js:1-2`).
