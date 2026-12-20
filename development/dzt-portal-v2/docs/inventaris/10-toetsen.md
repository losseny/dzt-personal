# Toetsen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Toetsbestand: een `.mjs`- of `.js`-bestand met `toets` in de naam. In de keten: het bestand staat als `node <bestand>` in `toets:bouw` of `toets:keten` in `package.json`. Een module kan zijn toets ook in het eigen bestand hebben (`node x.mjs --toets`); die staan onderaan.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Toetsbestanden: **148**. Stappen in de keten: 150.

| Module | Toetsbestand | In de keten |
|---|---|---|
| (root) | `offertestatus-toets.mjs` | ja |
| (root) | `productieslot-toets.mjs` | ja |
| (root) | `reiskosten-toets.mjs` | ja |
| (root) | `rekenaar-toets.mjs` | ja |
| (root) | `termijnen-toets.mjs` | ja |
| (root) | `toets-keten.mjs` | nee |
| (root) | `toets-notitiefoto.mjs` | ja |
| (root) | `toets-offerte-uit-mail.mjs` | ja |
| (root) | `toets-offerteimport.mjs` | ja |
| (root) | `toets-slot.mjs` | nee |
| (root) | `toets-uren-reis-agenda.mjs` | ja |
| (root) | `toets.mjs` | ja |
| (root) | `toetsdb.mjs` | nee |
| (root) | `uitrol-toets.mjs` | ja |
| (root) | `voorstel-toets.mjs` | ja |
| (root) | `wachter-toets.mjs` | nee |
| (root) | `werklijst-toets.mjs` | nee |
| acquisitie | `acquisitie/toets.mjs` | ja |
| amex | `amex/toets.mjs` | ja |
| assistent | `assistent/toets-briefing.mjs` | ja |
| assistent | `assistent/toets.mjs` | ja |
| bedrijf | `bedrijf/toets.mjs` | ja |
| beveiliging | `beveiliging/toets.mjs` | ja |
| care | `care/toets-rapport.mjs` | ja |
| care | `care/toets.mjs` | ja |
| chat | `chat/toets.mjs` | ja |
| codex | `codex/toets.mjs` | ja |
| content | `content/toets.mjs` | ja |
| dag | `dag/toets-agendapunt.mjs` | ja |
| dag | `dag/toets-denktank.mjs` | nee |
| dag | `dag/toets-reis.mjs` | nee |
| dag | `dag/toets-werkblok.mjs` | nee |
| dag | `dag/toets.mjs` | ja |
| declaraties | `declaraties/toets.mjs` | ja |
| deel | `deel/toets.mjs` | ja |
| docmap | `docmap/toets.mjs` | ja |
| documenten | `documenten/toets.mjs` | ja |
| eigenaarslot | `eigenaarslot/toets.mjs` | ja |
| eigentodo | `eigentodo/toets.mjs` | ja |
| financien | `financien/toets.mjs` | ja |
| fit | `fit/toets.mjs` | ja |
| groei | `groei/rapport-toets.mjs` | ja |
| groei | `groei/toets.mjs` | ja |
| hr | `hr/toets.mjs` | ja |
| huisstijl | `huisstijl/toets.mjs` | ja |
| idee | `idee/toets.mjs` | ja |
| inbox | `inbox/toets.mjs` | ja |
| inkoop | `inkoop/toets.mjs` | ja |
| inkooporder | `inkooporder/toets.mjs` | ja |
| kantoor | `kantoor/toets-dashboardkeuze.mjs` | ja |
| kantoor | `kantoor/toets-dossier.mjs` | ja |
| kantoor | `kantoor/toets-feedback.mjs` | ja |
| kantoor | `kantoor/toets-offerte.mjs` | ja |
| kantoor | `kantoor/toets-prijsaanvraag.mjs` | ja |
| kantoor | `kantoor/toets-stem.mjs` | ja |
| kantoor | `kantoor/toets-tips.mjs` | ja |
| kantoor | `kantoor/toets-vraag.mjs` | ja |
| kantoor | `kantoor/toets-werkwoord.mjs` | ja |
| kantoor | `kantoor/toets.mjs` | ja |
| kantoorscherm | `kantoorscherm/toets.mjs` | ja |
| ketens | `ketens/toets-db.mjs` | ja |
| ketens | `ketens/toets.mjs` | ja |
| klanten | `klanten/toets-crm.mjs` | ja |
| klanten | `klanten/toets-documenten.mjs` | ja |
| klanten | `klanten/toets-nieuw.mjs` | ja |
| klanten | `klanten/toets.mjs` | ja |
| klantportaal | `klantportaal/toets-klantmail.mjs` | ja |
| klantportaal | `klantportaal/toets-login.mjs` | ja |
| klantportaal | `klantportaal/toets-webauthn.mjs` | nee |
| klantportaal | `klantportaal/toets.mjs` | ja |
| klus | `klus/toets.mjs` | ja |
| learning | `learning/toets-aanpassen.mjs` | ja |
| learning | `learning/toets.mjs` | ja |
| licentie | `licentie/toets.mjs` | ja |
| locatie | `locatie/toets.mjs` | ja |
| mail | `mail/gmail/toets-prullenbak.mjs` | ja |
| mail | `mail/koppelregel-toets.mjs` | nee |
| mail | `mail/toets-adrescheck.mjs` | ja |
| mail | `mail/toets-mailronde.mjs` | ja |
| mail | `mail/toets-todo-db.mjs` | ja |
| mail | `mail/toets.mjs` | ja |
| mail | `mail/weergave-toets.mjs` | nee |
| marketing | `marketing/toets-import.mjs` | ja |
| marketing | `marketing/toets.mjs` | ja |
| meldingen | `meldingen/toets.mjs` | ja |
| notion-archief | `notion-archief/toets.mjs` | ja |
| offboarding | `offboarding/toets.mjs` | ja |
| ontvangst | `ontvangst/toets.mjs` | ja |
| oplevering | `oplevering/toets.mjs` | ja |
| opvolgen | `opvolgen/toets.mjs` | ja |
| orders | `orders/toets.mjs` | ja |
| pakbon | `pakbon/toets.mjs` | ja |
| payroll | `payroll/toets-gmail.mjs` | ja |
| po | `po/toets-voorstel.mjs` | ja |
| po | `po/toets.mjs` | ja |
| portaal | `portaal/toets.mjs` | ja |
| profiel | `profiel/toets.mjs` | ja |
| regels | `regels/toets.mjs` | ja |
| releases | `releases/toets.mjs` | ja |
| rinkel | `rinkel/toets.mjs` | ja |
| sales | `sales/toets.mjs` | ja |
| salesapp | `salesapp/toets.mjs` | ja |
| salesdb | `salesdb/toets-kansen.mjs` | ja |
| salesdb | `salesdb/toets.mjs` | ja |
| scherm | `scherm/toets.mjs` | ja |
| scope | `scope/toets.mjs` | ja |
| sectie | `sectie/toets.mjs` | ja |
| seizoen | `seizoen/toets.mjs` | ja |
| stemnotitie | `stemnotitie/toets.mjs` | ja |
| strategie | `strategie/toets.mjs` | ja |
| teambord | `teambord/toets.mjs` | ja |
| triage | `triage/toets.mjs` | ja |
| urenapp | `urenapp/toets.mjs` | ja |
| urenmcp | `urenmcp/toets-kenniszoek.mjs` | ja |
| urenmcp | `urenmcp/toets.mjs` | ja |
| vandaag | `vandaag/toets-moment.mjs` | nee |
| vandaag | `vandaag/toets.mjs` | ja |
| verbouwing | `verbouwing/toets.mjs` | ja |
| verlof | `verlof/toets.mjs` | ja |
| verslag | `verslag/toets.mjs` | ja |
| volgende | `volgende/toets.mjs` | ja |
| voortgang | `voortgang/toets.mjs` | ja |
| vraagdzt | `vraagdzt/toets.mjs` | ja |
| webaanvraag | `webaanvraag/toets.mjs` | ja |
| webofferte | `webofferte/toets-zip.mjs` | nee |
| webofferte | `webofferte/toets.mjs` | ja |
| werk | `werk/toets-a.mjs` | ja |
| werk | `werk/toets-b.mjs` | ja |
| werk | `werk/toets-dev.mjs` | ja |
| werk | `werk/toets-escalatie.mjs` | ja |
| werk | `werk/toets-geencontract.mjs` | ja |
| werk | `werk/toets-klantoverzicht.mjs` | ja |
| werk | `werk/toets-lezers.mjs` | ja |
| werk | `werk/toets-nieuwproject.mjs` | ja |
| werk | `werk/toets-offline.mjs` | ja |
| werk | `werk/toets-partner.mjs` | ja |
| werk | `werk/toets-projectauto.mjs` | ja |
| werk | `werk/toets-projectdoc.mjs` | ja |
| werk | `werk/toets-service.mjs` | ja |
| werk | `werk/toets-stagepool.mjs` | ja |
| werk | `werk/toets-storing.mjs` | ja |
| werk | `werk/toets-template.mjs` | ja |
| werk | `werk/toets-troubleshoot.mjs` | ja |
| werk | `werk/toets.mjs` | ja |
| werknemers | `werknemers/toets.mjs` | ja |
| wieiswaar | `wieiswaar/toets.mjs` | ja |
| wispr | `wispr/toets.mjs` | ja |
| zoek | `zoek/toets.mjs` | ja |

## Stappen in de keten zonder `toets` in de naam

- `achtergrond.mjs`
- `adresteller.mjs`
- `ai-route.mjs`
- `backup.mjs`
- `bouwpoort.mjs`
- `geld.mjs`
- `koppeling.mjs`
- `payroll/payroll.mjs`
- `privacyfilter.mjs`
- `sql-poort.mjs`
- `vandaag/takenlijst.mjs`
- `werk/escalatie.mjs`
- `werk/meetingrapport.mjs`
- `werk/projectauto.mjs`
- `werk/signalen.mjs`
