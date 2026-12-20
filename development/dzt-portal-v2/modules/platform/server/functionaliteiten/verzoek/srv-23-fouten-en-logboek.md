# SRV-23 Fouten vertalen en het logboek

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fout in een route wordt een antwoord met een code en een korte tekst. Onverwachte fouten komen in het log zonder inhoud.
- **Stand in v1:** aan.
- **Wie:** geldt voor elk verzoek.
- **Schermen:** geen scherm; de schermen tonen de tekst uit `fout`.
- **Routes, functie of taak:** het `catch`-blok van de afhandeling (`server.mjs:1646-1661`); `Fout` en `eis` (`hulp.mjs:4-5`).
- **Regels:**
  - Een `Fout` wordt zijn eigen code met `{ fout, ...extra }` (`server.mjs:1647`).
  - Fouten van PostgreSQL op code: `23505` wordt 409 `bestaat al` (met een eigen tekst voor de beperking `factuur_regel_uur_eenmaal`); `23503` wordt 400; `22003`, `22021`, `22P02` en `22P05` worden 400; `55P03` wordt 409; `23514` wordt 409 met `dit ligt vast en kan niet meer veranderen` als de melding op een vaste lijst woorden past en anders `ongeldige waarde` (`server.mjs:1648-1653`).
  - Al het andere wordt 500 `serverfout` (`server.mjs:1660`).
  - De logregel bij een 500: tijd, methode, het pad zonder zoekdeel waarin een reeks van twintig of meer tekens met een cijfer wordt gemaskeerd, de code of soort van de fout, en de eerste eigen regel uit de stack. De melding gaat alleen mee bij PostgreSQL-klasse 42, een `TypeError` of een `ReferenceError`, tot 300 tekens (`server.mjs:1654-1659`).
  - Het log is `console.error` en `console.log`; `server.mjs` schrijft zelf geen logbestand.
- **Gegevens:** geen.
- **Toets:** verspreid in `toets.mjs` (bijvoorbeeld `toets.mjs:269-270` voor 400 bij een datum of id buiten het bereik).
- **Zekerheid:** `[gecontroleerd]`. Waar de uitvoer van het proces terechtkomt (map `logs/` in `.gitignore:9`) is niet in de bronnen van deze module te zien `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `catch` van de afhandeling | `server.mjs:1646` |
| `Fout`, `eis` | `hulp.mjs:4`, `hulp.mjs:5` |
| `unhandledRejection` | `server.mjs:1712` |
