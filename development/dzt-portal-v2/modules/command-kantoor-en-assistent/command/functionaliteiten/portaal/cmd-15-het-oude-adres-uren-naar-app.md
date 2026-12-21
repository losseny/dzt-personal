# CMD-15 Het oude adres uren. naar app.

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op `uren.dztechnologies.dev` toont de netbalk "DZT Uren heet nu DZT Command" met een knop naar app., zodra er niets meer wacht.
- **Stand in v1:** aan in de pagina. Op de server laat de host `uren.` alleen de paden van de Uren-app door (`server.mjs:1334-1336`);
  of Command op dat adres nog opent, is daardoor `[onbekend]` (zie [open vragen](../../open-vragen.md)).
- **Wie:** iedereen op dat adres.
- **Schermen:** de netbalk ([CMD-25](../server-en-offline/cmd-25-de-netbalk-en-opnieuw-aanmelden.md)).
- **Routes, functie of taak:** `toonNet` (`app.js:6429-6431`).
- **Regels:** alleen met verbinding en een lege wachtrij, zodat offline werk eerst wordt verstuurd (`app.js:6429-6430`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de pagina; `[onbekend]` of de pagina op dat adres nog wordt geserveerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Melding op het oude adres | `app.js:6429-6431` |
| Slot op de host `uren.` | `server.mjs:1334-1336` |
