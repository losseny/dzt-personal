# Chat en teambord: verschillen tussen documentatie en code

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `chat/routes.mjs:5`: verversen elke tien seconden vanuit de schil | Het scherm ververst elke 3000 ms (`CHAT_MS`, `werk/scherm.js:4462`, `werk/scherm.js:4682`); `CLAUDE.md:3677` noemt ook 3 seconden |
| Commentaar `migraties/1380-teambord-modus.sql:3-4`: alleen de server schrijft en alleen de eigen rij | `dringend` maakt een rij voor de collega in focus en schrijft in diens lijst `dringend` (`teambord/routes.mjs:131-134`); de migratie noemt de rij met `bron` `agenda` zelf wel (`migraties/1380-teambord-modus.sql:4`) |
| `CLAUDE.md:3546-3547`: na een zelf gezette focus één push met alleen het aantal berichten | Ook een focusblok uit de agenda waarop iemand Dringend tikte, krijgt na afloop de samenvatting: de ronde kijkt naar elke rij met modus `focus`, ongeacht `bron` (`teambord/routes.mjs:131-132`, `teambord/routes.mjs:224`) |
| Commentaar `teambord/routes.mjs:13`: de chat stuurt nooit een push (er is geen chatpush) | Dringend en de samenvatting na een focus sturen een push met titel `DZT Chat` (`teambord/routes.mjs:143`, `teambord/routes.mjs:232`); het commentaar noemt die twee zelf als uitzondering in dezelfde regels (`teambord/routes.mjs:13-14`) |
| `CLAUDE.md:3692`: lezen voor Claude alleen de eigenaar met `cc.eigenaar` | De code eist daarnaast `ik.lokaal`, e-mail gelijk aan de eigenaar en niet de agent (`chat/routes.mjs:77`, `fit/routes.mjs:17`); `CLAUDE.md:3696` zegt elders dat het alleen lokaal kan |
| Commentaar `chat/routes.mjs:2-3`: geen boekhouder | `TEAM` sluit de rol `finance` niet uit; wie die rol heeft met een DZT-adres, staat in de chat (`chat/routes.mjs:23`). Of de boekhouder een DZT-adres heeft, is `[onbekend]`; de toets noemt de boekhouder als uitgesloten (`chat/toets.mjs:34`) |
| `migraties/1380-teambord-modus.sql:18`: de vlag `teambord` zet "de chat in het menu" aan | Klopt voor het menu; de chat zelf staat in de tabbalk van de Werk-schil zonder voorwaarde en de routes hebben geen vlag (`werk/scherm.js:4949`, `chat/routes.mjs:160-301`) |
| `CLAUDE.md:3542`: de tegel ververst elke 30 s | Klopt (`portaal/portaal.js:1458-1464`) |
| `docs/handboek/moduleoverzicht.md:48`: schakelaars van de chat `chat.koppeling` en `scherm.delen` | Klopt; de basis van de chat heeft geen schakelaar |

Niet als verschil gevonden in de gelezen secties: de Slack-onderdelen (`CLAUDE.md:3670-3683`), de koppelbare groepen (`CLAUDE.md:3685-3696`)
en de rest van het teambord (`CLAUDE.md:3535-3557`) komen op de gelezen punten overeen met de code. Er is in `CLAUDE.md` geen eigen sectie
gevonden voor de basis van de chat (migratie 1081) of voor scherm delen (migratie 1346); daarvoor is alleen het commentaar in de code en de
migraties gelezen.
