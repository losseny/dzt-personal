# Notities: open vragen en niet onderzocht

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Voor een mens (Dennie, Losseny)**

1. Zijn de Notion-kopie, de AI-check en de dossierpagina bewust uit en blijft de code staan, of moeten de schermteksten mee (zie [knelpunten](knelpunten.md) 1)?
2. Is het bedoeling dat iedereen met `notitie.schrijven` een gedeelde notitie van een ander kan weghalen of terugzetten?
3. Wie vult het adres in van een mail die "adres niet gevonden" heeft en waar?
4. Blijft het klantdossier alleen voor de eigenaar, of is het bedoeld voor meer mensen?

**Buiten de code (stand in productie)**

5. De stand van de vlaggen `notitie.dossier`, `notitie.autotodo`, `notitie.mailvoorstel`, `cc.push.dossier` en `todo.postgres` in productie.
6. De waarde van de instelling `notitietodo` en of er rijen in `notitie_todo` en `notitie_vraag` met bron `ai` staan uit de tijd dat de AI-check draaide.
7. Of er rijen in `notitie_mail` met stand `concept` en waarden in `verwerk_*` staan.
8. Welke rollen in productie `notitie.schrijven` hebben en voor wie de module per persoon uit staat.

**Niet onderzocht**

9. `projectUitTitel` in `uren.mjs` (de projectherkenning), `maakGesprekTodo` in `mail/notion-todo.mjs`, `maakConcepten` in `mail/concepten.mjs`, `vraagBeeld` in `dag/lijst.mjs`, `vraagClaudeStroom`, `stilUur` en `inRust` in `push.mjs`, `volgendNr` en `weg` in `werk/projecttaken.mjs`, `teamlid` in `verslag/verslag.mjs`.
10. Hoe Command de lijst `mislukt` van de wachtrij toont en wat de gebruiker met een mislukte notitie kan.
11. De toetsbestanden regel voor regel; alleen de kopregels zijn gelezen.
12. Het plan `plannen/notion-eruit-18nov.md` en `plannen/klantdossier-uit-notities-28okt.md`, waar de code naar verwijst; die staan buiten de repo.
