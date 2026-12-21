# VND-46 De ochtendronde van meetingvoorbereidingen

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk kwartier tussen 06:00 en 17:00 maakt de server per zakelijke meeting van vandaag met een klant één voorbereidingsnotitie: de afspraak, wat er bij de klant loopt en open vragen uit eerdere notities. Een model leest het dossier (mail en notities) en zet doel, stand, open puzzelstukjes, verwachtingen, risico's en vragen erin; het kiest ook documenten die mee moeten.
- **Stand in v1:** aan; de taak `meeting-voorbereiding`, soort AI, elke `15 * 60e3` ms (`server.mjs:2316-2322`, [inventaris/achtergrondtaken.md](../../../../../inventaris/achtergrondtaken.md), regel 72). Faalt het model, dan de eenvoudige notitie (`dag/routes.mjs:610-612`, `dag/routes.mjs:645-647`).
- **Wie:** alleen de eigenaar; de taak draait als de eigenaar (`dag/routes.mjs:615`, `server.mjs:1686-1690`).
- **Schermen:** geen; de notitie staat bij de notities (module notities) en op Home via [VND-48](vnd-48-voorbereid-met-documenten.md).
- **Routes, functie of taak:** `POST /api/meetingvoorbereiding` (`dag/routes.mjs:614`), aangeroepen door `server.voorbereiding` (`server.mjs:1686`); `meetingsMetKlant` (`dag/routes.mjs:590-602`); in `voorbereiding.mjs`: `mailDossier` (`voorbereiding.mjs:39`), `notitieDossier` (`voorbereiding.mjs:62`), `voorbereidPrompt` (`voorbereiding.mjs:75`), `keurVoorbereiding` (`voorbereiding.mjs:112`), `voorbereidTekst` (`voorbereiding.mjs:129`), `documentKandidaten` (`voorbereiding.mjs:149`).
- **Regels:**
  - Alleen wat `zakelijkVoorChief` doorlaat, soort afspraak of training (`dag/routes.mjs:593`).
  - Per meeting één notitie met een vaste uuid (`voorbereidingUuid`); bestaat hij, dan niets (`dag/routes.mjs:600-601`, `dag/routes.mjs:633`).
  - Open vragen: hooguit 8 onbeantwoorde vragen uit niet-privé notities van de klant (`dag/routes.mjs:635-636`).
  - Het maildossier: zakelijke gesprekken met het domein van de klant, standaard vier jaar, hooguit 15 gesprekken; nooit privé (`voorbereiding.mjs:6-9`, `voorbereiding.mjs:35-39`).
  - Het model kiest documenten alleen uit de lijst van de code (rapporten, offertes met PDF, Klaargezet) (`voorbereiding.mjs:144-149`, `dag/routes.mjs:642-643`, `dag/routes.mjs:651-656`).
  - De vragen gaan als bron `voorbereiding` onder de notitie (`dag/routes.mjs:48-50`, `dag/routes.mjs:649-650`).
  - De eerste fout komt in het antwoord als `fout`, zodat Achtergrond hem ziet (`dag/routes.mjs:617`, `server.mjs:2322`).
- **Gegevens:** schrijft `notitie` (via `POST /api/notities`), `notitie_vraag`, `meeting_klaar`; leest `notitie`, `notitie_vraag`, `project`, mail.
- **Toets:** `[onbekend]`; geen blokkop gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/meetingvoorbereiding`, `meetingsMetKlant`, `VRAGEN_SQL` | `dag/routes.mjs:614`, `dag/routes.mjs:590`, `dag/routes.mjs:49` |
| De taak `meeting-voorbereiding` | `server.mjs:2316-2322` |
| `voorbereiding.mjs` | `voorbereiding.mjs:24-168` |
