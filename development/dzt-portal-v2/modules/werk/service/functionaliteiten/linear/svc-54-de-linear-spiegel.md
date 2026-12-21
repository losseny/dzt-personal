# SVC-54 De Linear-spiegel

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk kwartier de issues uit Linear die sinds de cursor veranderden en eens per 24 uur een volle ronde, alleen lezen, alle teams, ook gearchiveerd. Issues worden werkitems met hun opmerkingen, oude sleutels, ouders, relaties en bijlagen; de Linear-projecten en mijlpalen worden bijgehouden en via de koppellijst aan DZT-projecten gehangen.
- **Stand in v1:** achter `werk` (`werk/spiegel.mjs:335`). Met `werk.schrijver` aan schrijft de spiegel niets meer in items, opmerkingen, projecten of fases; hij doet dan alleen de brug, de storingsrondes en de bijlagen (`werk/spiegel.mjs:340-344`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde met het geheim `linear-lezen` (`server.mjs:1716`).
- **Schermen:** geen; voor de overstap toont de lijst tot wanneer gelezen is (`werk/scherm.js:343`).
- **Routes, functie of taak:** taak `werk-spiegel`, elke `15 * 60_000` ms (`server.mjs:2059-2064`); `spiegelRonde` (`werk/spiegel.mjs:334-391`), `bewaar` (`werk/spiegel.mjs:61-99`), `koppel` (`werk/spiegel.mjs:242-255`), `projectenEnFases` (`werk/spiegel.mjs:189-207`), `koppelViaNotion` (`werk/spiegel.mjs:224-239`), `KOPPEL_ITEMS` (`werk/spiegel.mjs:213-217`).
- **Regels:** alleen de teams SER, PRO en DZT, als ticket, taak en dev (`werk/kern.mjs:57`, `werk/spiegel.mjs:65-66`). Status uit het type en de naam van de Linear-status en de labels; een onbekend type wordt Backlog, nooit Klaar (`werk/kern.mjs:93-107`). Labels alleen uit de vaste lijst van 14 (`werk/kern.mjs:50-52`, `werk/kern.mjs:87`). De klant alleen als precies één actieve klant past op het begin van de projectnaam (`werk/kern.mjs:114-119`). Bijwerken alleen als `updatedAt` in Linear veranderde (`werk/spiegel.mjs:77`). 25 issues per vraag met hooguit 50 opmerkingen (`werk/spiegel.mjs:37-43`). Vijf minuten overlap met de vorige ronde (`werk/spiegel.mjs:349-350`). Een fout halverwege laat de cursor staan (`werk/spiegel.mjs:330-333`, `werk/spiegel.mjs:384-385`). Een mijlpaal van een gekoppeld project wordt één keer een fase; daarna is de fase van DZT (`werk/spiegel.mjs:184-206`). De koppeling via Notion alleen voor een niet gekoppeld project; twijfel geeft niets (`werk/spiegel.mjs:219-239`). In het log alleen tellingen en codes (`werk/spiegel.mjs:6`, `server.mjs:2062`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`, `werk_alias`, `werkrelatie`, `werkbijlage`, `werkbijlage_item`, `werk_linear_project`, `projectfase`, `werk_spiegel`; leest `gebruiker`, `klant`, `externe_ref`.
- **Toets:** `werk/toets.mjs` (de spiegel met een nep-Linear: vol en delta, aliassen, opmerkingen, ouders, relaties, vlag uit).
- **Zekerheid:** `[gecontroleerd]`; `leesNotionBron` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `spiegelRonde`, `bewaar`, `koppel`, `vraag` | `werk/spiegel.mjs:334`, `werk/spiegel.mjs:61`, `werk/spiegel.mjs:242`, `werk/spiegel.mjs:50` |
| `statusUit`, `labelsUit`, `klantVoorProject`, `relatieUit` | `werk/kern.mjs:93`, `werk/kern.mjs:87`, `werk/kern.mjs:114`, `werk/kern.mjs:122` |
| taak | `server.mjs:2059` |
