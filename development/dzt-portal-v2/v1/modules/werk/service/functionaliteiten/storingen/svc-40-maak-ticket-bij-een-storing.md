# SVC-40 Maak ticket bij een storing

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met de hand één ticket voor de huidige reeks van een apparaat, met de geschiedenis. Bestaat er al een open ticket, dan dat ticket.
- **Stand in v1:** achter `werk` en `werk.schrijver` (`werk/storing.mjs:305`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of een stagiair (de route kijkt alleen naar `schrijven`, `werk/storing.mjs:305`); het scherm toont de knop alleen voor het team (`werk/scherm.js:460`, `werk/scherm.js:516`).
- **Schermen:** Maak ticket op de kaart in Storingen (`werk/scherm.js:516-520`).
- **Routes, functie of taak:** `POST /api/werkstoringen/:id/ticket` (`werk/storing.mjs:304-316`).
- **Regels:** het apparaat vergrendeld; zonder reeks 404 (`werk/storing.mjs:306-307`). Een open ticket van de reeks: dat ticket met `bestond` (`werk/storing.mjs:308-310`). Anders een nieuw ticket, prioriteit 2, bron `storing`, met het tijdstip erbij in `bron_ref` zodat een tweede ticket na een gesloten ticket kan (`werk/storing.mjs:312-313`). De tekst zegt dat het met Maak ticket is gemaakt (`werk/storing.mjs:207`).
- **Gegevens:** leest `apparaat`, `apparaat_melding`, `projectdoc`; schrijft `werkitem`, `apparaat`.
- **Toets:** `werk/toets-storing.mjs` (Maak ticket).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkstoringen/:id/ticket'` | `werk/storing.mjs:304` |
| `storingTicket` (scherm) | `werk/scherm.js:526` |
