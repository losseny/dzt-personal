# Overzicht: alle entiteiten en hun verwijzingen

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. De groepen daarna zijn dezelfde dag een voor een besloten. Wat onder "Nog uit te werken" staat is nog open.

Een verwijzing tussen haakjes mag leeg zijn. `User` is het account en `Employee` de medewerker; die staan in [gebruikers.md](gebruikers.md) en [personeel.md](personeel.md).

In totaal 215 entiteiten in 24 groepen.

## Gebruikers

| Entiteit | Verwijst naar |
|---|---|
| `User` | niets |
| `UserRole` | `User` |
| `CustomerUser` | `User`, `Contact` |
| `ServiceAccount` | (`CustomerLocation`) |

## Klanten

| Entiteit | Verwijst naar |
|---|---|
| `Customer` | (`Customer`) |
| `CustomerBilling` | `Customer` |
| `CustomerLocation` | `Customer` |
| `Contact` | `Customer`, (`CustomerLocation`) |
| `ServiceContract` | `Customer`, `CustomerLocation` |
| `CustomerSignal` | (`Customer`) |
| `CareMoment` | `ServiceContract`, (`Ticket`) |
| `CareReport` | `ServiceContract`, (`User`), (`Document`) |

## Projecten

| Entiteit | Verwijst naar |
|---|---|
| `Project` | `Customer`, (`CustomerLocation`), (`User`) |
| `ProjectBilling` | `Project` |
| `ProjectHold` | `Project` |
| `ProjectPhase` | `Project` |
| `ProjectTask` | `Project`, (`ProjectPhase`), (`User`) |
| `ProjectTaskComment` | `ProjectTask`, `User` |
| `ProjectTaskEscalation` | `ProjectTask`, `User` |
| `ProjectTaskWait` | `ProjectTask` |
| `ProjectTemplate` | niets |
| `ProjectLogEntry` | `Project`, (`ProjectTask`), (`Ticket`), (`Document`), (`User`) |
| `ProjectNote` | `Project`, `User` |
| `ProjectSuggestion` | `Project`, (`ProjectPhase`), (`User`) |

## Uren

| Entiteit | Verwijst naar |
|---|---|
| `TimeEntry` | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `TimeEntryCorrection` | `TimeEntry`, `User` |
| `Timesheet` | `Employee` |
| `TimesheetReview` | `Timesheet`, `User` |
| `Timer` | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `Activity` | niets |
| `CostRate` | `Employee` |
| `SalesRate` | (`Project`), (`Customer`), (`Activity`) |
| `TimeSuggestion` | `Employee`, (`TimeEntry`) |

## Tickets

| Entiteit | Verwijst naar |
|---|---|
| `Ticket` | (`Customer`), (`CustomerLocation`), (`Project`), (`User`) |
| `TicketMessage` | `Ticket`, (`User`), (`MailMessage`) |
| `TicketNote` | `Ticket`, `User` |
| `TicketEvent` | `Ticket`, (`User`) |
| `FollowUp` | `Ticket`, `User` |
| `TicketWait` | `Ticket` |
| `TicketEscalation` | `Ticket`, (`User`) |
| `PoolItem` | `Ticket`, `User` |
| `RecurringTicket` | (`Customer`), (`ServiceContract`), (`User`) |
| `Label` | niets |
| `DutyRoster` | `User` |

## Gedeeld

| Entiteit | Verwijst naar |
|---|---|
| `Attachment` | niets |
| `Handover` | `User`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `UpdateRequest` | `User`, (`ProjectTask`), (`Ticket`) |
| `ExternalReference` | niets |

## Facturen

