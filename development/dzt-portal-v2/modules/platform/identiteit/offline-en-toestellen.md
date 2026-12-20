# Identiteit: offline en toestellen

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module op het toestel zet

| Wat | Waar | Hoe lang | Vindplaats |
|---|---|---|---|
| Het sessiecookie `__Host-dzt_sessie` (lokaal `dzt_sessie`) | cookie, `HttpOnly` | `Max-Age` 90 dagen; de server verlengt de sessie zelf tot hooguit 90 dagen | `google-login.mjs:32-34`, `google-login.mjs:88` |
| Het cookie van de inlogstap `dzt_login` met `state`, `nonce` en de PKCE-verifier | cookie op het pad `/auth/google`, `HttpOnly` | `Max-Age=600`; gewist na de terugkeer | `google-login.mjs:17-18`, `google-login.mjs:53`, `google-login.mjs:88` |
| Het cookie van de ontgrendeling `__Host-dzt_slot` (buiten het domein `dzt_slot`) | cookie, `HttpOnly`, per adres | 12 uur | `eigenaarslot/slot.mjs:39-40`, `eigenaarslot/slot.mjs:83` |
| Een passkey | de authenticator van het toestel of de wachtwoordkluis van de gebruiker | tot hij wordt weggehaald | `eigenaarslot/slot.js:95` |

De module bewaart zelf niets in `localStorage` of IndexedDB. Command bewaart het id van wie er het laatst werkte in `dzt-laatste-ik` (`app.js:5113`); `opslot.js` leest die sleutel (`opslot.js:17`).

## Wat de module van het toestel haalt

- **Bij uitloggen in Command:** de lokale kopie, `dzt-laatste-ik`, `dzt-klaargezet-<id>`, de herstelkopieën en notities van dat account en de sleutels die met `dzt-home-` beginnen (`app.js:310-315`). Wachten er nog wijzigingen, dan vraagt het scherm eerst om bevestiging; uitloggen gooit ze weg (`app.js:307-309`).
- **Zonder actief account (IDT-12):** `opslot.js` wist de kopieën van Home en Learning, de Uren-app, Werk en Command en laat staan wat nog wachtte om verstuurd te worden (`opslot.js:5-12`, `opslot.js:18-43`). Het geldt per adres: elk adres heeft zijn eigen opslag (`opslot.js:4`).

## Offline

- Inloggen, ontgrendelen en accounts beheren werken alleen met verbinding: er is geen wachtrij voor deze routes in de gelezen code.
- De inlogpagina en de ontgrendelpagina bij een gesloten slot komen met status 401, zodat een servicewerker ze niet als schil bewaart (`server.mjs:1493-1495`, `server.mjs:1536`).
- Een verzoek uit een wachtrij met de kop `x-dzt-als` wordt geweigerd als er intussen een ander account is aangemeld (`server.mjs:1144-1145`); die regel hoort bij de mutatielaag van de module server en bij de wachtrijen van de schillen.

## Botsingen

- Twee aanvragen tegelijk bij de eerste koppeling: de tweede koppelt niets meer en zoekt het account opnieuw (`server.mjs:509-511`).
- De routes onder `/api/gebruikers` vragen geen `row_version`; twee beheerders die tegelijk hetzelfde account wijzigen overschrijven elkaar per veld (`server.mjs:777-781`). De rij wordt wel vergrendeld tijdens de wijziging (`server.mjs:402`).
- Het tweede slot vergrendelt de rij in `eigenaar_slot` tijdens bevestigen en ontgrendelen (`eigenaarslot/slot.mjs:140`, `eigenaarslot/slot.mjs:188`).
