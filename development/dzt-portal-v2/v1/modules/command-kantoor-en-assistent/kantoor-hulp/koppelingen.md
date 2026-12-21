# Kantoor-hulp: koppelingen

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules: wat deze module gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| kantoor-motor | `mailRoep` (verzoeken aan DZT Mail) | `kantoor/dossier.mjs:19`, `kantoor/prijsaanvraag.mjs:19` |
| kantoor-motor | `LEVERANCIERS` (de lijst van leveranciers met adres, aanhef en merken; niet gelezen, namen niet overgenomen) | `kantoor/dossier.mjs:22`, `kantoor/prijsaanvraag.mjs:21` |
| kantoor-motor | `vraagClaudeStroom` voor de indeling van feedback | `kantoor/feedback.mjs:91` |
| kantoor-motor | De lus `startKantoor`, `meldRonde` en `kantoorTik` die de dossierronde, de meldingen en de opdrachten van de calculator draaien; `doeZelf` en `beslis` voor Ja en Nee; `maakNieuweMail`; `schrijf`; `DAGLIMIET` | `kantoor/motor.mjs:567-577`, `kantoor/motor.mjs:641-645`, `kantoor/motor.mjs:835-868`, `kantoor/motor.mjs:1120-1161`, `kantoor/routes.mjs:130-170`, `kantoor/kern.mjs:228` |
| mail-en-communicatie (DZT Mail) | `vraagClaudeCli` (model van de calculator) | `kantoor/offerte-binnen.mjs:16`, `kantoor/prijsaanvraag.mjs:24` |
| mail-en-communicatie | De weging (`mail_weging`), de mailacties (`mail_actie`, `mail_actie_beleid`), de concepten en Gmail | zie [gegevens](gegevens.md) |
| sales | `nieuweOfferte` voor een nieuw dossier; `POST /api/offerteconcept` voor het opslaan van de conceptofferte | `kantoor/prijsaanvraag.mjs:23`, `kantoor/prijsaanvraag.mjs:185`, `server.mjs:1809-1813` |
| vandaag-en-dag | `bestandSoort` voor het keuren van het screenshot | `kantoor/feedback.mjs:15` |
| team-en-leren (Learning) | `inLearning` voor de rijbeveiliging | `kantoor/feedback.mjs:14`, `learning/stof.mjs:334` |
| fit (privé, alleen de vindplaats) | `isFitEigenaar` als toets op de eigenaar | `kantoor/feedback.mjs:13`, `fit/routes.mjs:17` |
| platform | `legVast` en `SOORT` (Achtergrond); `push.mjs` (`werkStil`, `STIL_VOOR`); `hulp.mjs` (`audit`, `eis`, `mag`); `db.mjs` | `kantoor/feedback.mjs:18`, `kantoor/dossier.mjs:18`, `kantoor/dossier.mjs:21`, `kantoor/feedback-claude.mjs:89` |
| samenwerking (releases) | `nieuweRelease` bij opgelost | `kantoor/feedback-claude.mjs:80` |
| inbox | `inbox_meld` voor de belletjes | `kantoor/feedback.mjs:127`, `kantoor/feedback-claude.mjs:64` |

## Andere modules: wat die van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| sales | Het scherm van het dossier bij een offerte (`dossierKaart`) en het koppelen | `sales/schermen.js:729`, `sales/schermen.js:2208-2238` |
| sales (Opvolgen) | `dossierLijst` voor de offertedossiers onder Opvolgen | `opvolgen/routes.mjs:13`, `opvolgen/routes.mjs:62` |
| kantoor-motor | `dossierLijst` als context voor Chief; `maakOpvolgconcept`, `maakOfferteUitMail`, `maakPrijsaanvragen`, de meldingen | `kantoor/bronnen.mjs:21`, `kantoor/bronnen.mjs:332`, `kantoor/motor.mjs:35-38` |
| mail-en-communicatie | `herkenAanvraag` in de mailacties; `LEVERANCIERS`, `klantWoorden`, `LOCATIE`, `losIn`, `BEDRAG`, `eigenDeel` in de offertewijziging | `mail/acties.mjs:257`, `mail/acties.mjs:294`, `mail/offertewijziging.mjs:22-23` |
| sales (offerte uit mail) | `eigenDeel`, `klantVoorAanvraag`, `losIn`, `dagVan`, `plusWerkdagen`, `STREEF_NA` | `offerte-uit-mail.mjs:16-18`, `offerte-uit-mail.mjs:103` |
| notities | `losIn` | `notitie-dossier.mjs:26` |
| schil-en-home | De knop Feedback, Mijn meldingen, de check-in en de voortgangsbalk in de schil | `dzt-schil.js:654`, `dzt-schil.js:730-800` |
| home | Feedback in het portaal (`/portaal#feedback`), de regels op Home, de knop Volgende. Kies je dashboard (de pagina `/kies` en sinds 21 december 2026 ook de routes in `kantoor/dashboardkeuze.mjs`) hoort bij home; deze module heeft er geen koppeling meer mee | `portaal/portaal.js:266-267`, `portaal/portaal.js:393-399`, `portaal/portaal.js:1501-1670`, `volgende/volgende.mjs:43` |
| uren | De knop Feedback geven van de Uren-app; het urenrapport toont de meldingen alleen aan de eigenaar | `urenapp/urenapp.js:1613`, `urenapp/routes.mjs:12`, `urenapp/routes.mjs:270` |
| command | De verwijzing naar Feedback in het portaal; `NIET_LOKAAL`; de knop Ja bij een voorstel | `app.js:1433-1434`, `app.js:1519-1523`, `app.js:5093`, `app.js:10463`, `app.js:10479` |
| team-en-leren (seizoen) | Vijf punten per check-in | `migraties/1223-checkin.sql:61` |
| platform | De sloten per host en rol voor de routes van deze module | `server.mjs:239`, `server.mjs:267-268`, `server.mjs:293-294`, `server.mjs:308`, `server.mjs:328`, `server.mjs:349` |

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| DZT Mail (intern, via `mailRoep`) → Gmail | Concepten maken, tekst zetten, in Gmail zetten en teruglezen; nooit versturen | `kantoor/dossier.mjs:163-170`, `kantoor/prijsaanvraag.mjs:242-246` |
| Model (Claude) via `vraagClaudeCli` en `vraagClaudeStroom` | De mailtekst van klant of leverancier (eigen deel) en de tekst van een melding gaan erheen; JSON terug | `kantoor/offerte-binnen.mjs:147`, `kantoor/prijsaanvraag.mjs:193`, `kantoor/feedback.mjs:91` |
| Git en de Windows-taak van de dienst | `feedback-werk.mjs` maakt werkkopieën, voegt samen en herstart | `kantoor/feedback-werk.mjs:29-53` |
| Push naar de eigen toestellen | Aangeboden door de dossierronde en de melding offerte binnen, maar de server geeft `push: null` | `server.mjs:1814-1816` |

## Claude (MCP)

| Tool | Wat | Vindplaats |
|---|---|---|
| `feedback_geven` | Een melding doen via Claude, zonder screenshot, via `POST /api/feedback` (module team-mcp) | `urenmcp/mcp.mjs:512-521` |
| `mijn_meldingen` | De eigen meldingen met fase en versie, via `GET /api/feedback` (module team-mcp) | `urenmcp/mcp.mjs:522-526` |

Deze module heeft zelf geen MCP-tools; de twee tools staan in `urenmcp/mcp.mjs`.
