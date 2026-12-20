# ACH-11 Periodetaken overslaan als de AI uit staat

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vier taken die hun periode (dag, tijdvak, week) vastleggen voordat het model draait, starten hun ronde niet zolang de AI-route op `uit` staat. De taak krijgt dan een pauze.
- **Stand in v1:** aan; werkt alleen als de stand van ACH-15 `uit` is.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; in ACH-13 staat de stand `ai_uit` met de uitkomst `pauze`.
- **Routes, functie of taak:** geen route; `CLAIMT_PERIODE` (`achtergrond.mjs:60`) en de controle in `ronde` (`achtergrond.mjs:148`). De server geeft `aiUit: () => routeStand() === 'uit'` mee (`server.mjs:1742`).
- **Regels:**
  - De namen zijn `board-tips`, `groei-rapport`, `learning-week` en `mail-ronde` (`achtergrond.mjs:60`).
  - De ronde wordt niet gestart; `poging` wordt nu, de stand `ai_uit` en de uitkomst `pauze`. `succes`, `fout` en de reeks blijven staan (`achtergrond.mjs:148`).
  - Andere AI-taken starten wel; hun startfunctie geeft dan `ai_uit` (ACH-18).
- **Gegevens:** de stand in het geheugen, bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:338-344`.
- **Zekerheid:** `[gecontroleerd]`. Of deze vier taken hun periode inderdaad vooraf vastleggen, is niet in hun eigen code nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `CLAIMT_PERIODE` | `achtergrond.mjs:60` |
| De controle in `ronde` | `achtergrond.mjs:148` |
