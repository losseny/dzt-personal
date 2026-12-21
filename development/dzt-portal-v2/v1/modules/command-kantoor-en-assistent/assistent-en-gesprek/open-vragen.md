# Assistent en gesprek: open vragen

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat alleen een mens kan beantwoorden

1. Draait de koppeling op afstand (`mcp-http.mjs`) op het meetpunt (als dienst of met de hand) en staat het agent-account op actief? De code zegt "niet als dienst ingericht" (`mcp-http.mjs:4`).
2. Horen `klant_lezen`, `klant_feiten`, `klant_bijwerken`, `contact_opslaan` en `ketenstappen_lezen` op afstand te werken, of horen ze daar niet geregistreerd te zijn (knelpunt 1)?
3. Wat is de stand van `vraagdzt` in productie (`uit`, `eigenaar` of `team`) en welke zaairegels staan aan?
4. Wie staat in `ASSISTANT_ALLOWED_EMAILS` in productie? En wordt de app van DZT OS nog gebruikt?
5. Is de demomodus van de gesprekken in de assistent-API bedoeld om te blijven, nu de briefing echte gegevens leest?
6. Wie besloot op 27 oktober 2026 dat de agenda in de briefing ook privé-afspraken toont voor de eigenaar (`assistent/briefing.mjs:4`)?
7. Is er een scherm gepland voor `GET /api/vraagdztregels` en voor terug in de schaduw zetten?
8. Mag de oudere Vraag DZT (`kantoor/vraag.mjs`) weg, of is hij nog ergens in gebruik?
9. Wordt het beheerscript `npm run vraag` (`scripts/vraag.mjs`, ASS-49) nog gebruikt nu `vraag_team` sinds migratie 1344 uit staat? En wat is de stand van `vraag_team` in productie?

## Buiten de code

- Of `mcp.mjs` bij Claude Code is aangemeld en welke versie van de SDK draait (`mcp-http.mjs:3` noemt 1.32.1).
- De instellingen in Cloudflare Access voor de assistent-API en de koppeling op afstand (sessieduur, Managed OAuth), zie `docs/dzt-os-api-status.md:35-43`.

## Niet onderzocht

- `access.mjs` (de JWT-keuring), `privacyfilter.mjs`, `zoek/zoek.mjs` buiten de rechten, `werk/support.mjs`, `vandaag/dashboard.mjs`, `klanten/feiten.mjs`, `learning/kennis.mjs` buiten de regels 16, 169, 209 en 233: alleen als koppeling genoemd.
- De routes die de tools aanroepen (uren, offertes, klanten, mail, todo, orders, notities, privé, HR, chat): die horen bij hun eigen modules.
- De plannen in `plannen/` waar de code naar verwijst; ze staan buiten de repo.
- `docs/mega-prompt-vm.md` en `docs/FRONTEND_BACKEND_CONTRACT.md` noemen deze module; alleen op de naam gezocht, niet gelezen.
- Of de databaserol van de eigenaar (`dzt_uren_eigenaar`) de rijbeveiliging van de tabel `vraag` omzeilt (`migraties/1016-vraag.sql:15-16`); van belang voor wat `npm run vraag -- lijst` toont.
- `assistent/demo-fixtures.json` is alleen op de rollen, trefwoorden en klassen van de voorstellen gelezen.
