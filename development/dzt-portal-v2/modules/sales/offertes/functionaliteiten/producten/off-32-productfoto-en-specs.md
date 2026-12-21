# OFF-32 Productfoto en specs

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per product één vaste foto (via een https-link of een bestand), hooguit zes korte specregels en een datasheet-link. Foto en specs
  komen daarna in elke offerteregel met dat product in de PDF.
- **Stand in v1:** aan (`producten.mjs:467-493`, `sales.mjs:88-93`). `[gecontroleerd]`.
- **Wie:** `product.schrijven` (`producten.mjs:468`); de foto lezen met `product.lezen` (`producten.mjs:461`).
- **Schermen:** `mediaDeel` in `productVenster` (`app.js:2716-2738`), alleen bij een product dat geen dienst is (`app.js:2835-2839`).
- **Routes, functie of taak:** `PUT /api/producten/:id/media` (`producten.mjs:467`); `haalFoto` (`producten.mjs:240-253`), `veiligAdres`
  (`producten.mjs:235-238`), `verklein` (`producten.mjs:216`), `mediaVoorCodes` (`producten.mjs:257-261`), `regelExtra` (`sales.mjs:88`).
- **Regels:** alleen de velden `foto_url`, `foto_data`, `foto` (alleen `null` = weghalen), `specs`, `datasheet_url` (`producten.mjs:470-472`).
  Een link alleen https, zonder gebruikersnaam, niet naar een privénet of localhost, met hooguit drie doorverwijzingen die elk opnieuw gekeurd
  worden, een klok van 15 seconden en hooguit 10 MB (`producten.mjs:214`, `producten.mjs:234-252`); de hostnaam wordt gekeurd, niet het
  IP-adres (`producten.mjs:239`). Alleen jpg, png of webp herkend aan de eerste bytes, verkleind tot 600 px PNG en daarna hooguit 1 MB
  (`producten.mjs:478-480`, `producten.mjs:216`). Specs hooguit zes regels van 1 tot 120 tekens (`producten.mjs:254`, `producten.mjs:473`).
  De bron van de foto blijft bewaard (`producten.mjs:476-477`, `producten.mjs:482-490`). In de PDF hooguit drie foto's per regel en per
  product een specregel (`sales.mjs:88-93`). Audit `product.media` (`producten.mjs:491`).
- **Gegevens:** `product_media` (`migraties/981-productmedia.sql:5-15`).
- **Toets:** `toets.mjs:1643-1648`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/producten/:id/media'`, `haalFoto`, `veiligAdres`, `PRIVENET` | `producten.mjs:467`, `producten.mjs:240`, `producten.mjs:235`, `producten.mjs:234` |
| `mediaVoorCodes`, `regelExtra`, `productCodes` | `producten.mjs:257`, `sales.mjs:88`, `sales.mjs:96` |
| `foto_verklein.py` (ingedeeld bij `notities`) | `producten.mjs:218` |
