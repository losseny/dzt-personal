# Chat en teambord: open vragen en niet onderzocht

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Voor een mens (Dennie, Losseny):

1. Staan `teambord`, `teambord.team`, `scherm.delen` en `chat.koppeling` in productie aan? `CLAUDE.md:3551` zegt dat het teambord op 6 december 2026 voor het hele team aan ging; voor de andere twee is niets gevonden.
2. Hoort de rol `finance` in de chat (`TEAM` sluit hem niet uit) en niet op het teambord (de kring sluit hem wel uit)? Zie knelpunt 1.
3. Is het de bedoeling dat een stagiair op de Morning sync het aantal taken van een ander ziet? Zie knelpunt 16.
4. Moet de samenvatting na een focus ook komen als de focus in de stille uren afliep? Zie knelpunt 10.
5. Is de bewaartermijn van een jaar ook bedoeld voor de inbox-regels van de chat en het logboek `scherm_sessie`?

Buiten de code:

6. Hoeveel serverprocessen draaien in productie; daarmee hangt af of typen, signalen en opruimen per proces gescheiden zijn (knelpunt 4).
7. Of scherm delen in de praktijk verbinding maakt buiten kantoor en VPN (knelpunt 14).
8. Wat `bouwpoort.json:83` met het getal 12 bij `teambord/toets.mjs` bedoelt.
9. De plannen `plannen/inbox-in-command-3nov.md`, `plannen/meekijken-in-portaal-23nov.md`, `plannen/teambord-status-modus-5dec.md` en `plannen/morning-sync-6dec.md` en de root-`CLAUDE.md` met "Uitzondering: koppelbare groepen voor Claude" staan buiten de repo en zijn niet gelezen.
10. `werk/toets-partner.mjs:28` zet een vlag `chat` aan; in de migraties is geen vlag met die sleutel gevonden. Of die ooit bestond, is `[onbekend]`.

Niet onderzocht in de code:

11. `leesTeamVandaag` en `standVan` (`kantoorscherm/`), `zakelijkeAfspraken` (`team/jedag.mjs`), `leesOpenWerk` (`werk/signalen.mjs`), `standenVan` (`werk/projectauto.mjs`), `filterStap` (`privacyfilter.mjs`) en `stuurPush` (`push.mjs`) zijn alleen op hun kop gelezen.
12. Het venster van de inbox met chat en @genoemd (`inbox/inbox.js`) is niet helemaal gelezen.
13. De toetsbestanden zijn niet regel voor regel gelezen.
