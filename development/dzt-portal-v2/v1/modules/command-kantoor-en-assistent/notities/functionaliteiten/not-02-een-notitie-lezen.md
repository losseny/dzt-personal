# NOT-02 Een notitie lezen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker opent één notitie met de volledige tekst en alles wat erbij hoort: eerdere versies, vragen, todo's uit de AI-check, de regels die de notitie in het klantdossier zette, mailvoorstellen en de stand van een ingesproken notitie.
- **Stand in v1:** aan; geen vlag in de route (`notities.mjs:107-125`).
- **Wie:** `notitie.schrijven`; de notitie moet zichtbaar zijn volgens `ZICHTBAAR`, anders 404 (`notities.mjs:108-110`). De gemaskeerde geheimen van een ingesproken notitie krijgt alleen de maker zelf en nooit het agent-account (`notities.mjs:122-123`).
- **Schermen:** Command `#notitie/<id>` (`toonNotitie`, `app.js:2124-2281`); portaal `/#notitie/<id>` (`notitieScherm`, `portaal/portaal.js:2237-2327`); het venster op de klantkaart (`notitieVenster`, `app.js:497-520`, zie [NOT-16](not-16-notities-op-de-klantkaart-en-het-notitievenster.md)). In Command staan onder de tekst de kaarten Dossier, Vragen, Todo's, Mails en Eerdere versies (`app.js:2265-2278`); de kaart Dossier alleen voor de eigenaar en niet bij een privé-notitie (`app.js:2274`).
- **Routes, functie of taak:** `GET /api/notities/:id` (`notities.mjs:107-125`).
- **Regels:** een verwijderde notitie geeft 404 (`notities.mjs:109`). Versies: de laatste 50, met titel, de eerste 240 tekens, wie en wanneer (`notities.mjs:111-112`). Vragen zonder `weg_op` (`notities.mjs:67-68`). Todo's behalve die met stand `nee` (`notities.mjs:69-70`). Dossierregels met `bron_notitie_id` gelijk aan de notitie (`notities.mjs:115-116`). De stand van een mailvoorstel wordt afgeleid uit het concept in `mail_drafts`: `discarded` is `weg`, `in_gmail` is `concept` (`notities.mjs:117-120`). Bij een ingesproken notitie de stand, de schade, de score en een klantvoorstel (`notities.mjs:122-123`). In Command staat de stand van de Notion-kopie bij de maker en de tijd (`app.js:2264`; zie [NOT-28](not-28-de-notion-kopie-van-notities.md)).
- **Gegevens:** leest `notitie`, `notitie_versie`, `notitie_vraag`, `notitie_todo`, `dossier_item`, `notitie_mail`, `mail_drafts`, `stem_notitie`, `klant`, `project`, `gebruiker`.
- **Toets:** `toets.mjs:2290`, `toets.mjs:2330`, `toets.mjs:2515`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/notities/:id'`, `vragenVan`, `todosVan` | `notities.mjs:107`, `notities.mjs:67`, `notities.mjs:69` |
| `toonNotitie`, `notitieScherm`, `stemKaart` | `app.js:2124`, `portaal/portaal.js:2237`, `app.js:2099` |
