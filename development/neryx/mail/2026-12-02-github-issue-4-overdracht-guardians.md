# [dz-technologies-dev/neryx] Overdracht: Server Guardian en Client Guardian koppelen aan Neryx (Issue #4) (2 december 2026)

- **Wat het is:** twee meldingen van GitHub over issue #4 in de repo dz-technologies-dev/neryx. Dennie (GitHub-account Dennie-Zaad) maakte het issue aan en wees het toe aan Losseny (GitHub-account lossenydzt). Het issue is de overdracht van het Guardian-werk.
- **Van / aan / cc:** beide berichten: van Dennie-Zaad via notifications@github.com; aan dz-technologies-dev/neryx (neryx@noreply.github.com); cc lossenydzt (losseny@dztechnologies.nl) en Assign (assign@noreply.github.com).
- **Datum en tijd (Nederlandse tijd):**
  - Bericht 1 (toewijzing): woensdag 2 december 2026, 15:15:16 (API: 2026-12-02T14:15:16Z).
  - Bericht 2 (tekst van het issue): woensdag 2 december 2026, 15:15:19 (API: 2026-12-02T14:15:19Z).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "[dz-technologies-dev/neryx] Overdracht: Server Guardian en Client Guardian koppelen aan Neryx (Issue #4)", thread-id 1a2371c173a7b5d7. Beide berichten stonden op 4 december 2026 als ongelezen in de inbox. Het issue zelf: https://github.com/dz-technologies-dev/neryx/issues/4
- **Bijlagen en links:** geen bijlagen. Links en genoemde documenten (de inhoud is niet opgehaald):
  - https://github.com/dz-technologies-dev/neryx/issues/4
  - OVERDRACHT-LOSSENY.md: https://github.com/dz-technologies-dev/neryx-client-guardian/blob/main/docs/OVERDRACHT-LOSSENY.md
  - dz-technologies-dev/milestone-toolkit#1, dz-technologies-dev/neryx#2, dz-technologies-dev/neryx#3 (pull requests)
  - docs/CLIENT-GUARDIAN-WORKSTATION.md (in PR neryx#3), docs/REMOTE-SESSION.md (in de Client Guardian-repo), agent/tests/test_changes_collector.py, de map neryx-patch/ in de Client Guardian-repo.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026

## De mail (letterlijk)

### Bericht 1: toewijzing, 2 december 2026, 15:15:16

> Assigned #4 to @lossenydzt.
>
> --
> Reply to this email directly or view it on GitHub:
> https://github.com/dz-technologies-dev/neryx/issues/4#event-37968247653
> You are receiving this because you were assigned.
>
> Message ID: <dz-technologies-dev/neryx/issue/4/issue_event/37968247653@github.com>

### Bericht 2: het issue, 2 december 2026, 15:15:19

> Dennie-Zaad created an issue (dz-technologies-dev/neryx#4)
>
> Hoi Losseny, hieronder de overdracht van het Guardian-werk. Alles staat op GitHub, niets is gemerged of uitgerold. Volledige uitleg: [OVERDRACHT-LOSSENY.md](https://github.com/dz-technologies-dev/neryx-client-guardian/blob/main/docs/OVERDRACHT-LOSSENY.md) in `neryx-client-guardian`.
>
> ## Te reviewen en mergen, in deze volgorde
> - [ ] **Server Guardian:** dz-technologies-dev/milestone-toolkit#1 en daarna dz-technologies-dev/neryx#2 (horen bij elkaar, CI groen). Eerst testen op een test-recorder, niet bij een klant.
> - [ ] **Client Guardian in Neryx:** dz-technologies-dev/neryx#3 (staat standaard uit). Testcommando's in `docs/CLIENT-GUARDIAN-WORKSTATION.md` van die PR (`--once` en de toestemmingsdemo). #2 en #3 raken allebei `agent/tests/test_changes_collector.py`: na de eerste merge kan de tweede een kleine conflict-fix nodig hebben.
>
> ## Open beslissingen (samen met Dennie)
> - [ ] Python of .NET voor Neryx. De oude `neryx-patch/` in de Client Guardian-repo is voor firstmate-v3 en past niet op deze repo.
> - [ ] Hoe werkplekdata bij Neryx komt: agent op de werkplek of via ssh vanaf elders; lichte werkplek-agent is nog niet gebouwd.
> - [ ] Scherm delen zonder de gebruiker uit te loggen (fase 2 van `docs/REMOTE-SESSION.md` in de Client Guardian-repo).
> - [ ] Dashboardteksten voor `local_allowed` / `local_denied` / `local_stopped`.
>
> ## Let op bij review
> - `status.json` van de Client Guardian is door de gebruiker te wijzigen: alleen tonen, nooit herstel op baseren.
> - Release 0.4.5 van de Client Guardian (nieuw uiterlijk, plugin 0.8.0) kan alleen vanaf de pc van Dennie (releasesleutel). Nooit een nieuwe sleutel maken.
>
> [emoji weggelaten] Generated with [Claude Code](https://claude.com/claude-code)
>
> --
> Reply to this email directly or view it on GitHub:
> https://github.com/dz-technologies-dev/neryx/issues/4
> You are receiving this because you were assigned.
>
> Message ID: <dz-technologies-dev/neryx/issues/4@github.com>

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Losseny staat in de mail in de cc (de mail is gericht aan de repo), maar het issue is aan hem toegewezen ("Assigned #4 to @lossenydzt.") en de tekst spreekt hem aan ("Hoi Losseny"). Het is dus een taak direct aan Losseny, van Dennie.
- Wat wordt overgedragen:
  1. Reviewen en mergen, in deze volgorde:
     - Server Guardian: eerst milestone-toolkit PR #1, daarna neryx PR #2. Eerst testen op een test-recorder, niet bij een klant.
     - Client Guardian in Neryx: neryx PR #3 (staat standaard uit), met de testcommando's uit docs/CLIENT-GUARDIAN-WORKSTATION.md. Na de eerste merge kan de tweede een kleine conflict-fix nodig hebben in agent/tests/test_changes_collector.py.
  2. Vier open beslissingen, samen met Dennie te nemen: Python of .NET voor Neryx; hoe werkplekdata bij Neryx komt (agent op de werkplek of via ssh); scherm delen zonder de gebruiker uit te loggen (fase 2 van docs/REMOTE-SESSION.md); dashboardteksten voor local_allowed, local_denied en local_stopped.
  3. Twee aandachtspunten bij de review: status.json van de Client Guardian alleen tonen en er nooit herstel op baseren; release 0.4.5 van de Client Guardian kan alleen vanaf de pc van Dennie, en er mag nooit een nieuwe sleutel worden gemaakt.
- Deadline: er staat geen deadline in het issue.
- Nummers: issue #4 (neryx), PR milestone-toolkit #1, PR neryx #2, PR neryx #3; Client Guardian release 0.4.5 en plugin 0.8.0.
