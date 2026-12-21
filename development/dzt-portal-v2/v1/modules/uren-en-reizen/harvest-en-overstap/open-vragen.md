# Harvest en overstap: open vragen

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. Is het afkoppelen op 28 november 2026 in productie gelopen? Staan de sleutelbestanden nu als `.afgekoppeld` in de kluis? (stand in productie)
2. Draait de ronde `harvest-facturen` op het meetpunt nog, of is ze na het afkoppelen weggevallen? (stand in productie)
3. Worden er na 28 november 2026 nog facturen of uren in Harvest gemaakt? `docs/overstap-2027.md:25` zegt dat de laatste facturen van 2026 nog in Harvest komen; zonder import komen die niet in het archief. (Dennie)
4. Is het Harvest-archief geëxporteerd voor de bewaarplicht, zoals `CLAUDE.md:38-39` noemt? (Dennie; buiten de code)
5. Zijn er projecten die in Harvest per persoon of zonder tarief rekenden en die de overstapcheck niet toont? (stand in productie)
6. Is `docs/overstap-2027.md` nog het stappenplan, nu de code een eerdere afkoppeldatum en een doorlopende reeks heeft? (Dennie, Losseny)
7. Wat gebeurt er met de geplande taak `harvest-week-invullen` na de overstap (`CLAUDE.md:219`, `CLAUDE.md:450`)? Die taak staat buiten de repo. (Dennie)
8. Niet onderzocht: hoe `po/po.mjs`, `sales.mjs` (`uitEstimate`), `orders/orders.mjs`, `facturen.mjs` en `financien/` reageren op een ontbrekende sleutel of op `archief_leeg`.
