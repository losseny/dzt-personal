# Mail-weging-en-concepten: verschillen tussen documentatie en code

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `mail/concepten.mjs:6`: "Er is geen verzendcode en die komt er niet"; `mail/naar-gmail.mjs:3`: "Er bestaat geen verzendfunctie"; `migraties/106-mail-concepten.sql:2`: versturen bestaat niet | Sinds 23 oktober 2026 bestaat `mail/verstuur.mjs` met één `drafts/send` (`mail/verstuur.mjs:47`), aangeroepen door `mail/routes.mjs:546` |
| Commentaar `mail/weging.mjs:5`: alleen mail "van de laatste 14 dagen" | `DAGEN = 3` (`mail/weging.mjs:58`, `mail/weging.mjs:360`); veertien dagen geldt alleen voor vergeten mail (`mail/weging.mjs:63`) |
| Toelichting van de flag in `migraties/114-mail-ai-concepten.sql:16`: hooguit 10 per dag | `DAG_MAX = 50` (`mail/concepten-ai.mjs:22`) |
| Commentaar `mail/concept-opdracht.mjs:6`: `voerConceptUit` zet het concept daarna meteen als concept in Gmail | Alleen als de aanroeper een Gmail-koppeling meegeeft; de knop geeft die niet mee (`mail/concept-opdracht.mjs:73`, `mail/routes.mjs:724`); een open voorstel nooit (`mail/concept-opdracht.mjs:73`) |
| Commentaar `mail/acties.mjs:10-12`: deze stap kent alleen schaduw, er wordt niets geschreven | De ronde schrijft `gepland` als het beleid aan is en zet bij urgent zelf `mail_bak` (`mail/acties.mjs:310-328`); `potlood` begon op aan (`migraties/599-mail-potlood-beleid.sql:6`) |
| Commentaar `scripts/mail.mjs:97-98`: "aan" weigert dit script tot er een uitvoerder is | Het script laat `aan` toe voor een vaste lijst sleutels (`scripts/mail.mjs:107-108`) |
| Commentaar `mail/stil.mjs:13-15` en de flag `cc.push.stil` (`migraties/130-mail-stil.sql:6`): push bij vijf werkdagen stilte | De taak geeft geen VAPID-sleutels mee; er gaat geen push uit (`server.mjs:2044`, `mail/stil.mjs:171`) |
| Commentaar `server.mjs:1886`: samenvatting "tien per ronde" | Standaard `max = 16` per ronde (`mail/samenvatting.mjs:77`) |
| `CLAUDE.md:422`: DZT Mail is alleen lezen (`gmail.readonly`) | Concepten komen via de koppeling per persoon met `gmail.compose` in Gmail (`mail/naar-gmail.mjs:2-3`) en Verstuur heeft een eigen token met `gmail.compose` (`mail/verstuur.mjs:12-13`); `CLAUDE.md:423` noemt dat zelf ook |
| Commentaar `mail/concepten-ai.mjs:6-7`: alleen mail van de laatste 7 dagen | Ook vergeten mail (`w.vergeten`) mag buiten de zeven dagen (`mail/concepten-ai.mjs:211`) |
| `CLAUDE.md:2586-2588`: een AI-concept op zijn knop gaat wel in Gmail, "dat is zijn klik" | De knop zet het concept niet in Gmail; alleen de veeg (`achtergrond: true`) (`mail/routes.mjs:721`, `mail/routes.mjs:724`) |
| Commentaar `handtekening.mjs:3`: de velden zijn die van de DZT Mail-handtekening | De vaste handtekening en het voorstel in `HANDTEKENING_VOORSTEL` verschillen in de links (`handtekening.mjs:9-13`, `mail/concepten.mjs:88-90`; inhoud niet overgenomen) |
| Commentaar `mail/cc-dagzin.js:5-8`: een bewaarde dag (de herinnering) of een agenda-item in de wachtrij telt alleen met dezelfde `DAGZIN_VERSIE`; een toets pint de inhoud aan de versie | In deze repo wordt `DAGZIN_VERSIE` nergens gelezen en is er geen toets die de versie pint (zoekopdracht op `DAGZIN_VERSIE`; `mail/acties.mjs:14` importeert alleen `dagUitZin` en `ankerVan`). Het commentaar beschrijft het CC |
| Commentaar `mail/cc-dagzin.js:27-45`: de Date-kop en het eerste bericht (`eersteOp`) komen uit de eigen Gmail-lezing | `keurActies` geeft alleen het moment van ontvangst mee (`mail/acties.mjs:172`); kop en eerste bericht ontbreken altijd, zoals `mail/acties.mjs:171` en `docs/mail/IMPLEMENTATIESTATUS.md:164` ook zeggen |

Niet als verschil gevonden in de gelezen secties: de regels van Verstuur en Verwijder (`CLAUDE.md:422`, `docs/mail/IMPLEMENTATIESTATUS.md:13`), de voorstellen (`CLAUDE.md:2575-2610`), het afzendergeheugen en de samenvatting (`CLAUDE.md:3907-3935`), de adrescontrole (`CLAUDE.md:432-445`) komen op de gelezen punten overeen met de code.
