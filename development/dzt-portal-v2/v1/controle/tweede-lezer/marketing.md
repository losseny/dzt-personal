# Tweede lezer: marketing

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 292 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [MKT-05 Een post maken](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-05-een-post-maken.md) | Regels | Audit `marketing.post.nieuw` (`marketing/routes.mjs:87`). | klopt | `audit(c, ik, 'marketing.post.nieuw', 'marketing_post', r.id)` in `POST /api/marketing` (`marketing/routes.mjs:87`). |
| 2 | [MKT-20 Toegang tot de Content Hub](../../modules/marketing/marketing-en-content/functionaliteiten/content/mkt-20-toegang-tot-de-content-hub.md) | Schermen | Bij 404 toont het scherm dat Content niet aanstaat (`content/scherm.js:68`). | klopt | Bij `f.status === 404` staat 'Content staat niet aan voor dit account.' (`content/scherm.js:68`). |
| 3 | [MKT-08 Beoordelen door de eigenaar: akkoord, aanpassen en gepubliceerd](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-08-beoordelen-door-de-eigenaar.md) | Regels | `gepubliceerd_op` wordt nu bij `gepubliceerd` en leeg bij elke andere status (`marketing/routes.mjs:117`; de database eist dat samen, `migraties/1160-marketing.sql:56`) | klopt | De UPDATE zet `gepubliceerd_op = CASE WHEN $2 = 'gepubliceerd' THEN now() ELSE NULL END` (`marketing/routes.mjs:117`); de CHECK `marketing_post_gepubliceerd` eist dat samen (`migraties/1160-marketing.sql:56`). In de bewering ontbreekt na "nu" alleen het woord "gezet". |
| 4 | [MKT-33 De ronde content](../../modules/marketing/marketing-en-content/functionaliteiten/content/mkt-33-de-ronde-content.md) | Routes, functie of taak | `elke('content', 60e3, ...)` (`server.mjs:2312-2313`), soort `ai` in `SOORT` (`achtergrond.mjs:40`) | klopt | `elke('content', 60e3, () => contentRonde(...))` over twee regels (`server.mjs:2312-2313`); `content: 'ai'` in `SOORT` (`achtergrond.mjs:40`). |
| 5 | [MKT-01 Toegang tot Marketing](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-01-toegang-tot-marketing.md) | Wie | Nooit het agent-account (`marketing/routes.mjs:26`). | klopt | `magMarketing` geeft false bij `ik.agent` (`marketing/routes.mjs:26`). |
| 6 | [MKT-07 De status schuiven als schrijver](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-07-de-status-schuiven-als-schrijver.md) | Schermen | Voor de statuswissel slaat het scherm eerst de open wijzigingen op (`marketing/scherm.js:203-204`). | klopt | In `zetStatus` eerst `const vers = await bewaar()` en daarna de POST naar `/status` met `vers.row_version` (`marketing/scherm.js:203-204`). |
| 7 | [MKT-30 Het origineel opruimen](../../modules/marketing/marketing-en-content/functionaliteiten/content/mkt-30-het-origineel-opruimen.md) | Schermen | knop Origineel opruimen met een bevestiging, alleen bij `klaar` (`content/scherm.js:271`) | klopt deels | De knop met `dztBevestig` staat er (`content/scherm.js:271`), maar de voorwaarde is `it.status === 'klaar' && !it.bron_weg`: na het opruimen is de knop ook bij `klaar` weg. Dat tweede deel van de voorwaarde ontbreekt in de bewering. |
| 8 | [MKT-17 Video's uit Google Drive](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-17-videos-uit-google-drive.md) | Wie | alleen de eigenaar (`marketing/routes.mjs:68`; op het portaal in `PORTAAL_EIGENAAR_ROUTES`, `server.mjs:285`). | klopt | De route roept `alleenBaas` aan (`marketing/routes.mjs:68`); de regex `/^GET \/api\/marketingvideo$/` staat in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:285`). |
| 9 | [MKT-19 De schil van Marketing en de ingangen elders](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-19-de-schil-van-marketing-en-ingangen-elders.md) | Schermen | een tegel met het aantal posts in review op het sectiedashboard Bedrijf (`sectie/sectie.mjs:136`, `sectie/sectie.mjs:146`, `sectie/sectie.mjs:153`) | klopt | In `bedrijf()`: `lees('marketing', ...)` (`sectie/sectie.mjs:136`), telling van posts met status `review_*` (`sectie/sectie.mjs:146`) en `tegel('/marketing', review, 'in review', ...)` (`sectie/sectie.mjs:153`). |
| 10 | [MKT-29 Video en renders afspelen en downloaden](../../modules/marketing/marketing-en-content/functionaliteiten/content/mkt-29-video-en-renders-afspelen-en-downloaden.md) | Schermen | de speler in de editor (`content/scherm.js:158`) | klopt | Het element `video` met `/api/contentvideo/${it.id}` en `controls` (`content/scherm.js:158`); het wordt leeg als het origineel weg is. |
| 11 | [MKT-14 Een post weghalen](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-14-een-post-weghalen.md) | Routes, functie of taak | `DELETE /api/marketing/:id` (`marketing/routes.mjs:127-135`). | klopt | De route `DELETE /api/marketing/:id` loopt van `marketing/routes.mjs:127` tot `135`. |
| 12 | [MKT-03 Het bord: posts per status](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-03-het-bord-posts-per-status.md) | Regels | De wachtregel telt voor de eigenaar de posts in de reviewstatus van de eigenaar en voor een schrijver de eigen posts in `aanpassen` (`marketing/scherm.js:59-62`) | klopt | `wacht` telt bij `baas` de status `review_dennie` en anders `aanpassen` met `p.auteur_id === st.d.ik.id` (`marketing/scherm.js:59`); de tekst staat op regel 60-62. |
| 13 | [MKT-09 Melding in de inbox bij review en terugkoppeling](../../modules/marketing/marketing-en-content/functionaliteiten/marketing/mkt-09-melding-in-de-inbox-bij-review-en-terugkoppeling.md) | Regels | De eigenaar wordt gezocht op e-mail, actief en geen agent (`marketing/routes.mjs:121`) | klopt | `SELECT id FROM gebruiker WHERE lower(email) = lower($1) AND actief AND rol <> 'agent'` (`marketing/routes.mjs:121`). |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 12 |
| klopt deels | 1 |
| klopt niet | 0 |

De vindplaatsen wijzen allemaal naar de goede regels. Het ene `klopt deels` mist een deel van een voorwaarde: de knop Origineel opruimen staat er alleen zolang het origineel er nog is.
