# WSC-10 Delen naar DZT vanaf Android

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie de app op Android heeft geïnstalleerd, kan vanuit het deelmenu een bericht naar DZT sturen. De schil ontvangt titel, tekst en link uit het adres, maakt er één tekst van en zet die in Gedeeld uit WhatsApp; zonder verbinding gaat het in de wachtrij.
- **Stand in v1:** aan; de route bestaat alleen voor de eigenaar (`werk/scherm.js:4970-4971`, `werk/scherm.js:4982`). `[gecontroleerd]` voor het scherm.
- **Wie:** de eigenaar; een ander krijgt de melding dat Delen naar DZT alleen voor de eigenaar is en gaat naar Mijn werk (`werk/scherm.js:4982`, de tekst noemt een naam, niet overgenomen).
- **Schermen:** geen eigen scherm; na bewaren `#gedeeld` (`werk/scherm.js:4981`).
- **Routes, functie of taak:** `share_target` in het manifest opent `/werk?title=…&text=…&url=…` (`werk/werk.webmanifest:16-20`); op `service.` en `projecten.` is de actie `/` (`server.mjs:1599-1601`). `POST /api/gedeeld` (`werk/scherm.js:4981`); `gedeeldeTekst` en `ontvangDelen` (`werk/scherm.js:4972-4983`).
- **Regels:**
  - Titel, tekst en link worden ontdubbeld: een deel dat al in een ander deel staat, valt weg; de tekst wordt afgekapt op 10000 tekens (`werk/scherm.js:4974-4975`).
  - `?text=` gaat pas uit de adresbalk na bewaren of na het zetten in de wachtrij; lukt het niet, dan blijft het staan voor een herlaad (`werk/scherm.js:4980-4982`).
  - Zonder verbinding en zonder antwoord op `/api/ik` gebruikt de schil het laatst bekende account van het toestel; is er geen, dan blijft het bericht in het adres met de melding om de app met verbinding te openen (`werk/scherm.js:5044-5047`).
  - `POST /api/gedeeld` is een van de vijf soorten die mogen wachten (`werk/offline.js:34`); de melding is dan "Gedeeld; gaat mee zodra er verbinding is" (`werk/scherm.js:4981`).
- **Gegevens:** IndexedDB `uit` als het wacht; de tabel achter `/api/gedeeld` hoort bij de module gedeeld-uit-whatsapp.
- **Toets:** `werk/toets-offline.mjs:133-135`; `werk/toets-offline.mjs:196-197` (het manifest).
- **Zekerheid:** `[gecontroleerd]`; het gedrag van `POST /api/gedeeld` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gedeeldeTekst`, `ontvangDelen` | `werk/scherm.js:4972`, `werk/scherm.js:4977` |
| `share_target` | `werk/werk.webmanifest:16`, `server.mjs:1601` |
