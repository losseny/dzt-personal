# Marketing en content: herkomst

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|
| 9 november 2026 | Dennie | besluit | De Content Hub bouwen ("Ja"): uploaden in delen, uitschrijven met woordtijden, een knipvoorstel als regel, de editor, renderen met ondertitels en logo; alleen de eigenaar | `migraties/1141-content.sql:1-4`; plan `plannen/content-hub-9nov.md` (`content/kern.mjs:2`, buiten de repo) |
| 9 november 2026 | Dennie | gevraagd | "Nederlands praten met engelse subtitles" | `content/kern.mjs:162`, `migraties/1142-content-vertaling.sql:1` |
| 9 november 2026 | `[onbekend]` | waarneming | ffmpeg staat buiten git, Gyan-build 9.0.2 via winget | `content/media.mjs:2-3` |
| 11 november 2026 | Dennie | gezegd | "Nee ik wil eigenlijk dus Notion eruit halen." | `marketing/routes.mjs:3`, `migraties/1160-marketing.sql:1-2`, `CLAUDE.md` (Marketing (11 nov 2026)) |
| 11 november 2026 | Dennie | besluit | "Ja, volgens advies": de contentagenda uit Notion naar het portaal, als regel zonder AI, schakelaar `marketing` begint uit | `migraties/1160-marketing.sql:1-3`; plan `plannen/marketing-in-portaal-11nov.md` (buiten de repo) |
| 11 november 2026 | Dennie | besluit | Een eigen rol voor een externe redacteur: "Eigen rol, alleen Marketing" | `server.mjs:346` |
| 11 november 2026 | Dennie | besluit | K5: alleen de eigenaar geeft akkoord | `marketing/kern.mjs:4` |
| 11 november 2026 | `[onbekend]` | besluit | Import: geen AI-suggesties (K2); uit de oude lijst alleen gepubliceerde posts als archief (K1); alleen op het commando van de eigenaar | `marketing/import.mjs:2-7` |
| 11 november 2026 | `[onbekend]` | regel | Geen verzendweg naar LinkedIn; een eigen LinkedIn-koppeling is fase 3 van het plan | `marketing/routes.mjs:8-9`, `CLAUDE.md` (Marketing (11 nov 2026)) |
| 13 november 2026 | Dennie | besluit | Een veld Notities bij de post: "Ja, bouw dat" | `migraties/1163-marketing-notities.sql:1-3` |
| 14 november 2026 | `[onbekend]` | regel | Na een review: weghalen alleen door de maker of de eigenaar, niet door de auteur | `marketing/routes.mjs:126` |
| 16 november 2026 | `[onbekend]` | regel | Na een review: de post vergrendeld lezen bij schrijven, zodat een tekstwijziging niet samenvalt met akkoord | `marketing/routes.mjs:35` |
| 17 november 2026 | `[onbekend]` | regel | `h`, `vul`, `toast` en `api` op één plek in `dzt-schil.js` voor alle schillen | `marketing/scherm.js:6`, `content/scherm.js:6` |
| 28 november 2026 | `[onbekend]` | regel | Lokaal uitschrijven met het gereedschap video-editor, zonder OpenAI | `content/routes.mjs:216`; plan `plannen/video-editor-28nov.md` (buiten de repo) |
| 1 december 2026 | Dennie | gevraagd | "kan je de marketing filmpjes naar de google drive toe zetten en ook in het portal en verwijderen van deze machine" | `marketing/routes.mjs:53-54`, `marketing/scherm.js:91` |
| 16 december 2026 | Codex (afzender van het document) | gevraagd | De marketingstroom in `marketing/kern.mjs` controleren en het aantal posts in review en de oudste wachttijd doorgeven; geen publicatie zonder besluit | `docs/overdracht/2026-12-16-ai-overzicht.md:3`, `docs/overdracht/2026-12-16-ai-overzicht.md:13` |

De migratie `1160` noemt bij de rol `marketing` en bij `marketing_lid` wie er als eerste in kwam (`migraties/1160-marketing.sql:6`, `migraties/1160-marketing.sql:11`); namen niet overgenomen.
