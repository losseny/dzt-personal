# Uren: open vragen en niet onderzocht

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Welke vlaggen van [flags en instellingen](flags-en-instellingen.md) staan in productie aan? Voor wie?
- Welke rollen hebben in productie welke rechten (zie de kanttekening in [inventaris/rechten.md](../../../inventaris/rechten.md))?
- Wordt het scherm Uren in Command nog gebruikt nu `app.` naar `/urenapp` doorstuurt? Door wie?
- Heeft iemand de agenda-automaat (`agenda_auto`) aan staan?
- Blijft de reisherkenning uit de agenda (`uren.reisvraag`) uit?
- Bestaat de geplande taak `harvest-week-invullen` met `DZT_UREN_MEESCHRIJVEN` nog?
- Wat is de bedoeling bij een ticket zonder project en zonder klant (zie [verschillen tussen documentatie en code](verschillen-documentatie-en-code.md))?

Buiten de code:

- De stand van de database: aantallen uren, weken, voorstellen en toestellen.
- De plannen waar de code naar verwijst (`plannen/uren-medewerker-27okt.md`, `plannen/reisvraag-uren-16nov.md`, `plannen/portaal-offline-17nov.md`) staan niet in de repo.
- Gedrag op een echte telefoon; `CLAUDE.md:2212` zegt dat een echte iPhone of Android in vliegtuigmodus niet is getest `[alleen documentatie]`.

Niet onderzocht in de code:

- `agenda.mjs` (lezen van Google, tokens, `koppel`), `push.mjs` (`stuurPush`, `keurInschrijving`), `ritten.mjs` (keuring van de rit), `vertrekadres.mjs` (`GET /api/ritafstand`).
- `dag/kern.mjs` (`isReisinfo`, `VNR`, `LUCHTHAVEN`), `vandaag/dag.mjs` (`PRIVESPORT`), `dag/voorbereiding.mjs` (`klantVan`, `klantZoek`), `learning/dagplan.mjs` (`UREN`, `KLUSSEN`), `koppeling.mjs` (`normaliseer`).
- `harvest.mjs` (hoe de import met vergrendelde regels en vaste weken omgaat; `CLAUDE.md:202` zegt dat het slot ook daar geldt `[alleen documentatie]`), `facturen.mjs` (gebruik van `uur.factuur` en de tarieven op de regel), `payroll/`.
- `dzt-schil.js` (`dztOffline`, `h`, `vul`, `toast`, `dztKleur`), `inbox.js`, `ritten/schermen.js`.
- De toetsbestanden regel voor regel; `docs/oplevering-module-1.md`.
- Het versturen van de wachtrij in Command en de servicewerker van Command.
- `inbox_meld` en de tabel van het belletje.
