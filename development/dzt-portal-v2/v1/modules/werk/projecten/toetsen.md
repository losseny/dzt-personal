# Projecten: toetsen

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

"In de keten" betekent: het bestand staat in `toets:keten` (`package.json:18`).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `werk/toets-nieuwproject.mjs` | ja; los `npm run toets:nieuwproject` (`package.json:180`) | Nieuw project: kandidaten, rechten, klant of nieuwe klant, leider, vier urentaken, op het bord, audit, dubbele naam en `toch`; samenvoegen van projecten (rechten, verhuizen, archiveren, Harvest, andere klant) (`werk/toets-nieuwproject.mjs:35-86`); ook klanten samenvoegen (`:94-101`, module Klanten) |
| `werk/toets-projectauto.mjs` | ja; los `npm run toets:projectauto` (`package.json:181`) | De ronde uit de agenda in de database: schaduw, aan, de projectpagina, het bord, Projecten die aandacht vragen per rol, Ongedaan, met de hand, Nee en kiezen, uit (`werk/toets-projectauto.mjs:30-122`) |
| `werk/projectauto.mjs toets` | ja | De zelftoets van de pure regels: welk item, welk project, welke uitvoerder, de ronde, de standregel, de vorm, Care Plus (`werk/projectauto.mjs:474-597`) |
| `werk/meetingrapport.mjs` | ja | Blokken uit de meetingtekst; de klantversie zonder notities; escapen (`werk/meetingrapport.mjs:82-96`) |
| `werk/toets.mjs` | ja | Projecten P2 (`:443`), P3 (`:528`), projectsoort en Vul aan met AI (`:563`), escaleren (`:672`), wacht op taken en vanzelf verder (`:741-780`), `voorOverzicht` (`:897-902`), slepen en ongedaan (`:1054`, `:1062`), projecttaken met Notion (`:986`), de import uit Linear (`:988`, `:1411`); de pure regels bovenaan (`:46-101`) |
| `werk/toets-template.mjs` | ja | Projecttemplates en Vul aan met AI uit mails (`werk/toets-template.mjs:1`) |
| `werk/toets-partner.mjs` | ja | De rol partner: alleen zijn projecten, taken, opmerkingen, notities en meetings (`werk/toets-partner.mjs:1-2`, `:131`, `:165-171`) |
| `werk/toets-projectdoc.mjs` | ja | Projectnotities, verwerken, bewerken, opnieuw (`:397-421`, `:493`, `:513-514`); meetings en afspraken (`:461-483`); het meetingverslag (`:496-500`) |
| `werk/toets-offline.mjs` | ja | Notities en meetings in de wachtrij (`:16-17`) |
| `werk/toets-klantoverzicht.mjs` | ja | Overzicht voor de klant (`klantOverzicht`) |
| `klantportaal/toets.mjs` | ja | Een PDF delen, zicht en weghalen (`klantportaal/toets.mjs:501-524`) |
| `documenten/toets.mjs` | ja | Het projectlog via de route (`documenten/toets.mjs:95-99`) |
| `oplevering/toets.mjs` | ja | Meerwerk in het log en het vinkje voor het rapport (`oplevering/toets.mjs:160-167`) |
| `urenmcp/toets.mjs` | ja | Project lezen, bijwerken en het projectlog via Claude (`urenmcp/toets.mjs:541`) |
| `sectie/toets.mjs`, `portaal/toets.mjs` | ja | `GET /api/projectaandacht` als bron (`sectie/toets.mjs:17`, `portaal/toets.mjs:511`) |

**Verplaatst (21 december 2026):** de toetsen van `werk/engineering.mjs` in `werk/toets-projectdoc.mjs` (`:137`, `:200`, `:228`) staan bij [Project-documenten](../project-documenten/toetsen.md); `werk/toets-service.mjs` voor Vraag update (`:216`) en de overdracht met een testklok (`:264`) en `GET /api/werkupdates` in `werk/toets-offline.mjs` (`:24`) staan bij [Service](../service/toetsen.md).

De toetsbestanden zijn alleen op hun koppen en de regels met deze routes gelezen; wat een blok precies beweert is `[onbekend]`.

**Wat de toetsen niet dekken, voor zover te zien:** de schermen in een browser (`werk/scherm.js`); `DELETE /api/projectfases/:id` door de eigenaar; `GET /api/projectstappen?sleutel=`; `GET /api/projectstappen/:id/kennis`; `GET /api/projectstappen/:id/uren` binnen deze module (Uren toetst de koppeling); `POST /api/projectlog/:id/ongedaan` binnen deze module; de filters op de projectpagina; de achtergrondtaken zelf (de rondes worden als functie getoetst).
