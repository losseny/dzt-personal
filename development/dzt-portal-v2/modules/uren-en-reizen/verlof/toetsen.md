# Verlof: toetsen

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `verlof/toets.mjs` | ja: `node verlof/toets.mjs` in `toets:keten` (`package.json:18`); los als `npm run toets:verlof` (`package.json:24`); in `bouwpoort.json:95` met de waarde 76 (betekenis van die waarde niet onderzocht) | Pure regels: werkdagen zonder feestdag over de jaarwissel, halve dag, wettelijk recht naar rato, overwerk boven contract plus vijf uur, overzicht en saldo, keuring van de aanvraag, omschrijving (`verlof/toets.mjs:8-55`). Tegen het toetscluster: migratie 1550, geen DELETE, eerst alleen de eigenaar, aanvragen van elke soort, één opgave per week, zonder uren, saldo, contracturen of HR-map geen aanvraag, belletje zonder notitie, alleen de eigenaar beslist, `row_version` en al beslist, intrekken, het team ziet alleen zichzelf, één persoon per jaar, HR zet contracturen en recht, de dagkaart van Mijn week, de herinnering op een vakantiedag, Wie is waar grijs zonder reden, de audit zonder notitie (`verlof/toets.mjs:57-177`) |
| `scripts/proef.mjs` met `PROEF_VERLOF=1` | nee | Proefgegevens voor een handmatige doorloop (`scripts/proef.mjs:139-150`; `docs/overdracht/2026-12-19-verlof.md:18-19`) |

In `verlof/toets.mjs:65` staan e-mailadressen van het team hard als testaccounts (adressen niet overgenomen).

## Wat de toetsen niet dekken, voor zover te zien

- Het scherm Verlof in `urenapp/urenapp.js` (tegels, vensters, teamtabel, jaarkiezer); de overdracht noemt dat screenshots niet gemaakt zijn (`docs/overdracht/2026-12-19-verlof.md:19`).
- Het beheerscript `verlof/beheer.mjs`.
- Afwijzen met een belletje naar de aanvrager; de toets keurt goed en wijst een al beslist verzoek af (`verlof/toets.mjs:124-129`). `[onbekend]` of een geslaagde afwijzing elders getoetst wordt.
- Een overwerkopgave voor een week ouder dan acht weken (`verlof/routes.mjs:203`).
- De weergave op Mijn week (weekdoel, gaten, vorm) in het scherm.
- Twee gelijktijdige goedkeuringen van vrije uren van het saldo.
