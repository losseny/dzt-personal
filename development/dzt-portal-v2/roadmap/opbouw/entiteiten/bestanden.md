# Bestanden: RemoteDocument

> **Status:** besloten en gebouwd; samengevoegd met `main` op 22 december 2026 na akkoord van Losseny: *"merge maar"*

**Hoort bij:** [entiteiten.md](entiteiten.md).

## Wat Losseny heeft besloten (22 december 2026)

- De naam: *"de remote doc wil ik in de template en dzt-portal-v2 hebben als remote-docuemnt of is attachment beter?? ik denk remote-docuemnt"*. Claude is het daarmee eens: ook een factuur-PDF is een opgeslagen bestand en die hangt nergens als bijlage aan.
- De opslag: *"nee de aws hoeft alleen local voor nu"*. Alleen een map op de server dus.
- De basis is zijn eigen `RemoteDocument` en `FileManagerService`.

## Hoe het werkt

- `RemoteDocument` bewaart naam, type, grootte, wie het bestand heeft geplaatst en de sleutel in de opslag. Het bestand zelf staat in de map `FILE_PATH`.
- Een `RemoteDocument` weet niet waar het bij hoort. De eigenaar bewaart het id, in een kolom of in een koppeltabel als er meer bestanden kunnen zijn.
- De rechten lopen via de eigenaar: wie een ticket mag lezen, mag de bestanden openen. Daarom heeft de module geen eigen routes.
- `RemoteDocument` is iets anders dan `Document`: dat is een offerte, scope of rapport met een status en versies. Een `DocumentVersion` verwijst naar het `RemoteDocument` met het bestand.

## Welke entiteiten bestanden krijgen

Voorstel van Claude, uit de tabellen van v1:

| Entiteit | Bestand | In v1 |
|---|---|---|
| `TicketMessage`, `TicketNote` | bijlagen en foto's | `werkbijlage`, `opmerking_foto` |
| `ProjectTaskComment` | foto's | `opmerking_foto` |
| `ChatMessage` | bestanden | geen |
| `MailMessage` | bijlagen | `mail_messages.bijlagen` |
| `DocumentVersion` | het bestand van een versie | `document_kopie`, `klant_document_versie` |
| `InvoiceDocument`, `QuoteVersion` | de PDF | `factuur.pdf`, `offerte_versie.pdf` |
| `PackingSlip` | de getekende pakbon | `pakbon.getekend_document_id` |
| `DeliveryApproval` | de handtekening | `oplevering.handtekening` |
| `Expense` | de foto of PDF van een bon | `declaratie` |
| `PurchaseInvoice`, `PurchaseOrder` | de PDF | `inkoopfactuur.bijlagen`, `inkooporder.pdf` |
| `Shipment` | de foto bij ontvangst | `ontvangst.foto` |
| `Device`, `DeviceModel`, `Drawing` | foto's en tekeningen | `projectdoc_foto`, `projectdoc_modelfoto`, `projectdoc_tekening` |
| `Product` | foto en gegevensblad | `product_media` |
| `KnowledgeArticle` | beelden en bijlagen | `kennis_beeld`, `kennis_bijlage` |
| `AssignmentSubmission` | foto | `learning.inlevering.foto` |
| `Feedback` | schermafbeelding | `feedback.beeld` |
| `Employee` | profielfoto | `profiel.foto` |
| `SocialPost`, `ContentVideo` | beeld en video | `marketing_beeld`, `content_item` |

## Waar het staat

| Project | Branch, samengevoegd met `main` | Commit |
|---|---|---|
| `~/Projects/dzt-portal-v2` | `remote-document`, bovenop `worktree-module-groups` | `97bdfc6` |
| `~/Projects/templates/nestjs-api` | `worktree-remote-document` | `706a885` |

## Nog te bepalen

- **De back-up.** De bestanden staan niet in de database en moeten apart mee.
- **Opruimen.** Een verwijderd document is weg uit het portaal, maar het bestand blijft in de map staan.
- Kleine voorbeelden van foto's en een virusscanner zitten er niet in.
