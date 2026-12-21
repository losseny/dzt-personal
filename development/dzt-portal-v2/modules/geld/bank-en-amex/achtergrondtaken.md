# Bank en AMEX: achtergrondtaken

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `amex-voorstel` | ai | `6 * 60 * 60e3` | Open AMEX-regels indelen met vaste regels (`deelIn` met `agendaProjecten`), daarna een voorstel van het model voor wat open is en nog geen voorstel had (BNK-23) | `server.mjs:2020-2027`; soort `achtergrond.mjs:47` |
| `amex-fleur` | regel | `60 * 60e3` | Het Excel-overzicht van een afgelopen en helemaal ingedeelde periode op een werkdag van 09:00 tot 18:00 één keer per periode naar het vaste adres van de boekhouder (BNK-26) | `server.mjs:2028-2032`; soort `achtergrond.mjs:47` |

Ook op de achtergrond, zonder taak: na een AMEX-upload start `voorstelRonde` los van het verzoek; het wacht eerst hooguit 60 keer 500 ms tot de import zichtbaar is (`ritten.mjs:414-417`). De knop Voorstel start ook een ronde op de achtergrond (`amex/amex.mjs:440-443`).

De bank heeft geen achtergrondtaak: alles gebeurt bij het inlezen.
