# MLK-19 Klaar en Heropen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Klaar haalt een gesprek uit de bakken tot en met de versie die de gebruiker zag; een later antwoord opent het weer. Heropen zet het terug. Na Klaar volgen drie dingen die de klik niet breken: archiveren in Gmail (MLK-20), de todo's op dit gesprek op Done (alleen de eigenaar, vlag `mail.klaar_todo`) en het laten vervallen van Kantoor-voorstellen.
- **Stand in v1:** aan voor Klaar in DZT (`mail/routes.mjs:744-751`). De todo's op Done achter de flag `mail.klaar_todo` (false, `migraties/303-mail-sync.sql:5`; `server.mjs:462-465`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft (`mail/bakken.mjs:13-21`); op het portaal staat deze route in `PORTAAL_PAD` (`server.mjs:267`).
- **Schermen:** Command: knop Klaar of Heropen in de lijst en het gesprek (`app.js:3392-3406`, `app.js:3423`); het losse venster, Klaar met Ongedaan (`mailclient/scherm.js:187-194`). Offline in de wachtrij (MLK-45).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/done` met `{ done, expectedContentVersion }` (`mail/routes.mjs:744-751`); `maakBakken().klaar` (`mail/bakken.mjs:60-80`); `naKlaar` (`server.mjs:462-465`); `vervalKantoor` (`mail/routes.mjs:151`).
- **Regels:** bij Klaar is `expectedContentVersion` verplicht en ligt tussen 1 en de huidige versie, anders 400 of 409 (`mail/bakken.mjs:65`, `mail/bakken.mjs:68`). `klaar_versie` wordt de versie die de gebruiker zag; `done` in het antwoord is alleen waar als dat de huidige versie is (`mail/bakken.mjs:69`, `mail/bakken.mjs:77`). Zonder rij en zonder regel krijgt het gesprek bak Todo met bron `ai` (`mail/bakken.mjs:72-76`). Een fout bij archiveren of de todo breekt Klaar niet; alleen de code gaat in het log (`mail/routes.mjs:745-749`). De todo's gaan alleen naar Done als het gesprek echt op Klaar staat (`mail/routes.mjs:748-749`). Kantoor-voorstellen vervallen dynamisch geladen, nooit met een fout voor Klaar (`mail/routes.mjs:149-151`, `mail/routes.mjs:750`).
- **Gegevens:** schrijft `mail_bak`, `operations`; via MLK-20 `mail_archief_ops`.
- **Toets:** `mail/toets.mjs:565` (bakken en Klaar).
- **Zekerheid:** `[gecontroleerd]`. `sluitTodos` en `vervalZaak` staan in niet gelezen bestanden.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /threads/:id/done'`, `klaar`, `naKlaar`, `vervalKantoor` | `mail/routes.mjs:744`, `mail/bakken.mjs:60`, `server.mjs:462`, `mail/routes.mjs:151` |
