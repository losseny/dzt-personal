# Notion-archief: verschillen tussen documentatie en code

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `migraties/1211-notion-archief.sql:28`: `waar` is `'blok:<id>'`, `'veld:<naam>'` of `'omslag'` | Een veld krijgt ook een volgnummer: `veld:<naam>:<volgnummer>` (`notion-archief/archiveer.mjs:60`; toets `notion-archief/toets.mjs:52`) |
| `CLAUDE.md:2038-2041`: rijen die met een eigen Notion-toegang (MCP) zijn opgehaald staan in het archief met `props._bron = 'notion-mcp'`, de inhoud als Notion-Markdown in `tekst`, zonder `blokken` | Geen code in de repo schrijft zulke rijen: zoeken op `notion-mcp` en `_bron` in de code geeft geen treffer voor het archief `[alleen documentatie]`. Dat de ronde ze niet aanraakt, klopt: de ronde verwijdert niets en leest alleen wat in de zoeklijst staat (`notion-archief/archiveer.mjs:98-111`) |
| Commentaar `notion-archief/archiveer.mjs:9-10` en `CLAUDE.md:2036`: een fout komt in de kolom `fout` en de volgende keer wordt die pagina opnieuw geprobeerd | Een pagina waarvan de tekst of de opmerkingen niet te lezen waren, krijgt geen `fout` en wordt de volgende keer overgeslagen als ze in Notion niet veranderde (`notion-archief/archiveer.mjs:123`, `notion-archief/archiveer.mjs:125`, `notion-archief/archiveer.mjs:111`). Het commentaar noemt dit wel als telling `onvolledig` (`notion-archief/archiveer.mjs:106`) |
| `CLAUDE.md:2035`: de back-up naar Drive gaat elke 4 uur | Niet in deze module; de back-up neemt het archief mee (`backup.mjs:123`, `backup.mjs:136-137`). Het interval is niet in deze module nagegaan `[onbekend]` |

Niet als verschil gevonden: het overslaan, het opnieuw proberen van een mislukt bestand, de verse lezing van een pagina, de grens van
100 MB, de links van externe bestanden, de rechten en het log met alleen aantallen komen overeen met `CLAUDE.md:2030-2043` en met de
commentaren in `notion-archief/archiveer.mjs:1-12` en `migraties/1211-notion-archief.sql:1-43`.
