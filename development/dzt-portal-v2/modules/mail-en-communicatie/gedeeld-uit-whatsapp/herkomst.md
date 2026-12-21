# Gedeeld uit WhatsApp: herkomst

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|
| 10 november 2026 | Dennie | gezegd | "Er komen veel vragen en dingen binnen op mijn whatsapp ... dingen kunnen voorstellen om een ticket voor te maken zou relaxed zijn." | `migraties/1152-deel.sql:1-2` |
| 10 november 2026 | `[onbekend]` | besluit | Delen vanaf de iPhone met de opdracht "Naar DZT"; het model maakt een voorstel; alleen een klik maakt het ticket; geen koppeling met WhatsApp | `migraties/1152-deel.sql:2-3`, `deel/kern.mjs:1-3`, `docs/deel-iphone.md:3-4` |
| 10 november 2026 | `[onbekend]` | regel | Een sleutel per toestel, los van `idee_toestel`, `locatie_toestel` en de stemnotitie: "elk geheim doet één ding"; in de database alleen de SHA-256 | `migraties/1152-deel.sql:4` |
| 10 november 2026 | `[onbekend]` | regel | De route staat vóór de identiteit, zoals de idee-recorder: een service token is geen persoon | `deel/routes.mjs:5-7`, `server.mjs:1459-1460` |
| 10 november 2026 | niet genoemd (review) | waarneming | Het scherm tekent niet opnieuw terwijl er in een veld wordt getypt | `werk/scherm.js:948` |
| 11 november 2026 | `[onbekend]` | besluit | Ook vanaf Android, zonder opdracht of sleutel: het deelmenu opent de Werk-app (`share_target`), met de eigen aanmelding | `deel/routes.mjs:10-11`, `deel/routes.mjs:96-97`, `werk/scherm.js:4970-4971` |
| 11 november 2026 | `[onbekend]` | besluit | Delen zonder verbinding: met het laatst bekende account in de wachtrij | `werk/scherm.js:5044` |
| 11 november 2026 | `[onbekend]` | regel | Het manifest van Werk per adres: op `service.` en `projecten.` is `/` de app, ook voor Delen | `server.mjs:1597-1598` |
| 17 november 2026 | `[onbekend]` | regel | De tijd van schrijven uit de wachtrij van het toestel (offline fase 1) gaat mee in `gemaakt` | `deel/routes.mjs:101`, `server.mjs:1121-1122` |
| 20 december 2026 | `[onbekend]` | besluit | Wekken in plaats van peilen: de route wekt de ronde, een ronde die iets deed wekt zichzelf; de vaste tik wordt een vangnet van 2 minuten (was 15 s) | `CLAUDE.md:1045-1048` (Achtergrondtaken en opruimen), `server.mjs:2307` |
| `[onbekend]` | Dennie | waarneming | Hij installeert de Werk-app op het portaal of op `app./werk` | `deel/toets.mjs:192` |
