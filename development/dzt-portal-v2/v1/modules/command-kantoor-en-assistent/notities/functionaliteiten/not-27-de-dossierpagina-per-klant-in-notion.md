# NOT-27 De dossierpagina per klant in Notion

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per klant een pagina "Klantdossier (DZT Command)" onder de klantpagina in Notion, met één tekstblok: Afgesproken, Beantwoord, Open vragen, Opmerkingen, Volgende stappen, Mails te sturen, Later en Gedaan. Alleen bijgewerkt als de inhoud veranderde.
- **Stand in v1:** niet aangeroepen. De server roept `dossierNaarNotion` aan zonder `vraag` en zonder `klantPagina` (`server.mjs:2332`, `server.mjs:2347`), dus het deel voor pagina's draait niet (`notitie-dossier.mjs:332`). Het commentaar: "Geen dossierpagina meer in Notion (18 nov 2026 ...)" (`server.mjs:2344-2345`). `[gecontroleerd]`
- **Wie:** geen gebruiker.
- **Schermen:** geen.
- **Routes, functie of taak:** het deel `if (vraag)` in `dossierNaarNotion` (`notitie-dossier.mjs:332-359`); `dossierTekst` (`notitie-dossier.mjs:255-266`).
- **Regels:** regels van de klant behalve `voorstel` en `nee` (`notitie-dossier.mjs:336`). Een SHA-256 van de tekst; gelijk aan de vorige en een pagina bestaat: overslaan (`notitie-dossier.mjs:337-339`). Een klant zonder Notion-pagina blijft alleen in Command (`notitie-dossier.mjs:344-345`). Tekst in stukken van 2000 tekens (`notitie-dossier.mjs:340`). Een fout komt in `dossier_notion.fout` (`notitie-dossier.mjs:357`).
- **Gegevens:** leest `dossier_item`, `klant`; schrijft `dossier_notion`.
- **Toets:** `toets.mjs:2450-2460` (met een nep-Notion en `klantPagina`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierTekst`, het deel `if (vraag)` | `notitie-dossier.mjs:255`, `notitie-dossier.mjs:332` |
