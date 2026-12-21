# MLN-27 Factuurlabel en orderlabel in Gmail

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een factuur of order in de mail krijgt in Gmail een vast bestaand label op de inkomende berichten van het gesprek.
- **Stand in v1:** achter het beleid van de actie (MLN-25); de Gmail-koppeling volgt de flag `mail.gmail` (`mail/notion-todo.mjs:261`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; met de toestemming van de actor voor de mailbox (`mail/notion-todo.mjs:257`, `mail/notion-todo.mjs:268`).
- **Schermen:** geen eigen scherm; Ongedaan in de werklijst (MLN-30).
- **Routes, functie of taak:** de tak `label` in `voerActiesUit` (`mail/notion-todo.mjs:256-273`); `FACTUURLABEL`, `ORDERLABEL`, `labelVan` (`mail/notion-todo.mjs:28-32`).
- **Regels:**
  - Het label op exacte naam, nooit aangemaakt; bestaat het niet, dan mislukt de actie (`mail/notion-todo.mjs:27-31`). De labelnamen staan vast in de code (`mail/notion-todo.mjs:28`, `mail/notion-todo.mjs:31`).
  - Sleutel `orderlabel` geeft het orderlabel, anders het factuurlabel (`mail/notion-todo.mjs:32`).
  - Zonder Gmail-dienst: `mislukt` met `geen_gmail`; al gevraagd: `onbekend` met `gevraagd_onzeker` (`mail/notion-todo.mjs:258-259`).
  - Hooguit 100 inkomende berichten; claim voor het zetten; geen berichten: `mislukt` (`mail/notion-todo.mjs:262-267`).
  - Uitkomst `bevestigd` = `gedaan`, `mislukt` = `mislukt`, anders `onbekend` (`mail/notion-todo.mjs:270-271`).
- **Gegevens:** schrijft `mail_actie`; leest `mail_messages`, `feature_flag`.
- **Toets:** `mail/toets.mjs:1872-1896`.
- **Zekerheid:** `[gecontroleerd]`. `factuurLabel` in `mail/gmail-dienst.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `label` | `mail/notion-todo.mjs:256` |