| Entiteit | Verwijst naar |
|---|---|
| `Invoice` | `Customer`, (`Project`), (`Order`), (`Invoice`) |
| `InvoiceLine` | `Invoice`, (`TimeEntry`), (`Ride`), (`Expense`), (`ServiceContract`) |
| `InvoiceDocument` | `Invoice` |
| `InvoicePayment` | `Invoice`, (`User`) |
| `InvoiceDelivery` | `Invoice`, (`User`) |
| `AccountingExport` | (`Invoice`), (`PurchaseInvoice`) |
| `PaymentTerm` | (`Customer`), (`Quote`) |
| `HarvestInvoice` | (`Customer`) |

## Meldingen en instellingen

| Entiteit | Verwijst naar |
|---|---|
| `Notification` | `User` |
| `PushDevice` | `User` |
| `CompanyProfile` | niets |
| `FeatureFlag` | niets |

## Reizen en kosten

| Entiteit | Verwijst naar |
|---|---|
| `Ride` | `Employee`, (`Project`), (`Trip`) |
| `Trip` | `Employee`, (`Project`) |
| `TripBooking` | `Trip` |
| `Expense` | `Employee`, (`Project`), (`Trip`), (`CardTransaction`) |
| `ExpenseReview` | `Expense`, (`User`) |
| `ReimbursementBatch` | `User` |
| `MileageRate` | `Employee` |
| `MileageBillingRate` | `Customer` |
| `DepartureAddress` | `Employee` |

## Personeel

| Entiteit | Verwijst naar |
|---|---|
| `Employee` | (`User`) |
| `EmploymentContract` | `Employee` |
| `LeaveRequest` | `Employee`, (`User`) |
| `OvertimeRequest` | `Employee`, (`User`) |
| `PayrollRun` | (`User`) |
| `PayrollStatement` | `PayrollRun`, `Employee` |
| `EmployeeRecord` | `Employee`, `User` |
| `Offboarding` | `Employee` |
| `OffboardingTask` | `Offboarding`, (`User`) |

## Apparatuur

| Entiteit | Verwijst naar |
|---|---|
| `Device` | `CustomerLocation`, (`DeviceModel`), (`MountingPoint`), (`Project`) |
| `DeviceModel` | niets |
| `DeviceCredential` | `Device` |
| `DeviceSoftware` | `Device` |
| `DeviceReplacement` | `Device`, (`Ticket`) |
| `DeviceAlert` | `Device`, (`Ticket`) |
| `RemoteAccess` | `CustomerLocation` |
| `RemoteSession` | `RemoteAccess`, `User` |
| `MountingPoint` | `CustomerLocation`, (`Project`) |
| `Cable` | `CustomerLocation`, (`Device`) |
| `Drawing` | `CustomerLocation` |
| `NetworkDiscovery` | `CustomerLocation`, (`Device`) |
| `License` | `Customer`, (`CustomerLocation`), (`Project`) |
| `SecurityAdvisory` | niets |
| `SecurityFinding` | `SecurityAdvisory`, `Customer`, (`Ticket`), (`Quote`) |

## Documenten en oplevering

| Entiteit | Verwijst naar |
|---|---|
| `Document` | `Customer`, (`Project`), (`Ticket`) |
| `DocumentVersion` | `Document`, `User` |
| `ScopeItem` | `Project`, (`Product`) |
| `ScopeChange` | `Project`, (`Product`) |
| `ProjectDelivery` | `Project`, `User` |
| `DeliveryItem` | `ProjectDelivery` |
| `DeliveryInvitation` | `ProjectDelivery`, (`Contact`) |
| `DeliveryApproval` | `ProjectDelivery` |
| `PackingSlip` | `Customer`, (`Project`) |
| `PackingSlipLine` | `PackingSlip` |

## Sales

