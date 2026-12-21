# Verslag en opnames: herkomst

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | niet genoemd | waarneming | In het oude Command Center: Wispr "Half de lezingen mislukt of ongebruikt" | `docs/cc-v4-migratieplan.md:64` |
| 14 oktober 2026 | Dennie | besluit | Wispr in het oude Command Center "nu uit" | `docs/cc-v4-migratieplan.md:173-178` |
| 22 oktober 2026 | niet genoemd | regel | Bij de meetingkaart: een Wispr-lezer staat nog open, "keuze G1: pas als hij weer opneemt" | `CLAUDE.md:1492` (Meetingkaart en notities) |
| 25 oktober 2026 | Dennie | gevraagd | De idee-recorder: liedjes- en ideeënmemo's inspreken; de tekst eruit, to-do's en ideeën uitgewerkt in de notitie, netjes in zijn Google Drive | `idee/kern.mjs:1-4`; `migraties/971-idee.sql:1`; `docs/idee-iphone.md:3-4` |
| 29 oktober 2026 | Dennie | besluit | Stemnotities, vier keuzes op advies: bron is de bestaande notitie (geen tweede notitiemodule en geen Notion-database); een module met een eigen sleutel per laptop en het model via `claude -p`; schadelijk is privé en te beoordelen, na 30 dagen gewist; maskeren alleen wachtwoorden en sleutels | `stemnotitie/kern.mjs:1-10`; `CLAUDE.md:555-557` (Stemnotities); `migraties/1040-stemnotitie.sql:1-2` |
| 29 oktober 2026 | niet genoemd | waarneming | Bewijs per acceptatiecriterium van fase 0; de laptopapp op een echte laptop en Cloudflare Access met een servicetoken nog niet bewezen | `stemnotitie/fase0-bewijs.md:1-20` |
| 29 oktober 2026 | niet genoemd | besluit | De norm "binnen 10 s" geldt voor Command, niet meer voor Notion | `stemnotitie/fase0-bewijs.md:9` |
| 30 oktober 2026 | Dennie | gezegd | "we houden whisper API wel even aan" (uitschrijven op de laptop via OpenAI) | `stemnotitie/laptop/dzt_stem.py:3-4`; `stemnotitie/laptop/LEESMIJ.md:5`; `CLAUDE.md:560` |
| 30 oktober 2026 | Dennie | gevraagd | "ik heb nu een whisper flow meeting notes, ik wil eigenlijk dat die automatisch in mijn concepten komt in een dzt-style ... en dat het ook in notion komt" | `wispr/lezer.mjs:2-4`; `migraties/1050-wispr.sql:1-2` |
| 30 oktober 2026 | Dennie | besluit | "Ja, bouw de Wispr-workflow zoals voorgesteld" | `wispr/lezer.mjs:4`; `migraties/1050-wispr.sql:12` |
| 30 oktober 2026 | Dennie | gevraagd | "Meeting - report in dzt-style - email - todos in project - project in klantkaart"; zijn keuzes: het verslag vanzelf op de klantkaart, de actiepunten vanzelf als taak in het project, de recap-mail een voorstel in Command met de tekst in de mail en zonder bijlage | `verslag/verslag.mjs:2-4`; `migraties/1056-verslag.sql:1-4`; `migraties/1056-verslag.sql:26` |
| 30 oktober 2026 | niet genoemd | regel | Gekoppeld met Wispr is: er is een token; een clientregistratie zonder token telt niet | `wispr/lezer.mjs:75-76` |
| 30 oktober 2026 | niet genoemd | regel | Een Wispr-fout met code en korte melding in het log, omdat "wispr Error" niets zei | `server.mjs:2278` |
| 30 oktober 2026 | niet genoemd | waarneming | Review: zonder samenvatting begon de notitie met de eigen notities; die mogen nooit in het verslag | `verslag/toets.mjs:31` |
| 31 oktober 2026 | niet genoemd | regel | Het verslag krijgt het briefhoofd van de offerte (keuze 11) in plaats van de navy band | `verslag/verslag.mjs:108` |
| 12 november 2026 | niet genoemd | waarneming | Een opname met een kale titel hing via een deeltekst van een uurnotitie aan een verkeerd project; sindsdien koppelt een kale titel of een deeltekst nooit (namen niet overgenomen) | `wispr/lezer.mjs:133`; `wispr/toets.mjs:77-78` |
| 20 november 2026 | Dennie | gezegd | "ik wil eigenlijk die documentation juist in de webpagina met een optie om een pdf te downloaden"; het verslag bewaart naast de PDF de HTML | `migraties/1246-klant-document-html.sql:1-3`; `CLAUDE.md:2934-2937` |
| 20 november 2026 | Dennie | besluit | "Opnieuw maken": de oude verslagen krijgen hun webversie, alleen als de gegevens er nog zijn en de PDF ermee overeenkomt | `verslag/webversie.mjs:1-3`; `CLAUDE.md:2942-2943` |
| 20 november 2026 | Dennie | gezegd | De meeting notes "niet als pdf, maar gewoon als HTML ... à la minuut in die HTML ... kunnen aanpassen" (bewerken hoort bij de module `klanten`) | `migraties/1275-reisbudget-verslag-web.sql:5-6` |

De bronnen buiten de repo (het bouwdocument van de stemnotities en `plannen/va-broekzak-bouwplan.md`) zijn niet gelezen `[onbekend]`.
