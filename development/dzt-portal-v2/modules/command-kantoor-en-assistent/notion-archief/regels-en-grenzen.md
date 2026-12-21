# Notion-archief: regels en grenzen

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Alleen lezen in Notion.** De ronde vraagt alleen `POST /v1/search`, `GET /v1/blocks/<id>/children`, `GET /v1/comments` en
  `GET /v1/pages/<id>` (`notion-archief/archiveer.mjs:43`, `notion-archief/archiveer.mjs:78`, `notion-archief/archiveer.mjs:99`,
  `notion-archief/archiveer.mjs:136`; commentaar `notion-archief/archiveer.mjs:11`). `[gecontroleerd]`
- **Alleen de eigenaar.** De app-rol `dzt_uren` heeft geen recht op de tabellen (`migraties/1211-notion-archief.sql:39-43`); het script
  draait als eigenaar (`notion-archief/archiveer.mjs:157`). Zie NAR-10. `[gecontroleerd]`
- **In het log alleen aantallen.** Voortgang en eindoverzicht bevatten tellingen en groottes, geen titels of inhoud
  (`notion-archief/archiveer.mjs:109`, `notion-archief/archiveer.mjs:161-165`). De reden van een fout gaat naar de database, niet naar
  het log (`notion-archief/archiveer.mjs:146-148`). `[gecontroleerd]`
- **Herhaalbaar.** Elke schrijfopdracht is een `INSERT ... ON CONFLICT ... DO UPDATE` op het id of op (`archief_id`, `waar`)
  (`notion-archief/archiveer.mjs:114-116`, `notion-archief/archiveer.mjs:126-129`, `notion-archief/archiveer.mjs:139-140`,
  `notion-archief/archiveer.mjs:146-147`). Een ronde opnieuw draaien geeft geen dubbele rijen. `[gecontroleerd]`
- **Nooit weghalen.** De ronde verwijdert niets: een pagina die uit Notion verdwijnt of niet meer zichtbaar is voor de sleutel blijft
  in het archief, net als een bestand dat van een pagina is gehaald (`notion-archief/archiveer.mjs:95-152`, geen `DELETE`). Alleen de
  terugmigratie haalt alles weg (NAR-11). `[gecontroleerd]`
- **Geen transactie per pagina.** De rij van de pagina wordt eerst geschreven, daarna de bestanden één voor één, elk met een eigen
  opdracht (`notion-archief/archiveer.mjs:126-143`). `[gecontroleerd]`
- **Geen audit.** De module schrijft geen `audit_event` en gebruikt geen `muteer` (`notion-archief/archiveer.mjs:1-167`). `[gecontroleerd]`
- **Geen AI.** Het commentaar in `CLAUDE.md:2028` zegt "Een regel, geen AI"; de code roept geen model aan (`notion-archief/archiveer.mjs:1-167`).
  `[gecontroleerd]`
- **Privacy.** Het archief bevat volgens de migratie privézaken, HR en strategie (`migraties/1211-notion-archief.sql:4`)
  `[alleen documentatie]`. De code maakt geen onderscheid naar inhoud: alles wat de sleutel ziet, gaat erin
  (`notion-archief/archiveer.mjs:98-102`). `[gecontroleerd]`