| Entiteit | Verwijst naar |
|---|---|
| `WebsiteRequest` | (`Opportunity`) |
| `Prospect` | (`Opportunity`) |
| `Opportunity` | (`Customer`), `User` |
| `OpportunityAction` | `Opportunity`, (`User`) |
| `OpportunityActivity` | `Opportunity`, `User` |
| `OpportunityNote` | `Opportunity`, `User` |
| `OpportunityEvent` | `Opportunity`, (`User`) |
| `Quote` | `Customer`, (`Opportunity`) |
| `QuoteVersion` | `Quote` |
| `QuoteLine` | `QuoteVersion`, (`Product`) |
| `QuoteSection` | `QuoteVersion` |
| `QuoteDelivery` | `QuoteVersion`, `User` |
| `QuotePage` | `QuoteVersion` |
| `QuoteLink` | `Quote` |
| `QuoteComment` | `QuotePage`, (`User`) |
| `QuoteDecision` | `QuoteVersion` |
| `Order` | `Customer`, (`QuoteVersion`), (`Project`) |
| `SalesFact` | niets |
| `CaseStudy` | (`Customer`) |

## Producten

| Entiteit | Verwijst naar |
|---|---|
| `Product` | `ProductCategory` |
| `ProductCategory` | (`PriceRule`) |
| `ProductPrice` | `Product`, (`Supplier`) |
| `PriceRule` | niets |
| `PriceRuleChange` | `PriceRule`, `User` |

## Inkoop

| Entiteit | Verwijst naar |
|---|---|
| `Supplier` | niets |
| `SupplierContact` | `Supplier` |
| `SupplierBankAccount` | `Supplier`, (`User`) |
| `PriceRequest` | `Supplier`, (`Quote`) |
| `PurchaseOrder` | `Supplier`, (`Order`), (`Project`), (`ProjectTask`) |
| `PurchaseOrderLine` | `PurchaseOrder`, (`Product`) |
| `Shipment` | (`PurchaseOrder`), (`Project`), (`User`) |
| `PurchaseInvoice` | (`Supplier`), (`PurchaseOrder`), (`Project`) |

## Geld

| Entiteit | Verwijst naar |
|---|---|
| `BankStatement` | niets |
| `BankTransaction` | `BankStatement`, (`InvoicePayment`), (`SpendingCategory`) |
| `CardStatement` | niets |
| `CardTransaction` | `CardStatement`, (`Project`), (`SpendingCategory`) |
| `CardTransactionSuggestion` | `CardTransaction`, (`Project`) |
| `SpendingCategory` | niets |
| `CategoryRule` | `SpendingCategory` |
| `Budget` | niets |
| `RecurringCost` | niets |
| `FinanceHistory` | niets |
| `CompanyFact` | niets |

## Mail

| Entiteit | Verwijst naar |
|---|---|
| `Mailbox` | (`User`) |
| `MailboxAccess` | `Mailbox`, `User` |
| `MailThread` | `Mailbox` |
| `MailMessage` | `MailThread` |
| `MailThreadState` | `MailThread`, `User` |
| `MailThreadLink` | `MailThread`, (`Project`), (`Ticket`), (`Customer`) |
| `MailDraft` | `Mailbox`, `User`, (`MailThread`) |
| `MailDraftRevision` | `MailDraft` |
| `MailSignature` | `User`, (`Mailbox`) |
| `MailRule` | (`User`) |
| `MailAssessment` | `MailThread` |
| `MailAction` | `MailThread` |
| `MailReminder` | `MailThread`, `User` |

## Chat en contact

| Entiteit | Verwijst naar |
|---|---|
| `ChatConversation` | niets |
| `ChatMember` | `ChatConversation`, `User` |
| `ChatMessage` | `ChatConversation`, `User`, (`ChatMessage`) |
| `ChatReaction` | `ChatMessage`, `User` |
| `FocusStatus` | `User` |
| `SharedMessage` | `User`, (`Ticket`) |
| `PhoneCall` | `Customer`, (`Contact`) |

## Notities en kennis

| Entiteit | Verwijst naar |
|---|---|
| `Note` | `User`, (`Customer`), (`Project`) |
| `NoteVersion` | `Note`, `User` |
| `NoteQuestion` | `Note`, (`User`) |
| `Todo` | `User`, (`Note`), (`MailThread`) |
| `Meeting` | `User`, (`Customer`), (`Project`) |
| `MeetingReport` | `Meeting`, (`Document`) |
| `VoiceNote` | `User`, (`Note`) |
| `KnowledgeArticle` | `User` |
| `KnowledgeArticleVersion` | `KnowledgeArticle`, `User` |
| `KnowledgeQuestion` | `User` |

