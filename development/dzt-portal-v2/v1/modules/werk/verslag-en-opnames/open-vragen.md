# Verslag en opnames: open vragen

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Is Wispr in productie gekoppeld en staan de vlaggen `wispr` en `verslag` aan? Hoeveel meetings staan op `fout` of wachten op een klant?
2. Draait de laptopapp DZT Stem op een laptop en is de Cloudflare Access-regel voor `api/stemnotitie` gezet? Het bewijs van 29 oktober 2026 noemt dat als nog niet bewezen (`stemnotitie/fase0-bewijs.md:19-20`).
3. Is de iPhone-opdracht Idee ingericht en staan het Whisper-model en de Drive-koppeling op de server (`scripts/idee.mjs:49-50`)?
4. Is `node verslag/webversie.mjs --schrijf` gedraaid? Voor hoeveel verslagen bleef het bij de PDF?
5. Is het de bedoeling dat zowel het verslag als het dossier projecttaken maken uit dezelfde stappen, met andere regels (zie [knelpunten](knelpunten.md) punt 1)?
6. Moet een andere medewerker dan de eigenaar Wispr, stemnotities of de idee-recorder kunnen gebruiken (zie knelpunt 2)?

## Buiten de code

7. De werking van de MCP-server van Wispr (welke meetings `search_meetings` geeft, hoe lang een token geldt) `[onbekend]`.
8. Het bouwdocument van de stemnotities en `plannen/va-broekzak-bouwplan.md` staan buiten de repo en zijn niet gelezen.

## Niet onderzocht

9. `projectUitTitel` (`uren.mjs:217`): hoe het project uit de titel komt.
10. `maakConcepten` en `bewaar` in `mail/concepten.mjs`: wat het voorstel in DZT Mail precies doet.
11. `drive.mjs`: de rechten en de plek van de map `Ingesproken`.
12. Hoe de klantkaart en My DZT het verslag tonen, bewerken en weghalen (modules `klanten` en `klantportaal`).
13. De toetsbestanden regel voor regel.
