# KTM-26 Vaste werkwoorden bij Chief

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bericht aan Chief dat helemaal één vast werkwoord is (klaar, naar een collega, herinner, herinner me op een dag, laat of later, plan in, zoek uit, ja, nee, aanpassen) krijgt zonder model een voorstel met Ja, Nee en Aanpassen, of een vaste zin. Het voorstel gaat over een rij van Open: de rij die is aangetikt, die bij naam wordt genoemd, of de rij die de eigenaar het laatst noemde.
- **Stand in v1:** aan als `server.mjs` `openRij` meegeeft (`kantoor/routes.mjs:640`, `server.mjs:604`). `[gecontroleerd]`
- **Wie:** de eigenaar, alleen bij Chief, niet bij Zoek uit of Aanpassen (`kantoor/routes.mjs:639-641`).
- **Schermen:** het gesprek met Chief en de ballon op Open (module Vandaag en dag).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'chef', tekst, rij?, over?}`; `werkwoord` (`kantoor/routes.mjs:187-241`); `herken` (`kantoor/werkwoord.mjs:52-70`); `kies` (`kantoor/werkwoord.mjs:137-210`); `dagVan` (`kantoor/werkwoord.mjs:81-106`); `noemt` (`kantoor/werkwoord.mjs:110-113`).
- **Regels:** nooit bij meer dan 80 tekens, een vraagteken of een ontkenning (`kantoor/werkwoord.mjs:53-58`). De rij komt uit de eigen lijst van de server, nooit uit het verzoek (`kantoor/routes.mjs:180-186`). Een naam mag op hooguit drie rijen passen en moet na de privétoets precies één treffer geven (`kantoor/routes.mjs:218-225`). De laatst genoemde rij: alleen uit het eigen bericht van de eigenaar, hooguit 15 minuten oud en nooit voor klaar (`kantoor/routes.mjs:174-177`, `kantoor/routes.mjs:226`). Een getypt ja of nee geldt alleen voor het nieuwste open voorstel van Chief van de laatste 15 minuten, als er geen vraag aan Chief in de wachtrij staat; anders "Waarop?" (`kantoor/routes.mjs:196-211`). Privé, reis, ritten en weken worden nooit de zaak (`kantoor/routes.mjs:55-60`). Bij een ticket: herinner, naar en laat zijn de knoppen van de rij; nooit Done of Canceled (`kantoor/werkwoord.mjs:139-153`). Bij een zaak: klaar alleen op een rij die de code koos (`kantoor/werkwoord.mjs:158-165`); naar een ticketcollega wordt Doorzetten, naar een van drie vaste mailontvangers een taakmail (`MAILTEAM`, namen niet overgenomen, `kantoor/werkwoord.mjs:25`, `kantoor/werkwoord.mjs:166-188`); privé en reizen gaan nooit naar het team (`kantoor/werkwoord.mjs:169`). Plan in leest eerst een vrij moment uit DZT Mail (`kantoor/routes.mjs:229-234`). Herinner me: een werkdag na vandaag, hooguit een jaar vooruit; later of zonder dag is de eerstvolgende maandag (`kantoor/werkwoord.mjs:77-106`). Het voorstel gaat door `keurAntwoord` met `kies` (`kantoor/routes.mjs:238`, `kantoor/kern.mjs:654-657`). In het log alleen codes (`kantoor/routes.mjs:189`).
- **Gegevens:** schrijft `kantoor_bericht`; leest `kantoor_bericht`, `kantoor_open`, `instelling` (mailteam), `gebruiker`.
- **Toets:** `kantoor/toets-werkwoord.mjs:25-180` (puur), `kantoor/toets-werkwoord.mjs:182` (de route); `kantoor/toets.mjs:1821`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkwoord`, `herken`, `VORMEN`, `kies`, `dagVan`, `noemt`, `planZaak`, `vorigeRij`, `zaakVanRij`, `KIES_SOORTEN` | `kantoor/routes.mjs:187`, `kantoor/werkwoord.mjs:52`, `kantoor/werkwoord.mjs:35`, `kantoor/werkwoord.mjs:137`, `kantoor/werkwoord.mjs:81`, `kantoor/werkwoord.mjs:110`, `kantoor/werkwoord.mjs:116`, `kantoor/routes.mjs:174`, `kantoor/routes.mjs:55`, `kantoor/kern.mjs:622` |
