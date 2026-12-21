# Server: achtergrondtaken

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module server heeft geen eigen ronde. `server.mjs` meldt wel bijna alle achtergrondtaken van het portaal aan (SRV-05, [functionaliteit](functionaliteiten/proces/srv-05-achtergrondtaken-registreren.md)). De tabel hieronder is de lijst van die aanmeldingen: 85 aanroepen van `elke(` in `server.mjs`. Wat een ronde doet, staat bij de module van de functie die hij aanroept.

Gemaakt door te zoeken op `elke('` in `server.mjs`. De soort komt uit `SOORT` in `achtergrond.mjs:38`. Het interval is de tekst uit de code (milliseconden), niet uitgerekend. De kolom Roept aan noemt hooguit drie geïmporteerde functies die in het blok van de taak voorkomen, met het bestand waar ze vandaan komen (`server.mjs:14-219`); het is een zoekresultaat, geen beschrijving van de ronde. "Alleen zonder `UREN_PG`" is ja als de aanmelding binnen het blok `server.mjs:2262-2410` staat.

| Taak | Soort | Interval (code) | Roept aan | Alleen zonder `UREN_PG` | Vindplaats |
|---|---|---|---|---|---|
| `privacyfilter` | regel | `10 * 60e3` | `laadFilter` (`privacyfilter.mjs`) | nee | `server.mjs:1746` |
| `ai-route` | regel | `10 * 60e3` | `laadRoute` (`ai-route.mjs`) | nee | `server.mjs:1749` |
| `keten-beantwoord` | regel | `5 * 60e3` | `beantwoordRonde` (`ketens/mailsync.mjs`) | nee | `server.mjs:1820` |
| `kantoor-opener` | regel | `2 * 60e3` | `warmOpener` in `server.mjs:1828` (roept `app.kantoor.opener` aan) | nee | `server.mjs:1830` |
| `keten-vanzelf` | regel | `5 * 60e3` | `wachtstapRonde` (`ketens/mailsync.mjs`), `volgendeRonde` (`ketens/mailsync.mjs`) | nee | `server.mjs:1833` |
| `mail-sync` | regel | `15_000` | `plaatsVerzonden` (`mail/verzonden.mjs`), `syncRonde` (`mail/gmail-dienst.mjs`), `deelIn` (`mail/regels.mjs`) | nee | `server.mjs:1843` |
| `mail-concept-opdracht` | ai | `2 * 60e3` | `conceptOpdrachtRonde` (`mail/concept-opdracht.mjs`) | nee | `server.mjs:1859` |
| `mail-ronde` | ai | `5 * 60e3` | `mailRonde` (`mail/mailronde.mjs`) | nee | `server.mjs:1867` |
| `mail-koppelregel` | regel | `10 * 60e3` | `koppelRonde` (`mail/koppelregel.mjs`) | nee | `server.mjs:1873` |
| `mail-projectlog` | regel | `10 * 60e3` | `projectlogRonde` (`mail/projectlog-regel.mjs`) | nee | `server.mjs:1879` |
| `mail-filter` | regel | `60e3` | `filterRonde` (`mail/filter.mjs`) | nee | `server.mjs:1885` |
| `mail-samenvatting` | ai | `2 * 60e3` | `samenvatRonde` (`mail/samenvatting.mjs`) | nee | `server.mjs:1887` |
| `mail-projectbijlage` | regel | `10 * 60e3` | `bijlageRonde` (`mail/projectbijlage.mjs`) | nee | `server.mjs:1889` |
| `mail-weging` | ai | `60_000` | `weegRonde` (`mail/weging.mjs`), `actieRonde` (`mail/acties.mjs`), `voerActiesUit` (`mail/notion-todo.mjs`) | nee | `server.mjs:1896` |
| `mail-planblok` | regel | `15 * 60e3` | `planblokRonde` (`mail/planblok.mjs`) | nee | `server.mjs:1919` |
| `reiskosten` | regel | `30 * 60e3` | `werkblokVoorstel` (`mail/planblok.mjs`), `zetWerkblok` (`mail/planblok.mjs`), `reiskostenRonde` (`reiskosten.mjs`) | nee | `server.mjs:1926` |
| `seizoen-moeilijkheid` | ai | `30 * 60e3` | `moeilijkheidRonde` (`seizoen/routes.mjs`) | nee | `server.mjs:1940` |
| `document-kopie` | regel | `5 * 60e3` | `kopieRonde` (`documenten/routes.mjs`) | nee | `server.mjs:1945` |
| `offerte-uit-mail` | ai | `2 * 60e3` | `offerteUitMailRonde` (`offerte-uit-mail.mjs`) | nee | `server.mjs:1949` |
| `po` | regel | `10 * 60e3` | `poRonde` (`po/po.mjs`), `maakHaal` (`harvest.mjs`), `maakConcepten` (`mail/concepten.mjs`) | nee | `server.mjs:1956` |
| `inkoop-label` | regel | `60 * 60e3` | `labelRonde` (`inkoop/inkoop.mjs`) | nee | `server.mjs:1965` |
| `inkoop-exact` | regel | `60e3` | `exactRonde` (`inkoop/exact.mjs`), `labelVerplaatsRonde` (`inkoop/exact.mjs`), `verkoopRonde` (`inkoop/exact.mjs`) | nee | `server.mjs:1972` |
| `harvest-facturen` | regel | `10 * 60e3` | `importeerFacturen` (`harvest.mjs`) | nee | `server.mjs:1986` |
| `docmap` | regel | `10 * 60e3` | `docmapRonde` (`docmap/docmap.mjs`) | nee | `server.mjs:1995` |
| `voortgang` | regel | `60 * 60e3` | `voortgangRonde` (`voortgang/routes.mjs`) | nee | `server.mjs:2002` |
| `declaratie-bundel` | regel | `60 * 60e3` | `declaratieRonde` (`declaraties/bundel.mjs`) | nee | `server.mjs:2010` |
| `amex-voorstel` | ai | `6 * 60 * 60e3` | `amexDeelIn` (`amex/amex.mjs`), `amexAgenda` (`amex/amex.mjs`), `amexVoorstel` (`amex/amex.mjs`) | nee | `server.mjs:2020` |
| `amex-fleur` | regel | `60 * 60e3` | `amexFleurRonde` (`amex/fleurmail.mjs`) | nee | `server.mjs:2028` |
| `payroll` | regel | `60 * 60e3` | `payrollRonde` (`payroll/payroll.mjs`), `maakConcepten` (`mail/concepten.mjs`), `metTransactie` (`mail/gmail-dienst.mjs`) | nee | `server.mjs:2033` |
| `mail-stil` | regel | `30 * 60e3` | `stilRonde` (`mail/stil.mjs`) | nee | `server.mjs:2043` |
| `fit-coach` | regel | `60_000` | `coach.tik` van `maakFitCoach` (`fit/coach.mjs`) | nee | `server.mjs:2052` |
| `fit-agenda` | regel | `30 * 60_000` | `fitWaarneming` (`fit/coach.mjs`) | nee | `server.mjs:2053` |
| `werk-spiegel` | regel | `15 * 60_000` | `spiegelRonde` (`werk/spiegel.mjs`) | nee | `server.mjs:2059` |
| `projecttaken-notion` | regel | `60_000` | `uitwisselen` (`werk/projecttaken.mjs`) | nee | `server.mjs:2075` |
| `triage` | regel | `15 * 60_000` | `triageRonde` (`triage/ronde.mjs`) | nee | `server.mjs:2084` |
| `bundel` | regel | `5 * 60e3` | `bundelRonde` (`meldingen/bundel.mjs`) | nee | `server.mjs:2093` |
| `ontvangst-push` | regel | `60e3` | `ontvangstPushRonde` (`ontvangst/ontvangst.mjs`), `stilUur` (`push.mjs`) | nee | `server.mjs:2103` |
| `learning-push` | regel | `5 * 60e3` | `learningPushRonde` (`learning/push.mjs`) | nee | `server.mjs:2107` |
| `uren-herinnering` | regel | `5 * 60e3` | `leesAgendaKort` (`agenda.mjs`), `afwezigInAgenda` (`urenapp/herinnering.mjs`), `urenHerinnerRonde` (`urenapp/herinnering.mjs`) | nee | `server.mjs:2114` |
| `seizoen-push` | regel | `15 * 60e3` | `seizoenPushRonde` (`seizoen/push.mjs`) | nee | `server.mjs:2122` |
| `teambord` | regel | `60e3` | `teambordRonde` (`teambord/routes.mjs`) | nee | `server.mjs:2131` |
| `werk-push` | regel | `60e3` | `werkPushRonde` (`werk/push.mjs`) | nee | `server.mjs:2136` |
| `support-escalatie` | regel | `5 * 60e3` | `escalatieRonde` (`werk/escalatie.mjs`), `triageOchtend` (`werk/escalatie.mjs`) | nee | `server.mjs:2147` |
| `werk-overdracht` | regel | `5 * 60e3` | `overdrachtRonde` (`werk/overleg.mjs`) | nee | `server.mjs:2155` |
| `werk-terugkerend` | regel | `3600e3` | `terugkerendRonde` (`werk/terugkerend.mjs`) | nee | `server.mjs:2160` |
| `werk-stagepool` | regel | `3600e3` | `poolRonde` (`werk/stagepool.mjs`) | nee | `server.mjs:2167` |
| `care-reis` | regel | `3600e3` | `careReisRonde` (`care/ronde.mjs`) | nee | `server.mjs:2176` |
| `care-rapport` | regel | `3600e3` | `careRapportRonde` (`care/rapport.mjs`) | nee | `server.mjs:2186` |
| `beveiliging` | regel | `30 * 60e3` | `beveiligingRonde` (`beveiliging/bot.mjs`) | nee | `server.mjs:2194` |
| `beveiliging-tekst` | ai | `30 * 60e3` | `beveiligingTekstRonde` (`beveiliging/bot.mjs`) | nee | `server.mjs:2199` |
| `care-rapport-tekst` | ai | `5 * 60e3` | `careTekstRonde` (`care/rapport.mjs`) | nee | `server.mjs:2200` |
| `werk-intake` | regel | `60e3` | `intakeRonde` (`werk/support.mjs`) | nee | `server.mjs:2203` |
| `opruimen` | regel | `3600e3` | `ruimOp` (`achtergrond.mjs`), `werknemersOpruimen` (`werknemers/routes.mjs`) | nee | `server.mjs:2208` |
| `webaanvraag` | regel | `5 * 60e3` | `webRonde` (`webaanvraag/aanvraag.mjs`) | nee | `server.mjs:2213` |
| `inbox-fases` | regel | `3600e3` | de SQL-functie `inbox_fases_laat()` | nee | `server.mjs:2219` |
| `conceptkopie-opruimen` | regel | `3600e3` | `wisOudeKopieen` (`mail/verwijder.mjs`) | nee | `server.mjs:2221` |
| `locatie-opruimen` | regel | `3600e3` | `ruimStandOp` (`locatie/routes.mjs`) | nee | `server.mjs:2223` |
| `werknemers` | regel | `60e3` | `werknemersRonde` (`werknemers/routes.mjs`) | nee | `server.mjs:2224` |
| `feedback-kijker` | regel | `15 * 60e3` | `rondeStand` (`kantoor/feedback-claude.mjs`) | nee | `server.mjs:2227` |
| `learning-week` | ai | `30 * 60e3` | `learningWeekRonde` (`learning/stof.mjs`) | nee | `server.mjs:2234` |
| `groei-leren` | ai | `30 * 60e3` | `lerenRonde` (`groei/leren.mjs`) | nee | `server.mjs:2242` |
| `groei-rapport` | ai | `15 * 60e3` | `rapportRonde` (`groei/rapport.mjs`) | nee | `server.mjs:2249` |
| `board-tips` | ai | `15 * 60e3` | `tipsRonde` (`kantoor/tips.mjs`) | nee | `server.mjs:2256` |
| `handtekening` | regel | `24 * 3600e3` | `synchroniseerHandtekening` (`gmail.mjs`) | ja | `server.mjs:2271` |
| `offboarding` | regel | `3600e3` | `offboardingRonde` (`offboarding/routes.mjs`) | ja | `server.mjs:2273` |
| `wispr` | regel | `15 * 60e3` | `wisprRonde` (`wispr/lezer.mjs`) | ja | `server.mjs:2275` |
| `regels` | regel | `15 * 60e3` | `regelRonde` (`regels/routes.mjs`) | ja | `server.mjs:2288` |
| `idee` | ai | `2 * 60e3` | `ideeRonde` (`idee/routes.mjs`) | ja | `server.mjs:2291` |
| `projectnotitie` | ai | `2 * 60e3` | `notitieRonde` (`werk/projectnotitie.mjs`), `wek` (`achtergrond.mjs`) | ja | `server.mjs:2300` |
| `deel` | ai | `2 * 60e3` | `deelRonde` (`deel/routes.mjs`), `wek` (`achtergrond.mjs`) | ja | `server.mjs:2307` |
| `content` | ai | `60e3` | `contentRonde` (`content/routes.mjs`) | ja | `server.mjs:2312` |
| `stemnotitie` | ai | `60e3` | `app.stemNu` (`server.mjs:1092`, roept `stemRonde` uit `stemnotitie/routes.mjs` aan) | ja | `server.mjs:2314` |
| `stemnotitie-opruimen` | regel | `24 * 3600e3` | `stemOpruimen` (`stemnotitie/routes.mjs`) | ja | `server.mjs:2315` |
| `meeting-voorbereiding` | ai | `15 * 60e3` | `app.voorbereiding` (`server.mjs:1686`) | ja | `server.mjs:2317` |
| `notitie-dossier` | ai | `30_000` | `dossierRonde` (`notitie-dossier.mjs`), `dossierNaarNotion` (`notitie-dossier.mjs`) | ja | `server.mjs:2325` |
| `verslag` | regel | `60e3` | `verslagRonde` (`verslag/verslag.mjs`) | ja | `server.mjs:2337` |
| `dossier-notion` | regel | `3600e3` | `dossierNaarNotion` (`notitie-dossier.mjs`) | ja | `server.mjs:2346` |
| `offertemail` | regel | `300_000` | `controleerOfferteMails` (`sales.mjs`) | ja | `server.mjs:2353` |
| `factuurmail` | regel | `300_000` | `controleerFactuurMails` (`facturen.mjs`) | ja | `server.mjs:2358` |
| `project-auto` | regel | `3600e3` | `projectAutoRonde` (`werk/projectauto.mjs`) | ja | `server.mjs:2365` |
| `licentie` | regel | `3600e3` | `licentieHerinnering` (`licentie/licentie.mjs`), `licentieMailRonde` (`licentie/licentie.mjs`), `licentieRonde` (`licentie/licentie.mjs`) | ja | `server.mjs:2374` |
| `agenda-automaat` | regel | `600_000` | `agendaAutomaat` (`uren.mjs`) | ja | `server.mjs:2386` |
| `uren-automaat` | regel | `3600_000` | `urenAutomaat` (`uren.mjs`) | ja | `server.mjs:2393` |
| `backup` | regel | `60_000` | `laatsteBackup` (`backup.mjs`), `backupBezig` (`backup.mjs`), `moetNu` (`backup.mjs`) | ja | `server.mjs:2400` |
| `github` | regel | `3600e3` | `githubAchter` (`backup.mjs`) | ja | `server.mjs:2409` |

## Wat er naast `elke` loopt

| Wat | Interval of moment | Vindplaats |
|---|---|---|
| `adresteller.bewaar` | `setInterval`, elke `5 * 60_000` ms en bij `exit` | `server.mjs:1772-1773` |
| De opener van het Kantoor één keer na de start | `setTimeout` na `5_000` ms | `server.mjs:1829` |
| `handtekening` één keer na de start | `setTimeout` na `20_000` ms | `server.mjs:2270` |
| `regels` één keer na de start | `setTimeout` na `45_000` ms | `server.mjs:2289` |
| `privacyfilter` en `ai-route` één keer bij de start | `achtergrond.ronde(...)` | `server.mjs:1747`, `server.mjs:1750` |
| `startKantoor` (meldt zijn eigen taak aan via de meegegeven `elke`) | commentaar: elke 3 s een tik, alleen met de schakelaar `kantoor.motor` | `server.mjs:1806`, `server.mjs:1816` |
| Opnieuw luisteren van de voordeur na een fout | `setTimeout` na `60_000` ms | `server.mjs:1803` |

Niet in `server.mjs` aangemeld: de inventaris telt 97 aanroepen van `elke` in de hele repo (`inventaris/achtergrondtaken.md`); de andere staan in bestanden van andere modules.