## Assistent en regels

| Entiteit | Verwijst naar |
|---|---|
| `AssistantConversation` | `User` |
| `AssistantMessage` | `AssistantConversation` |
| `AssistantPermission` | `ServiceAccount` |
| `AssistantLesson` | `User` |
| `RuleHit` | niets |
| `WorkChain` | (`Customer`), (`Project`) |
| `WorkChainStep` | `WorkChain`, (`User`) |
| `CodingSession` | `User` |

## Team

| Entiteit | Verwijst naar |
|---|---|
| `Presence` | `Employee` |
| `Feedback` | `User` |
| `Release` | niets |

## Leren

| Entiteit | Verwijst naar |
|---|---|
| `LearningProfile` | `User` |
| `LearningGoal` | `User` |
| `Lesson` | `User` |
| `LessonAnswer` | `Lesson` |
| `LessonRepetition` | `Lesson` |
| `LessonQuestion` | `Lesson` |
| `AssignmentSubmission` | `User`, (`Lesson`) |
| `OnboardingItem` | `User` |
| `DailyTask` | `User`, (`Ticket`) |
| `NewsItem` | `User` |

## Marketing

| Entiteit | Verwijst naar |
|---|---|
| `ContentPillar` | niets |
| `SocialPost` | `User`, (`ContentPillar`) |
| `SocialPostReview` | `SocialPost`, `User` |
| `SocialPostMetric` | `SocialPost` |
| `ContentVideo` | `User` |

## Prive en strategie

| Entiteit | Verwijst naar |
|---|---|
| `WorkoutProgram` | `User` |
| `WorkoutSession` | `WorkoutProgram` |
| `FitnessCheckin` | `User` |
| `Renovation` | `User` |
| `RenovationStep` | `Renovation` |
| `RenovationTask` | `RenovationStep` |
| `GrowthPhase` | `User` |
| `GrowthStep` | `GrowthPhase` |
| `GrowthReport` | `User` |
| `Book` | `User` |
| `StrategyAdvisor` | niets |
| `StrategyDocument` | niets |
| `StrategyDecision` | (`Opportunity`), (`Customer`), (`Project`) |

## Koppeltabellen, zonder eigen module

`ProjectPartner`, `ProjectAlias`, `ProjectTaskRelation`, `ProjectActivity`, `TicketRelation`, `TicketLabel` en `DrawingPin`. Daarnaast: welke mail iemand heeft gelezen, welke release iemand heeft gezien, welke apparaten een lek raakt en het afvinken van een gewoonte per dag.

## Regels die hieruit volgen

- Geen enkele entiteit verwijst via andere weer naar zichzelf. Rechtstreeks mag het op drie plekken: een klant kan naar een andere klant verwijzen (integrator, samengevoegd), een creditnota naar de factuur die hij crediteert en een chatbericht naar het bericht waarop het antwoordt.
- Een uur of timer heeft minstens een project of een ticket.
- Een `SalesRate` geldt voor een project of voor een klant, niet voor allebei.
- `Timesheet` en `TimeEntry` horen bij elkaar via de medewerker en de week.
- Een ticket mag zonder klant bestaan, want in v1 komen die voor. Schrijf je er uren op, dan moet de klant bekend zijn.

## Nog uit te werken

- Hoe `Attachment` en `ExternalReference` aan verschillende entiteiten hangen.
- De verwijzingen bij Gebruikers, Facturen, Meldingen en instellingen, Reizen en kosten en Personeel zijn door Claude ingevuld bij het maken van dit overzicht. Losseny heeft ze nog niet apart bekeken.
- De exacte velden komen per milestone.
