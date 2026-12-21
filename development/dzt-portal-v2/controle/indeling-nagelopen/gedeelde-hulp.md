# Indeling nagelopen: gedeelde hulp

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Soort D, 12 meldingen.** Een bestand of functie staat bij één module maar wordt door veel modules gebruikt.

| Bestand of functie | Staat nu bij | Gebruik volgens `scripts/gebruik.py` |
|---|---|---|
| `geld.mjs` | `facturen` | facturen (2), prive (2), offertes (2), declaraties, harvest-en-overstap, payroll, vandaag-en-dag |
| `factuur_pdf.mjs` (de PDF-motor) | `facturen` | project-uitvoering (3), projecten (3), klantportaal (2), learning (2), verslag-en-opnames (2) en meer; zie het gebruik per bestand |
| `gmail.mjs` | `mail-kern` | facturen, project-uitvoering, mail-weging-en-concepten, offertes, uitrol-en-bewaking, server, service (elk 1) |
| `kantoor/leveranciers.mjs` | `kantoor-motor` | orders-en-po (3), kantoor-hulp (2), schil, klanten, mail-kern, project-uitvoering, offertes, server |
| `kantoor/linear.mjs` | `kantoor-motor` | service (2), vandaag-en-dag (2), kantoor-motor, mail-naar-werk, projecten |
| `klantportaal/smtp.mjs` | `klantportaal` | uitrol-en-bewaking (2), server, service; geen bestand van klantportaal buiten de toets |
| `klantportaal/webauthn.mjs` | `klantportaal` | identiteit (1), klantportaal (1) |
| `mail/planblok.mjs` (feestdag, `VRIJ`, `SPORT`, `WERKDAG`) | `mail-naar-werk` | vandaag-en-dag (3), hr-en-offboarding (2), mail-kern (2), bank-en-amex, beveiliging, profiel-en-team, werknemers-en-locatie en meer |
| `mail/stil.mjs` (`werkdagenTussen`) | `mail-weging-en-concepten` | hr-en-offboarding (2), klanten, mail-kern, orders-en-po, server |
| `mail/weging.mjs` (`vraagClaudeCli`, de AI-aanroep) | `mail-weging-en-concepten` | vandaag-en-dag (4), mail-weging-en-concepten (4), mail-naar-werk (3), prive (2) en meer |
| `learning/stof.mjs` (`inLearning`) | `learning` | learning (4), kantoor-hulp (2), hr-en-offboarding, kantoor-motor, samenwerking, uitrol-en-bewaking, server |
| `po/pdftekst.py` | `orders-en-po` | inkoop, project-uitvoering, orders-en-po (elk 1) |

**Oordeel:** de meldingen kloppen met de code: deze bestanden worden door meer modules gebruikt dan alleen de module waar ze staan. Bij `klantportaal/smtp.mjs` gebruikt buiten de toets geen enkel bestand van klantportaal het.

**Besluit nodig (Losseny):** laten staan en als koppeling noemen (de stand nu), of een eigen module voor gedeelde hulp onder `platform/` maken. Bij vijf van de twaalf gaat het om één functie in een groter bestand (`planblok`, `stil`, `weging`, `stof`, `linear`); die kan de indeling niet los toewijzen.

## De meldingen, letterlijk

### Gemeld door `facturen`

- factuur_pdf.mjs is naast de factuur-PDF de gedeelde PDF-motor (maakPdf, ASSETS, POPPINS) voor ongeveer twintig modules; mogelijk eerder een gedeeld onderdeel dan facturen
- geld.mjs wordt door tien bestanden in andere modules gebruikt (sales, harvest, financien, payroll, declaraties, vandaag); mogelijk eerder een gedeeld onderdeel dan facturen

### Gemeld door `kantoor-motor`

- kantoor/leveranciers.mjs: hoort bij de module die Producten › Leveranciers en inkoop beheert (offertes of inkoop/orders); gebruikt door huisstijl, klanten/nieuw, mail/regeltabel, ontvangst, orders, po en producten.mjs
- kantoor/linear.mjs (maakIssue, doorgezet, leesService, leesToegewezen): grotendeels gebruikt door vandaag-en-dag (doorzetten, Open), werk (lezers) en mail (notion-todo); alleen toewijzen, opmerking en statusvraag zijn van het Kantoor

### Gemeld door `klantportaal`

- klantportaal/smtp.mjs: gedeelde verzendweg, ook gebruikt door werk/escalatie.mjs, wachter.mjs, inkoop, verkoop, declaraties en AMEX via klantRelay; past bij geheimen-en-koppelingen of een mailmodule
- klantportaal/webauthn.mjs en de TOTP-functies in klantportaal/login.mjs: ook gebruikt door eigenaarslot/slot.mjs (identiteit)

### Gemeld door `learning`

- learning/stof.mjs (de functie inLearning): de transactiehulp met learning.ik en learning.eigenaar wordt door uren, profiel-en-team, kantoor, hr en releases gebruikt; hij hoort eerder bij server of achtergrond dan bij de lesstof

### Gemeld door `mail-kern`

- gmail.mjs: de tweede Gmail-koppeling per persoon (concepten, Verzonden, pdf-delen, handtekening), vooral gebruikt door concepten, offertes, facturen en inkoop; hoort eerder bij mail-weging-en-concepten of een gedeelde Google-module

### Gemeld door `mail-naar-werk`

- mail/planblok.mjs (deel): feestdag, VRIJ, SPORT en WERKDAG zijn een gedeelde hulp die door ruim tien andere modules wordt gebruikt; beschreven als MLN-24

### Gemeld door `mail-weging-en-concepten`

- mail/weging.mjs (deel: vraagClaudeCli, cliTekst, vindClaude op regels 66-118): de centrale AI-aanroep die groei, learning, kantoor, werk, salesapp en server gebruiken; past bij achtergrond-en-ai (ACH), naast ai-route.mjs en privacyfilter.mjs
- mail/stil.mjs (deel: werkdagenTussen op regel 31): een algemene datumhulp die ook hr, orders, klanten en offboarding gebruiken; het past bij een gedeelde hulp en niet alleen bij mail

### Gemeld door `orders-en-po`

- po/pdftekst.py met pdfTekst in po/po.mjs: een algemeen hulpmiddel dat van een PDF tekst maakt. Het wordt ook gebruikt door offertes (sales.mjs:30), inkoop (inkoop/inkoop.mjs:187, server.mjs:1974) en licentie (licentie/licentie.mjs:397). Het past beter bij een gedeelde of platform-module dan bij alleen orders-en-po. Hier wel beschreven als ORD-21.
