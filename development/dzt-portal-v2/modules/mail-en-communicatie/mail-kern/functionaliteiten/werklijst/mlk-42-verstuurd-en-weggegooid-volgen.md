# MLK-42 Verstuurd en weggegooid volgen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke opvraag van de werklijst kijkt de server of een antwoord intussen in Gmail is verstuurd (dan is het werkitem `verstuurd` en mogelijk het gesprek Klaar) en of een DZT-concept in Gmail is weggegooid (dan ook in DZT weg). Een concept dat de gebruiker buiten DZT Mail in het gesprek zette, telt als concept.
- **Stand in v1:** aan; geen route of taak van zichzelf, het draait in `werklijst` (`mail/werklijst.mjs:324`, `mail/werklijst.mjs:332`). `[gecontroleerd]`.
- **Wie:** de server, voor de actor die de werklijst opvraagt; alleen als `editor` (`mail/werklijst.mjs:481`).
- **Schermen:** geen; de uitkomst staat op de kaarten.
- **Routes, functie of taak:** `volgVerstuurd` (`mail/werklijst.mjs:477-489`); `volgGmailConcepten` (`mail/werklijst.mjs:499-521`); `laatsteVanHem`, `klantWachtSinds` voor andere modules (`mail/werklijst.mjs:529-551`).
- **Regels:** een antwoord-item is verstuurd als na het bericht van zijn eigen versie een eigen uitgaand bericht aan die afzender staat; doorsturen naar een collega telt niet (`mail/werklijst.mjs:472-484`). Daarna Klaar als alles af is (`mail/werklijst.mjs:485-487`). De conceptlijst van Gmail wordt per persoon hooguit eens per minuut gelezen (`mail/werklijst.mjs:499-511`). Weg in DZT alleen als de lijst volledig is, het item open, het concept in Gmail stond voor de lijst werd gelezen en nu ontbreekt (`mail/werklijst.mjs:517-519`). Zonder koppeling of bij een leesfout gebeurt niets (`mail/werklijst.mjs:501`, `mail/werklijst.mjs:509`). In Gmail verandert niets (`mail/werklijst.mjs:494-495`).
- **Gegevens:** schrijft `mail_werkitem`, `mail_bak`, `mail_drafts`; leest `mail_messages`, `mail_threads`.
- **Toets:** `mail/toets.mjs:2821` (Beantwoord), `mail/toets.mjs:2846` (datacheck 21 okt).
- **Zekerheid:** `[gecontroleerd]`. `ITEM_BEANTWOORD` staat in `mail/weging.mjs` en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgVerstuurd`, `volgGmailConcepten`, `laatsteVanHem`, `klantWachtSinds` | `mail/werklijst.mjs:477`, `mail/werklijst.mjs:500`, `mail/werklijst.mjs:546`, `mail/werklijst.mjs:529` |
