# Marketing en content: verschillen tussen documentatie en code

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:2762`: de schermen van Marketing zijn Bord, Agenda, Resultaten, de post en Beheer | Er is ook een blok Video's voor de eigenaar, sinds 1 december 2026 (`marketing/scherm.js:91-106`, `marketing/scherm.js:270`, `marketing/routes.mjs:53-68`) |
| `CLAUDE.md:2765`: de rol `marketing` heeft geen inbox | Het scherm laadt de inbox niet voor die rol (`marketing/scherm.js:283-284`), maar de route schrijft wel een melding in `inbox` voor een auteur met die rol bij aanpassen en akkoord (`marketing/routes.mjs:123`; toets `marketing/toets.mjs:142`) |
| Commentaar `marketing/kern.mjs:5`: een schrijver schuift tot en met de review van de eigenaar; "Daarna ligt de inhoud vast" | De inhoud ligt voor een schrijver pas vast bij `akkoord`; bij de reviewstatussen en `aanpassen` blijft alles te wijzigen (`marketing/kern.mjs:34-35`). Commentaar `marketing/kern.mjs:7` zegt het zo |
| Commentaar `marketing/routes.mjs:126`: weghalen door wie hem maakte of de eigenaar, niet de auteur | De server doet dat (`marketing/routes.mjs:131`); het scherm toont de knop ook aan de auteur (`marketing/scherm.js:242`) |
| Commentaar `content/routes.mjs:10`: er gaat niets naar buiten behalve het geluid naar de Whisper-API | Bij vertalen gaan de Nederlandse zinnen naar Claude (`content/routes.mjs:200-201`, `server.mjs:2313`); bij lokaal uitschrijven gaat er niets naar de Whisper-API (`content/routes.mjs:216-223`) |
| Commentaar `content/routes.mjs:7-8`: de ronde doet eerst uitschrijven, dan renderen | Eerst komt een gevraagde vertaling, ook zonder ffmpeg (`content/routes.mjs:197-205`) |
| Commentaar `migraties/1141-content.sql:2` en `content/routes.mjs:7`: uitschrijven met de Whisper-API | Ook lokaal met het gereedschap video-editor als `DZT_VIDEO_EDITOR` gezet is (`content/media.mjs:64-77`, `content/routes.mjs:216-223`) |
| `CLAUDE.md` heeft een sectie Marketing (`CLAUDE.md:2757-2780`) | Voor de Content Hub is in `CLAUDE.md` geen sectie gevonden (gezocht op Content Hub, `content_item`, ffmpeg, `toets:content`); alleen `docs/handboek/moduleoverzicht.md:94` noemt hem |
| `docs/handboek/moduleoverzicht.md:13`: `marketing` is een toegangspoort voor een heel portaaldeel (met de aantekening Nakijken) | In de gelezen code is `marketing` de flag van deze module (`marketing/routes.mjs:19`, `migraties/1160-marketing.sql:76-78`); andere gebruikers van die sleutel zijn niet gezocht `[onbekend]` |

Niet als verschil gevonden in de gelezen secties: de toegang, het tweede slot, de statusregels, het beeld, de meldingen bij review en de import komen in `CLAUDE.md:2757-2780` overeen met de code.
