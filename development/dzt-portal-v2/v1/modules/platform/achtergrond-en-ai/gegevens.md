# Achtergrond en AI: gegevens

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft twee eigen tabellen (`push_toestel`, `push_bericht`) en drie rijen in de gedeelde tabel `instelling`. De rest leest of wist zij in tabellen van andere modules.

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `instelling`, sleutel `achtergrond` | Eén JSON-object met per taaknaam de stand: `elk`, `soort`, `poging`, `bezig`, `stand`, `uitkomst`, `succes`, `fout`, `fout_op`, `reeks`, `reeks_sinds`, `modelfout`, `model` (per dag `aanroepen`, `tokens`, `gemeten`) | tabel: `migraties/011-facturen.sql:16-20`; de rij maakt de code zelf | gelezen `achtergrond.mjs:139`; geschreven `achtergrond.mjs:219-220` |
| `instelling`, sleutel `ai.route` | `{ stand, vorige, regio, modellen }` | tabel: `migraties/011-facturen.sql:16-20`; de rij maakt het script van ACH-21 | gelezen `ai-route.mjs:115`, `ai-route.mjs:221`, `ai-route.mjs:244`; geschreven `ai-route.mjs:218` |
| `instelling`, sleutel `privacyfilter` | `{ stand }` | tabel: `migraties/011-facturen.sql:16-20`; de rij maakt het script van ACH-27 | gelezen `privacyfilter.mjs:238`, `privacyfilter.mjs:267`; geschreven `privacyfilter.mjs:266` |
| `push_toestel` | Een aangemeld toestel: `actor_id`, `endpoint` (uniek), `p256dh`, `auth`, `naam`, `gemaakt`, `laatst_ok`, `verlopen`; later de kolommen `learning`, `uren`, `seizoen`, `werk` | `migraties/117-push-vraag.sql:3-13`; kolommen in `migraties/997-learning-push.sql:5`, `migraties/998-uren-herinnering.sql:6`, `migraties/1087-seizoen-push.sql:5`, `migraties/1121-werk-push.sql:7` | gelezen en bijgewerkt in `push.mjs:141`, `push.mjs:154`, `push.mjs:158-159`; rijen maken en wissen doen de routes van andere modules (zie [koppelingen](koppelingen/andere-modules.md)) |
| `push_bericht` | Eén verstuurde melding per persoon, gesprek en versie: `soort` (`vraag` of `stil`), `stand`, `op` | `migraties/117-push-vraag.sql:14-22`; soort `stil` in `migraties/130-mail-stil.sql:3-4` | geschreven en gelezen in `push.mjs:122`, `push.mjs:140`, `push.mjs:149`, `push.mjs:162`; ook `mail/stil.mjs:175`, `mail/stil.mjs:182` (andere module) |
| `feature_flag` | De vlag `cc.push.vraag` | `migraties/006-koppelingen-en-flags.sql:3`; de vlag in `migraties/117-push-vraag.sql:24-25` | gelezen via `vlag` (`push.mjs:118`, `hulp.mjs:33`) |
| `command_receipt` | Bonnen van opdrachten (idempotentie) | `migraties/004-audit-en-idempotentie.sql:21` | gewist in `achtergrond.mjs:271` |
| `sessie` | Sessies van de eigen login | `migraties/401-google-login.sql:8` | gewist in `achtergrond.mjs:272` |
| `inlog_fout` | Foute inlogpogingen | `migraties/1611-inlog-fouten.sql:8` | gewist in `achtergrond.mjs:273` |
| `web_aanvraag_afgekeurd` | Afgekeurde aanvragen van de website | `migraties/1613-webaanvraag-afgekeurd.sql:5` | gewist in `achtergrond.mjs:274` |
| `klant` | `naam`, `juridische_naam`, `demo` | `001-basis.sql` | gelezen in `privacyfilter.mjs:223` |
| `klant_contact` | De naam van een contactpersoon in `props`, `weg`, `klant_id` | `migraties/1283-klantprofiel-en-contacten.sql:7` | gelezen in `privacyfilter.mjs:224` |
| `gebruiker` | `naam`, `email` | `001-basis.sql` | gelezen in `privacyfilter.mjs:225`, `push.mjs:143` |
| `product` | `fabrikant` | `migraties/013-producten.sql:5` | gelezen in `privacyfilter.mjs:225` |
| `mail_weging`, `mail_threads`, `mailbox_grants`, `mailboxes`, `mail_messages`, `mail_bak`, `mail_read_receipts` | De weging, het gesprek, de rechten, de berichten, de bak en het leesbewijs | `migraties/113-mail-weging.sql:3`, `101-mail-basis.sql`, `migraties/110-mail-bakken.sql:6`, `migraties/105-mail-v1.sql:27` | alleen gelezen in `push.mjs:124-145` |
| `app_users` | De koppeling van een mailgebruiker aan een account | `101-mail-basis.sql` | gelezen in `push.mjs:143`; `push_toestel.actor_id` en `push_bericht.actor_id` verwijzen ernaar (`migraties/117-push-vraag.sql:5`, `migraties/117-push-vraag.sql:15`) |

De regels van `001-basis.sql` en `101-mail-basis.sql` waar deze tabellen worden gemaakt zijn niet opgezocht; de bestandsnaam komt uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md).

Wat de module buiten de database bewaart:

- Het serverlog: de regels `ai-meting`, de terugval van de route en de foutcodes van de rondes (`achtergrond.mjs:104`, `achtergrond.mjs:171`, `ai-route.mjs:105`, `ai-route.mjs:127`).
- De geheimenstore: de geheimen `vapid`, `anthropic` en `bedrock` (`server.mjs:1728`, `ai-route.mjs:119`, `ai-route.mjs:199`, `ai-route.mjs:209`). Waarden niet overgenomen.
- Het geheugen van het proces: de stand van de route (`ai-route.mjs:45`), de stand en de lijst van het filter (`privacyfilter.mjs:187`), het register (`achtergrond.mjs:137-138`).
- De tijdelijke map van het systeem: `dzt-ai-api` (configuratiemap van de API-route, `ai-route.mjs:58`) en `dzt-ai-route` (werkmap van de proef, `ai-route.mjs:144`).

Eenheden en vaste afspraken:

- Tijdstippen in de stand van een taak zijn ISO-teksten in UTC (`achtergrond.mjs:149`, `achtergrond.mjs:163`).
- Intervallen in milliseconden (`achtergrond.mjs:192`).
- De dag voor de telling van het model en voor het dagbudget van push is de kalenderdag in `Europe/Amsterdam` (`achtergrond.mjs:142`, `push.mjs:121`).
- Een foutcode is hooguit 80 tekens (`achtergrond.mjs:160`, `achtergrond.mjs:166`, `achtergrond.mjs:242`).
- Een code van het filter heeft de vorm `[SOORT_nummer]` (`privacyfilter.mjs:52`, `privacyfilter.mjs:144`).
- De stand van een pushbericht is `bezig`, `aangenomen`, `onbekend`, `verlopen` of `mislukt` (`migraties/117-push-vraag.sql:19`).
