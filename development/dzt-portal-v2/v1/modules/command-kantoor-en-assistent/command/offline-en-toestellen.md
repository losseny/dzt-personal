# Command: offline en toestellen

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Command heeft één mechanisme voor zichzelf en voor de schermen van andere modules die in `app.js` draaien. De Uren-app, Werk en de
portaalschil hebben elk hun eigen mechanisme (zie die modules).

- **Waar het geldt.** Op app.; op het portaal bewaart Command niets en registreert hij geen servicewerker (`app.js:109-110`,
  `app.js:5135`, `app.js:6466`).
- **Op het toestel.** Per gebruiker een IndexedDB `dzt-uren-<id>` met `cache`, `notities`, `wachtrij` en `mislukt` (`app.js:5105-5113`);
  verder de `localStorage`-sleutels in [gegevens](gegevens.md). Wat nooit op het toestel komt: `NIET_LOKAAL` ([CMD-21](functionaliteiten/server-en-offline/cmd-21-lokale-kopie-per-gebruiker.md)).
- **Wanneer offline.** `navigator.onLine === false`, een netwerkfout of time-out, of een foutpagina van Cloudflare bij een `GET`
  (`app.js:177`, `app.js:184`, `app.js:194`). Een omleiding of 401 is "aanmelden verlopen" (`app.js:186`).
- **Lezen.** Een `GET` uit de kopie van precies dat pad, als die niet ouder is dan 14 dagen; anders een melding (`app.js:5156-5168`).
  Notities uit de volledige kopie (`app.js:5256-5271`). Het startscherm tekent eerst uit een kopie tot 12 uur oud (`app.js:5149-5154`,
  `app.js:7630-7631`).
- **De wachtrij.** Uren, ritten, bonnen, notities met vragen en dossier, het klantdossier, Klaar en Bak in DZT Mail, drie acties op een
  werkitem (`app.js:5096-5098`, `app.js:5340`, `app.js:6344`). Wachtend: negatief id, `wachtend: true`, niet aan te klikken
  (`app.js:5186`, `CLAUDE.md:590`).
- **Versturen.** In volgorde, met de oorspronkelijke sleutel; bij online komen, bij terugkeer, elke 30 s, na de start (`app.js:6373-6460`).
- **Bij een botsing.** De server weigert (bijvoorbeeld een week die al is ingediend of een versie die niet meer klopt); het item gaat naar
  Niet verwerkt met de fout en blijft tot de gebruiker het weggooit (`app.js:5080-5086`, `app.js:6387`, `app.js:6434-6444`). Klaar op een
  mail gaat met de versie die je zag; kwam er nieuwe mail, dan weigert de server (`app.js:5336-5338`).
- **Wisselen van gebruiker.** Een andere gebruiker op hetzelfde toestel krijgt een eigen database; de start laadt opnieuw als de kopie van
  een ander is (`app.js:5113`, `app.js:6475`).
- **Uitloggen.** De database en de sleutels van de gebruiker gaan weg, na een vraag als er nog iets wacht (`app.js:306-315`).
- **De schil.** `sw.js` houdt de pagina en haar scripts in `dzt-schil-18`; netwerk eerst, de cache als terugval, `/api/` nooit
  ([CMD-27](functionaliteiten/server-en-offline/cmd-27-servicewerker-de-schil-zonder-verbinding.md)).
- **iPhone.** Synchroniseert alleen als de app open is; de kopie blijft alleen goed bewaard als de app op het beginscherm staat
  `[alleen documentatie]` (`CLAUDE.md:593`).
