# Mail-weging-en-concepten: open vragen en niet onderzocht

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Welke flags staan in productie aan: `mail.weging`, `mail.weging.live`, `mail.concepten`, `mail.concepten.schaduw`, `mail.samenvatting`, `mail.afzender.live`? `docs/mail/IMPLEMENTATIESTATUS.md:148` noemt de weging in schaduw aan; de rest staat in de code op de beginwaarde.
2. Welke stand heeft elke sleutel van `mail_actie_beleid` in productie? Daaronder `offertewijziging` (de vraag kwam op 21 december 2026 mee uit mail-naar-werk, met `mail/offertewijziging.mjs`).
3. Is de push van de stille klantzaak bewust uit (geen sleutels in `server.mjs:2044`) terwijl `cc.push.stil` op true staat?
4. Telt indelen als een klik voor een AI-concept in Gmail? `CLAUDE.md:2600` noemt dit als besluitenlijst A1 `[alleen documentatie]`.
5. Zijn de waarden voor afspraakmomenten (een uur, een half uur marge, drie momenten) gekozen? Het commentaar noemt ze een aanname (`mail/concepten-ai.mjs:27`).
6. Weegt het oude Command Center (buiten deze repo) nog mail of maakt het nog concepten? `docs/mail/IMPLEMENTATIESTATUS.md:151-153` en `:177-178` noemen dat als voorwaarde.
7. Gaat het afzendergeheugen live na de meting van twee weken (`CLAUDE.md:3934-3935`)?
8. Wordt `mail/cc-dagzin.js` nog bijgewerkt vanuit het CC? De kopie is van 13 oktober 2026, versie 9 (`mail/cc-dagzin.js:1-2`, `mail/cc-dagzin.js:15`).
9. Wordt de Date-kop van de afzender bewaard voordat het agenda-item aan gaat? Het commentaar noemt dat als voorwaarde (`mail/acties.mjs:171`); nu krijgt `ankerVan` alleen het moment van ontvangst (`mail/acties.mjs:172`).

## Buiten de code

- De plannen waar de code naar verwijst, staan buiten de repo: `plannen/concepten-onderzoek-23okt.md` (`mail/stapel.mjs:3`), `plannen/ai-onafhankelijk-19dec.md` (`mail/weging.mjs:316`, `mail/samenvatting.mjs:8`), de root-`CLAUDE.md` met de regels over versturen, verwijderen en voorstellen (`mail/verstuur.mjs:2`, `mail/verwijder.mjs:2`, `mail/stapel.mjs:255`).
- De echte uitkomsten van de weging, de keuring en de schaduwmetingen (`mail_afzender_schaduw`, `mail_concept_schaduw`, `mail_concept_poging`) in productie.
- Wat `npm run concept-meting` in productie laat zien (`scripts/concept-meting.mjs`).
- De tellingen in de commentaren (bijvoorbeeld `mail/weging.mjs:319`, `mail/samenvatting.mjs:12-16`) zijn niet nagerekend.

## Niet onderzocht

- `gmail.mjs`: de functies van de Gmail-koppeling per persoon die de stapel, Pas aan en Zet in Gmail gebruiken en waar `weigerTweeling` en de vaste handtekening worden toegepast (module mail-kern).
- `mail/notion-todo.mjs` (de uitvoerder van de mailacties, Ongedaan en het afsluitconcept), `mail/planblok.mjs` (module mail-naar-werk). `mail/offertewijziging.mjs` hoort sinds 21 december 2026 bij deze module en is gelezen (MLW-47 tot en met MLW-49).
- `mail/regeltabel.mjs`, `mail/regels.mjs`, `mail/werklijst.mjs`, `mailweergave.js` (module mail-kern).
- `ai-route.mjs`, `privacyfilter.mjs`, `telModel` in `achtergrond.mjs`: de route, het filter en de kostenmeting van de AI-aanroep.
- `agenda.mjs` (`vrijeMomenten`, de toestemming `verstuur`), `drive.mjs` (`toegang`), `geheimen.mjs`, `push.mjs`, `dag/reis.mjs`, `vandaag/wie.mjs`, `kantoor/prijsaanvraag.mjs`, `inkoop/inkoop.mjs`, `orders/inkoopstatus.mjs`, `ontvangst/ontvangst.mjs`, `payroll/payroll.mjs`.
- De bron van de lezing van de dag in het CC (`src/core/dagzin.ts`, `src/core/postvakmeta.ts` en de toets die de versie pint) staat buiten deze repo (`mail/cc-dagzin.js:1`, `mail/cc-dagzin.js:7-12`, `mail/cc-dagzin.js:37`).
- De schermen `app.js` en `portaal/portaal.js` zijn alleen op de genoemde regels gelezen.
- De toetsblokken zijn alleen op hun kopregels gelezen.
