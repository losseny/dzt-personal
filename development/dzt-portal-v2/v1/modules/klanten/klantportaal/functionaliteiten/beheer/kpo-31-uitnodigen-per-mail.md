# KPO-31 Uitnodigen per mail

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar stuurt een vaste mail met alleen het adres van het portaal. De klant kiest daar "First time or forgot your password?", krijgt een code per mail en kiest een wachtwoord (KPO-36). Het wist het oude zoals een nieuwe link, maar zonder link.
- **Stand in v1:** de route is aan; het versturen staat achter de flag `klantlogin.mail` (false, `migraties/1240-klantlogin-mail.sql:46-48`). Uit = de mail wordt alleen vastgelegd als `schaduw` en de route zegt `verstuurd: 'schaduw'` (`klantportaal/routes.mjs:736`, `klantportaal/klantmail.mjs:101`).
- **Wie:** alleen de eigenaar, alleen voor een klantaccount (`klantportaal/routes.mjs:732`, `klantportaal/login.mjs:306`).
- **Schermen:** Command, klantkaart, knop Per mail (`app.js:9194-9199`); portaal, Instellingen, knop Uitnodigen (`portaal/portaal.js:1911-1914`).
- **Routes, functie of taak:** `POST /api/klanttoegang/:id/uitnodigingmail` (`klantportaal/routes.mjs:731-737`); `uitnodigenPerMail` (`klantportaal/login.mjs:304-312`); `naCommit` (`klantportaal/login.mjs:126-134`).
- **Regels:** zonder klantmail 503 (`klantportaal/login.mjs:305`). Wist alles zoals `uitnodigen` en zet de link daarna leeg (`klantportaal/login.mjs:307-308`). Hooguit drie mails per uur per account, alle soorten samen; anders 429 (`klantportaal/klantmail.mjs:92-93`, `klantportaal/login.mjs:310`). De mail gaat pas weg nadat de reservering in de database vastligt (`klantportaal/routes.mjs:735`, KPO-44). Nooit in een bon (`server.mjs:1137`).
- **Gegevens:** schrijft `klant_login`, `klant_mail` en wat `uitnodigen` wist.
- **Toets:** `klantportaal/toets-klantmail.mjs:91`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanttoegang/:id/uitnodigingmail'`, `uitnodigenPerMail` | `klantportaal/routes.mjs:731`, `klantportaal/login.mjs:304` |
| `TEKST.uitnodiging` | `klantportaal/klantmail.mjs:22` |
