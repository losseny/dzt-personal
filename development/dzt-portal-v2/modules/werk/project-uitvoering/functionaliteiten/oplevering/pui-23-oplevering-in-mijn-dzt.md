# PUI-23 De oplevering in Mijn DZT

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant ziet in Mijn DZT de stand van de oplevering: voor het tekenen alleen aantallen, daarna wie tekende, wanneer, de restpunten en het rapport.
- **Stand in v1:** alleen voor projecten waar de oplevering aan staat (`oplevering/oplevering.mjs:164`). `[gecontroleerd]`.
- **Wie:** de klant in Mijn DZT; de rechten van Mijn DZT horen bij Klantportaal.
- **Schermen:** Mijn DZT (niet gelezen).
- **Routes, functie of taak:** `opleveringVoorKlant` (`oplevering/oplevering.mjs:162-173`), aangeroepen in `klantportaal/routes.mjs:370`.
- **Regels:**
  - Voor vastleggen: totaal, nagelopen, goed, niet goed en n.v.t., nooit de punten (`oplevering/oplevering.mjs:167-168`, commentaar `oplevering/oplevering.mjs:156-161`).
  - Na vastleggen ook tijd, naam, namens, het id van het rapport en de restpunten met titel en opmerking (`oplevering/oplevering.mjs:169-170`).
- **Gegevens:** leest `oplevering` en de bronnen van PUI-12.
- **Toets:** `oplevering/toets.mjs:186`.
- **Zekerheid:** `[gecontroleerd]` voor de functie; het scherm van Mijn DZT is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `opleveringVoorKlant` | `oplevering/oplevering.mjs:162` |
