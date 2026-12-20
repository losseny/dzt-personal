# Profiel en team: verschillen tussen documentatie en code

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie of het commentaar zegt | Wat de code doet |
|---|---|
| `migraties/1196-kantoorscherm.sql:2-3`: de router laat de rol alleen `GET /api/kantoorscherm` en het scherm zelf door | De route heet `GET /api/dashboard` (`server.mjs:364`, `kantoorscherm/routes.mjs:126`); een route `/api/kantoorscherm` is niet gevonden |
| `kantoorscherm/toets.mjs:2`: de route bestaat alleen voor het schermaccount en de eigenaar | `magDashboard` laat ook het team met `werk.gebruiken` door (`kantoorscherm/routes.mjs:60`) |
| `CLAUDE.md:2750` en `profiel/routes.mjs:3`: het team is actief en niet agent of finance | `BUITEN_KRING` sluit zes rollen uit: `agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm` (`hulp.mjs:13`) |
| `hulp.mjs:12`: de eigen kring geldt voor Je dag, profiel, seizoen, eigen todo's en de team-koppeling | Je dag gebruikt `inKring` niet maar een eigen grens die alleen de agent uitsluit (`team/jedag.mjs:130`); de watchtower sluit in zijn query `agent` en `kantoorscherm` uit (`team/jedag.mjs:173`) |
| `kantoorscherm/routes.mjs:6` en `dzt-schil.js:983-984`: de knop Dashboard rechtsboven in het portaal opent het dashboard | De knop opent `/tekst` met de titel Mijn taken (`dzt-schil.js:1013`); het commentaar op `dzt-schil.js:1007-1008` zegt dat ook. Een link naar `/dashboard` is in de gelezen schermbestanden niet gevonden |
| `wieiswaar/routes.mjs:4`: alleen lezen, niets bewaard | Hetzelfde bestand bewaart per sein de dag in `wieiswaar_stand` (`wieiswaar/routes.mjs:155-156`); `CLAUDE.md:3828` zegt alleen lezen behalve de bron |
| `seizoen/routes.mjs:75` en `seizoen/routes.mjs:82`: de moeilijkheid alleen voor tickets (alleen soort ticket) | De query sluit alleen de soort `taak` uit (`seizoen/routes.mjs:74`, `seizoen/routes.mjs:87-88`); de soorten van `werkitem` zijn `ticket`, `taak` en `dev` (`migraties/1020-werk.sql:35`), dus `dev` valt eronder. Of die CHECK later is gewijzigd is niet nagegaan `[onbekend]` |
| `seizoen/toets.mjs:71`: het commentaar zegt een gelezen leertekst 15 | De bewering eronder en de view geven 3 punten (`seizoen/toets.mjs:75`, `migraties/1223-checkin.sql:48`) |
| `seizoen/push.mjs:3` en `migraties/1087-seizoen-push.sql:3`: alleen toestellen die hij zelf in de Uren-app aanzette | De kaart Meldingen op dit toestel in het portaal zet een toestel ook aan voor de soort `seizoen` (`portaal/portaal.js:1210`, `portaal/portaal.js:1268`) |
| `seizoen/routes.mjs:12-14`: de tabel `PUNTEN` die het scherm toont als uitleg | De view kent ook 1 punt voor de stagepool (`migraties/1223-checkin.sql:57-58`); die staat niet in `PUNTEN` |
| `team/jedag.mjs:5-9`: per rol andere bronnen; voor de eigenaar niets, zijn Je dag blijft zoals hij is | De eigenaar krijgt wel het nieuws en `nieuwsSchrijven` (`team/jedag.mjs:184-187`); regel 14 van hetzelfde commentaar zegt dat ook |
| `app.js:1460-1464`: `#team` en `#team/<id>` in Command als watchtower | Op het portaal stuurt `portaalPlek` de naam `team` naar `/#team`, de lijst met profielen (`app.js:121`, `app.js:389-390`); het scherm van de watchtower wordt daar niet getoond |

Niet als verschil gevonden in de gelezen secties: `CLAUDE.md` (Profiel en Team in het portaal) komt op de velden, de grenzen, de routes en de audit overeen met `profiel/routes.mjs`; `CLAUDE.md` (Wie is waar) komt op de volgorde van Waar, Bezet, grijs, het sein en het beheer overeen met `wieiswaar/routes.mjs` en `wieiswaar/beheer.mjs`.

In `CLAUDE.md` van de repo is geen eigen sectie gevonden voor punten en seizoen, voor het kantoorscherm van 17 november 2026, voor Je dag voor iedereen van 29 oktober 2026 of voor het board van 30 november 2026; die onderdelen zijn alleen in commentaren en in losse regels van andere secties beschreven. `docs/handboek/moduleoverzicht.md:50` noemt het seizoen in één regel met de twee flags.
