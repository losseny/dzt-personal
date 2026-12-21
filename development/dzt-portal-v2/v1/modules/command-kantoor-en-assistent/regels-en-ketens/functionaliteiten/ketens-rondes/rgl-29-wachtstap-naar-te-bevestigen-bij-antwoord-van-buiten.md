# RGL-29 Een wachtstap gaat op Te bevestigen bij een antwoord van buiten

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten zoekt een ronde de wachtstappen (Kind `wait`) die de huidige stap van een open zakelijke keten zijn. Is het nieuwste bericht in dat gesprek een antwoord van buiten na een eigen bericht, dan gaat de stap op Te bevestigen. Met de flag uit schrijft de ronde niets en legt ze alleen in de audit vast wat ze zou doen. Nooit Klaar.
- **Stand in v1:** schaduw; schrijven achter de flag `ketens.wacht` (beginwaarde false, `migraties/304-keten-vanzelf.sql:4-5`, `server.mjs:1835`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** taak `keten-vanzelf`, `elke('keten-vanzelf', 5 * 60e3, …)` (`server.mjs:1833-1839`); `wachtstapRonde` (`ketens/mailsync.mjs:207-231`), `wachtKandidaten` (`ketens/mailsync.mjs:152-160`), `antwoordVanBuiten` (`ketens/mailsync.mjs:185-198`), `schaduw` (`ketens/mailsync.mjs:201-204`).
- **Regels:**
  - Kandidaat: keten zakelijk, niet Klaar of Gepauzeerd; volgende stap met Kind `wait`, status Huidige stap, een Laatste beweging en een Gmail-gesprek (`ketens/mailsync.mjs:155-157`).
  - Antwoord van buiten: het gesprek is niet privé gewogen; het nieuwste bericht dat geen automatisch bericht is (patroon `AUTOMATISCH` uit `mail/regels.mjs`) komt binnen van buiten het eigen domein en is geen bounce; er ging eerder een eigen bericht uit; het kwam op of na de laatste beweging (`ketens/mailsync.mjs:189-197`).
  - Hooguit `MAX_STAPPEN` (5) per ronde (`ketens/mailsync.mjs:213`).
  - Schaduw: één audit `keten.wacht_schaduw` per stap per dag (`ketens/mailsync.mjs:201-204`, `ketens/mailsync.mjs:215`).
  - Echt: vers lezen en keuren, schrijven, teruglezen; audit `keten.wacht` of `keten.wacht_onbekend` (`ketens/mailsync.mjs:219-228`).
  - De taak geeft `niet_gelezen` of `geen_sleutel` door als een van beide rondes dat gaf, anders `ok` (`server.mjs:1838`).
- **Gegevens:** leest `mail_threads`, `mail_messages`, `mail_weging`, `audit_event`; schrijft `audit_event` en bij echt de stap.
- **Toets:** `ketens/toets.mjs:366`, `ketens/toets.mjs:386`; `kantoor/toets.mjs:1700`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wachtstapRonde`, `wachtKandidaten`, `antwoordVanBuiten` | `ketens/mailsync.mjs:207`, `ketens/mailsync.mjs:152`, `ketens/mailsync.mjs:185` |
| De taak `keten-vanzelf` | `server.mjs:1833` |
