# Werk-scherm: verschillen tussen documentatie en code

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `werk/scherm.js:274`: de `<title>` en het manifest zeggen nog DZT Support | De `<title>` is "DZT Service" (`werk/werk.html:5`) en wordt bij de start "DZT <naam>" (`werk/scherm.js:5037`). Het manifest en de naam op een iPhone zeggen wel "DZT Support" (`werk/werk.webmanifest:2-3`, `werk/werk.html:4`) |
| Commentaar `werk/scherm.js:1-5`: de schil heeft Mijn werk, Open, Zoeken en het ticketdetail met uren en timer | De schil heeft elf menuknoppen en daarnaast documentatie, Bespreken, de overdracht, Gedeeld, Beveiliging en Wacht op verbinding (`werk/scherm.js:4949`, `werk/scherm.js:4992-4995`) |
| Commentaar `werk/werk.html:9`: de schil voor `projecten.` en `service.` | Dezelfde pagina staat ook onder `/werk` op `app.` en het portaal (`server.mjs:1220`, `werk/toets.mjs:967-970`) |
| `docs/werk-fase1-dennie.md:5-8`: Linear blijft de schrijver; Werk zet nooit een status | Met `werk.schrijver` aan schrijft het portaal; Hulp toont dan Sluiten, Aanpassen en + Ticket (`werk/scherm.js:4791-4794`); het document is van 29 oktober 2026 en beschrijft fase 1 |
| `werk/scherm.js:5052` noemt `support.` als adres met scope `/` | Het adres heet sinds 30 oktober 2026 `service.`; `support.` staat niet in `WERK_HOSTS` (`server.mjs:247-249`) |
| Knop Offline beschikbaar: "ook zonder verbinding te zien en te bewerken" (`werk/scherm.js:135`) | Zonder verbinding kunnen alleen vijf soorten wijzigingen wachten; taken, fases, het log en opmerkingen vragen verbinding (`werk/offline.js:29-36`) |

Niet als verschil gevonden in de gelezen secties: de wachtrij (fase 1), de termijn van 14 dagen, Mijn werk op het toestel, het ontdoen van IP's en kabels en de servicewerker komen overeen met `CLAUDE.md:2216-2403`.
