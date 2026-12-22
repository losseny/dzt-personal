# Entiteiten: marketing

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `ContentPillar` | een vast onderwerp |  | `marketing_pilaar` |
| `SocialPost` | titel, tekst, taal, status, gepland op | `User`, `ContentPillar`? | `marketing_post` |
| `SocialPostReview` | goedgekeurd of aanpassen, door wie | `SocialPost`, `User` | `marketing_post.status` |
| `SocialPostMetric` | de cijfers van een post op een datum | `SocialPost` | `marketing_post.impressions` |
| `ContentVideo` | een video met ondertiteling en status | `User` | `content_item` |

- V1 heeft de namen van twee beoordelaars in de status staan (`review_linde`, `review_dennie`). Met `SocialPostReview` kan iedereen met de juiste rol beoordelen.
- Wie bij marketing hoort (`marketing_lid`) wordt een rol.
