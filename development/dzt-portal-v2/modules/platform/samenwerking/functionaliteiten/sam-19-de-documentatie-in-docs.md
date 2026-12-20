# SAM-19 De documentatie in `docs/`

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de map `docs/` met 76 bestanden: het bouwplan en de documenten van de eerste fasen, opdrachten en opleveringen per module, onderzoeken, ontwerpen en plannen, de stijldocumenten, handleidingen voor gebruikers, het implementatiepakket van DZT Mail, het handboek, de documenten voor de samenwerking met Codex en een archief.
- **Stand in v1:** de map bestaat. Het overzicht per bestand, met de module waar het bij hoort, staat in [documentatie/docs-overzicht.md](../documentatie/docs-overzicht.md). `[gecontroleerd]` voor de lijst en het aantal regels.
- **Wie:** volgens `docs/AI_COLLABORATION.md:12` zijn de documenten van Claude, met Codex.
- **Schermen:** geen scherm; de server serveert de map niet (in `server.mjs` komt `docs/` alleen in commentaar voor: `server.mjs:3`, `server.mjs:976`, `server.mjs:1606`, `server.mjs:1610`).
- **Routes, functie of taak:** geen. Het enige pad uit `docs/` dat de code als gegeven kent, is `docs/overdracht/<naam>.md` in `FRONTEND` (`codex/publicatie.mjs:14`).
- **Regels:** veel documenten dragen een datum en een status in de eerste regels; een deel beschrijft een plan of een onderdeel dat later is vervangen of verwijderd (bijvoorbeeld `docs/ontwerp-exact-doorsturen.md` tegenover `CLAUDE.md:1130`). 48 van de 76 bestanden worden niet bij naam genoemd in `CLAUDE.md` of `AGENTS.md` (telling op de bestandsnaam, zie [knelpunten](../knelpunten.md)).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de lijst; van de meeste bestanden zijn alleen de titel en de eerste regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het overzicht per bestand | [documentatie/docs-overzicht.md](../documentatie/docs-overzicht.md) |
