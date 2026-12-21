# SVC-38 Stil is dicht

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ticket uit de monitoring dat nog in Triage staat en waarvan het apparaat 5 dagen niets meldde, gaat vanzelf op Klaar met een sluitopmerking.
- **Stand in v1:** achter de flag `werk.storing.sluiten`, beginwaarde true (`migraties/1289-oplevering-zonder-handtekening.sql:11-13`). Draait in de spiegelronde zodra het portaal schrijft (`werk/spiegel.mjs:343`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de regel (auteur "Regel").
- **Schermen:** geen.
- **Routes, functie of taak:** `stilSluiten` (`werk/storing.mjs:266-278`).
- **Regels:** alleen bron `storing`, status Triage, ouder dan 5 dagen, zonder melding van het apparaat in de laatste 5 dagen (`werk/storing.mjs:28`, `werk/storing.mjs:268-272`). Bezig, wacht of review blijft open (`werk/storing.mjs:262-263`). Er komen twee regels in het werklog: een gebeurtenis met de status en een interne opmerking in het sluitsjabloon (`werk/storing.mjs:30`, `werk/storing.mjs:273-276`). Het schrijft rechtstreeks in de database, niet via `wijzig()`, zonder audit (`werk/storing.mjs:268-276`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`; leest `apparaat_melding`.
- **Toets:** `werk/toets-storing.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stilSluiten`, `STIL_DAGEN`, `STIL_OPMERKING` | `werk/storing.mjs:266`, `werk/storing.mjs:28`, `werk/storing.mjs:30` |
