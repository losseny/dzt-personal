# Bank en AMEX: offline en toestellen

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- Command zet `GET /api/geld` klaar voor offline lezen als de gebruiker `geld.lezen` heeft (`app.js:5289`, in de lijst van `KLAARZETTEN`, `app.js:5277`). Op het portaal opent `#geld` in `/sales` (`app.js:114-118`); of de schil Sales iets klaarzet, is in `sales/sales.js` niet onderzocht `[onbekend]`.
- Er is geen wachtrij voor deze module: inlezen, indelen en vergoeden gaan direct naar de server.
- De PDF-lezer draait op de server, niet op het toestel (`amex/pdf.mjs:24`).
