# MLK-36 Een actie op een werkitem

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één klik op een kaart van de werklijst. Doen: Akkoord (een todo), Naar team (een teamtodo), Pak op als keten, Niet nodig. Beantwoorden en Afspraak: Goed (het concept gaat in Gmail, niet versturen), Zelf doen, Geen antwoord nodig. Documenteren: Bewaar notitie, Niet nodig. Is daarna niets meer open, dan gaat het gesprek in DZT op Klaar.
- **Stand in v1:** aan (`mail/routes.mjs:669-679`). De todo maakt een worker in een andere module; die leest het beleid vlak ervoor (`mail/werklijst.mjs:554-556`). `[gecontroleerd]`.
- **Wie:** `editor` (`mail/werklijst.mjs:568`); Bewaar vraagt `notitie.schrijven` (`mail/werklijst.mjs:561`). Pak op als keten alleen voor de eigenaar (`mailweergave.js:428-429`, `mailweergave.js:450`).
- **Schermen:** de werklijst: vegen naar rechts of links en knoppen (`app.js:5478-5575`, `app.js:5628-5657`, `mailweergave.js:430-460`); het relatiebeeld (MLK-43).
- **Routes, functie of taak:** `POST /api/v1/werkitems/:id` met `{ actie, expectedVersion }` (`mail/routes.mjs:669-679`); `werkitemActie` (`mail/werklijst.mjs:558-620`); `klaarAlsAlles` (`mail/werklijst.mjs:462-470`). De actie `andere_tijden` is MLK-38.
- **Regels:** welke actie bij welke soort: `ACTIES`; de stand erna: `NAAR` (`mail/werklijst.mjs:452-454`). De versie moet die van het item zijn en het item moet open zijn, anders 409 (`mail/werklijst.mjs:574-575`). Akkoord of Naar team gebruikt een bestaande todo van dit gesprek, of plant er een in `mail_actie` met domein uit `TODO_DOMEIN`; Naar team krijgt als deadline de volgende maandag (`mail/werklijst.mjs:577-589`, `mail/werklijst.mjs:455`). Goed vraagt een vers concept van de gebruiker, anders 409 `no_draft` en zet het daarna buiten de transactie in Gmail (`mail/werklijst.mjs:591-594`, `mail/werklijst.mjs:612-618`). Bewaar schrijft een notitie met titel, tekst en "Uit de mail van …" (`mail/werklijst.mjs:595-604`). Niet nodig op Doen stopt een todo die nog gepland staat (`mail/werklijst.mjs:605-607`). Het gesprek wordt mee vergrendeld (`mail/werklijst.mjs:563-570`). Is het laatste werkitem af en het gesprek echt Klaar, dan gaat ook de todo naar Done (via `naKlaar`) en vervallen Kantoor-voorstellen (`mail/routes.mjs:674-677`).
- **Gegevens:** schrijft `mail_werkitem`, `mail_actie`, `notitie`, `audit_event`, `mail_bak`, `operations`; leest `mail_drafts`, `mail_weging`.
- **Toets:** `mail/toets.mjs:1635`, `mail/toets.mjs:2088`.
- **Zekerheid:** `[gecontroleerd]`. `zetInGmail` staat in `mail/naar-gmail.mjs` (module mail-weging-en-concepten).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkitemActie`, `ACTIES`, `NAAR`, `TODO_DOMEIN`, `klaarAlsAlles` | `mail/werklijst.mjs:558`, `mail/werklijst.mjs:452`, `mail/werklijst.mjs:454`, `mail/werklijst.mjs:455`, `mail/werklijst.mjs:462` |
| `kaartActies`, `werkActie`, `maakVeeg` | `mailweergave.js:430`, `app.js:5478`, `app.js:5628` |
