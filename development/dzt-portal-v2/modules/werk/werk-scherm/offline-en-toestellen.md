# Werk-scherm: offline en toestellen

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Het mechanisme van offline werken voor Service en Projecten staat in deze module: `werk/offline.js` (`OFFLINE`), `werk/sw.js` en de api en
de schermen in `werk/scherm.js`. De functionaliteiten zijn WSC-15 tot en met WSC-24; hier het geheel.

**Drie lagen.**

1. *De schil* (`werk/sw.js`, WSC-24): de pagina en haar bestanden in de cache `dzt-werk-3`, netwerk eerst, de cache als terugval na 3000 ms of bij geen netwerk of een status 502 tot 530. Nooit `/api/`.
2. *De kopie* (IndexedDB `dzt-werk-offline`, WSC-15 tot en met WSC-17 en WSC-22): per project op een klik, Mijn werk alleen met `portaal.offline`; altijd `/api/ik` en `/api/lijsten` erbij. Ontdaan van geheimen, netwerkgegevens, bedragen en collega's. 14 dagen houdbaar, ververst bij elke start met verbinding.
3. *De wachtrij* (winkel `uit`, WSC-18 tot en met WSC-21 en WSC-23): vijf soorten wijzigingen, per account, op volgorde, met `idempotency-key`, `x-dzt-als` en `x-dzt-geschreven`.

**Wat er gebeurt zonder verbinding.**

- Een GET met kopie toont de kopie; zonder kopie "Offline: dit staat niet op dit toestel" en de schil toont welke projecten er wel staan (`werk/offline.js:269`, `werk/scherm.js:5014-5019`).
- Een wijziging van een van de vijf soorten wacht en is meteen zichtbaar in de kopie (`werk/offline.js:283-312`). Al het andere geeft "Offline: kan alleen met verbinding" (`werk/scherm.js:77`, `werk/scherm.js:90`). Projecten weigert ook zelf het toepassen en bewerken van een notitie zonder verbinding (module Projecten).
- Een time-out bij slecht bereik: een GET met kopie wacht hooguit 8000 ms (`werk/scherm.js:81`); een wijziging die mag wachten, gaat de rij in (`werk/scherm.js:89`).

**Wat er gebeurt als de verbinding terugkomt.** Bij het `online`-event en bij elke start: eerst de wachtrij versturen, dan verversen (`werk/offline.js:190-197`). Versturen alleen als de server zegt dat hetzelfde account is aangemeld (`werk/offline.js:370-373`).

**Bij een botsing.**

- Documentatie: per veld opnieuw toepassen of de keuze Mijn versie of Hun versie (WSC-20, `werk/offline.js:65-74`).
- Een ander account: niets versturen; de balk vraagt te herladen (`werk/offline.js:372-373`, `werk/scherm.js:114`).
- Een notitie of meeting die geweigerd wordt (bijvoorbeeld de grens van 50 notities per dag uit de module Projecten): een 4xx wordt mislukt met de reden; een 429 blijft wachten tot de tiende keer (`werk/offline.js:79`, `werk/offline.js:126-129`, `werk/toets-offline.mjs:151`).
- Een regel weghalen stuurt `foto_tot` mee; zijn er daarna foto's bijgekomen, dan weigert de server (`werk/toets-offline.mjs:182`; CLAUDE.md "Werk offline: de wachtrij hersteld") `[alleen documentatie]` voor het antwoord van de server.

**Andere mechanismen in hetzelfde portaal.** De Uren-app heeft een eigen kopie en wachtrij in `localStorage` (`urenapp/offline.js`, module Uren); Home, Learning en de kennisbank gebruiken `dztOffline` in `localStorage` en de Cache-opslag (`dzt-schil.js:234`, module schil); Command heeft een eigen opslag in `app.js` (module command). `dztOffline.wachtrijen` laadt `/werk-offline.js` ook vanuit een andere module (`dzt-schil.js:414`).

**Niet getest volgens de documentatie:** een echte telefoon en twee tabbladen tegelijk (`CLAUDE.md:2251`, `CLAUDE.md:2334`) `[alleen documentatie]`.
