# Service: toetsen

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

"In de keten" betekent: het bestand staat in `toets:keten` in `package.json:18`. Wat elke toets dekt, komt uit zijn kopregels; de toetsen zijn niet regel voor regel gelezen.

| Toetsbestand | In de keten | Wat het dekt (uit de kop) |
|---|---|---|
| `werk/toets.mjs` | ja; los `npm run toets:werk` (`package.json:130`) | De kern (status, labels, klant, groep), de spiegel met een nep-Linear (vol en delta, aliassen, opmerkingen, ouders, relaties, vlag uit), de routes (team ziet alles, stagiair alleen zijn eigen items, vlag uit = 404), uren en timer op een ticket, de host `service.` (`werk/toets.mjs:1-4`) |
| `werk/toets-service.mjs` | ja; `npm run toets:service` (`package.json:134`) | Een ticket zonder klant later koppelen; wacht, opmerking, klantcontact, sluiten en heropenen; timer en uren; rechten; gelijktijdig tickets maken; Wie doet wat; de snelle acties; Vraag update; de overdracht; geen aanroep naar Linear (`werk/toets-service.mjs:1-4`) |
| `werk/toets-a.mjs` | ja; `npm run toets:werka` (`package.json:133`) | De supportmailbox koppelen, alleen inname, mail wordt ticket (schaduw, aan, ruis, vervolg, sleutel in het onderwerp, heropenen, Toch ticket, de brug stopt), antwoord als concept (`werk/toets-a.mjs:1-4`) |
| `werk/toets-b.mjs` | ja; `npm run toets:werkb` (`package.json:132`) | Labels, bulkacties, cijfers, push, terugkerende tickets (`werk/toets-b.mjs:1-3`) |
| `werk/toets-dev.mjs` | ja; `npm run toets:dev` (`package.json:135`) | Het Dev-bord: product vullen, kolommen en filters, slepen met `row_version`, de velden alleen op een dev-item, de link naar GitHub, rechten (`werk/toets-dev.mjs:1-3`) |
| `werk/toets-escalatie.mjs` | ja; `npm run toets:escalatie` met de zelftoets van `werk/escalatie.mjs` (`package.json:110`) | Ik pak hem op, het rooster, de trappen, schaduw tegen aan, één push per uur, `opgepakt_op` (`werk/toets-escalatie.mjs:1-3`) |
| `werk/toets-storing.mjs` | ja; `npm run toets:storing` (`package.json:138`) | Herkennen, samenvoegen, één keer per issue, 30 minuten, Maak ticket, wie het ziet; systeemmeldingen en de koppeling aan klant, project en documentatie (`werk/toets-storing.mjs:1-3`) |
| `werk/toets-stagepool.mjs` | ja; `npm run toets:stagepool` (`package.json:68`) | In de pool, de lijst, het dagplan, Pak op, Review, goedkeuren, de melding na 30 dagen, het punt (`werk/toets-stagepool.mjs:1-3`) |
| `werk/toets-troubleshoot.mjs` | ja; `npm run toets:troubleshoot` (`package.json:136`) | Keuring van de zoekvraag, injectie, privacyfilter, geen logins in de prompt, rechten, daglimiet, schakelaar, Maak kennisartikel; met een nepmodel (`werk/toets-troubleshoot.mjs:1-4`) |
| `werk/toets-lezers.mjs` | ja; `npm run toets:werklezers` (`package.json:131`) | De lezers na de overstap, zonder vraag aan Linear (`werk/toets-lezers.mjs:1-3`) |
| `werk/toets-geencontract.mjs` | ja | Geen servicecontract op ticket, projectpagina en klantkaart (`werk/toets-geencontract.mjs:1-3`) |
| `werk/toets-klantoverzicht.mjs` | ja | De tekst voor de klant uit `werk/scherm.js` (projectpagina) (`werk/toets-klantoverzicht.mjs:1-4`) |
| `werk/toets-partner.mjs` | ja; `npm run toets:partner` (`package.json:186`) | De rol partner bij projecten (`werk/toets-partner.mjs:1-2`) |
| `werk/toets-template.mjs` | ja | Projecttemplates en Vul aan met AI uit mails (`werk/toets-template.mjs:1`) |
| `werk/toets-offline.mjs` | ja (`package.json:18`) | Dat de open updatevragen (`GET /api/werkupdates`) offline bewaard mogen worden (`werk/toets-offline.mjs:24`; SVC-62). Dit stond tot 21 december 2026 bij Projecten |
| `klus/toets.mjs` | ja | `stappenUit` en `klusTekst`, zonder database (`klus/toets.mjs:1-22`) |
| `triage/toets.mjs` | ja; `npm run toets:triage` (`package.json:99`) | De triagezeef tegen een nagebootste Linear (`triage/toets.mjs:1-2`) |
| Zelftoetsen | ja | `node werk/escalatie.mjs` (werkminuten, trappen) en `node werk/signalen.mjs` (per persoon, radar) (`werk/escalatie.mjs:256-280`, `werk/signalen.mjs:67-90`) |

`werk/toets-klantoverzicht.mjs`, `werk/toets-partner.mjs` en `werk/toets-template.mjs` toetsen onderdelen van Projecten, niet van Service. `werk/toets-klantoverzicht.mjs` en `werk/toets-partner.mjs` horen sinds 21 december 2026 bij de module projecten; `werk/toets-template.mjs` staat in de indeling nog bij Service.

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: het scherm zelf in een browser (`werk/scherm.js`), Leg uit met AI (`werk/uitleg.mjs`), foto's bij een opmerking, Mail met mijn Claude, de vergelijking met Linear (`vergelijk`), de overstap zelf en de ochtendbundel. Dat dit niet getoetst wordt, is `[onbekend]`: alleen de kopregels zijn gelezen.

De scripts `scripts/intake-droogloop.mjs` (SVC-65) en `scripts/triage.mjs` (het beheerscript van SVC-60) hebben geen toets: hun naam komt in geen toetsbestand voor (gezocht op 21 december 2026). `werk/toets-service.mjs` dekt Vraag update en de overdracht (SVC-61 tot en met SVC-64): de blokken op `werk/toets-service.mjs:216` en `werk/toets-service.mjs:264`.
