# Overzicht: alle entiteiten en hun verwijzingen

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. De groepen daarna zijn dezelfde dag een voor een besloten. Wat onder "Nog uit te werken" staat is nog open.

Een verwijzing tussen haakjes mag leeg zijn; in de diagrammen is dat een stippellijn. `User` is het account en `Employee` de medewerker; die staan in [gebruikers.md](gebruikers.md) en [personeel.md](personeel.md).

In totaal 215 entiteiten in 24 groepen.

## Gebruikers

Map en databaseschema: `users`. Uitleg per entiteit: [gebruikers.md](gebruikers.md).

| Entiteit | Verwijst naar |
|---|---|
| `User` | niets |
| `UserRole` | `User` |
| `CustomerUser` | `User`, `Contact` |
| `ServiceAccount` | (`CustomerLocation`) |

```mermaid
flowchart LR
  UserRole --> User
  CustomerUser --> User
  CustomerUser --> Contact
  ServiceAccount -.-> CustomerLocation
```

## Klanten

Map en databaseschema: `customers`. Uitleg per entiteit: [klanten.md](klanten.md).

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

```mermaid
flowchart LR
  Customer -.-> Customer
  CustomerBilling --> Customer
  CustomerLocation --> Customer
  Contact --> Customer
  Contact -.-> CustomerLocation
  ServiceContract --> Customer
  ServiceContract --> CustomerLocation
  CustomerSignal -.-> Customer
  CareMoment --> ServiceContract
  CareMoment -.-> Ticket
  CareReport --> ServiceContract
  CareReport -.-> User
  CareReport -.-> Document
```

## Projecten

Map en databaseschema: `projects`. Uitleg per entiteit: [projecten.md](projecten.md).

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

```mermaid
flowchart LR
  Project --> Customer
  Project -.-> CustomerLocation
  Project -.-> User
  ProjectBilling --> Project
  ProjectHold --> Project
  ProjectPhase --> Project
  ProjectTask --> Project
  ProjectTask -.-> ProjectPhase
  ProjectTask -.-> User
  ProjectTaskComment --> ProjectTask
  ProjectTaskComment --> User
  ProjectTaskEscalation --> ProjectTask
  ProjectTaskEscalation --> User
  ProjectTaskWait --> ProjectTask
  ProjectLogEntry --> Project
  ProjectLogEntry -.-> ProjectTask
  ProjectLogEntry -.-> Ticket
  ProjectLogEntry -.-> Document
  ProjectLogEntry -.-> User
  ProjectNote --> Project
  ProjectNote --> User
  ProjectSuggestion --> Project
  ProjectSuggestion -.-> ProjectPhase
  ProjectSuggestion -.-> User
```

## Uren

Map en databaseschema: `hours`. Uitleg per entiteit: [uren.md](uren.md).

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

```mermaid
flowchart LR
  TimeEntry --> Employee
  TimeEntry --> Customer
  TimeEntry --> Activity
  TimeEntry -.-> Project
  TimeEntry -.-> ProjectTask
  TimeEntry -.-> Ticket
  TimeEntryCorrection --> TimeEntry
  TimeEntryCorrection --> User
  Timesheet --> Employee
  TimesheetReview --> Timesheet
  TimesheetReview --> User
  Timer --> Employee
  Timer --> Customer
  Timer --> Activity
  Timer -.-> Project
  Timer -.-> ProjectTask
  Timer -.-> Ticket
  CostRate --> Employee
  SalesRate -.-> Project
  SalesRate -.-> Customer
  SalesRate -.-> Activity
  TimeSuggestion --> Employee
  TimeSuggestion -.-> TimeEntry
```

## Tickets

Map en databaseschema: `tickets`. Uitleg per entiteit: [tickets.md](tickets.md).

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

```mermaid
flowchart LR
  Ticket -.-> Customer
  Ticket -.-> CustomerLocation
  Ticket -.-> Project
  Ticket -.-> User
  TicketMessage --> Ticket
  TicketMessage -.-> User
  TicketMessage -.-> MailMessage
  TicketNote --> Ticket
  TicketNote --> User
  TicketEvent --> Ticket
  TicketEvent -.-> User
  FollowUp --> Ticket
  FollowUp --> User
  TicketWait --> Ticket
  TicketEscalation --> Ticket
  TicketEscalation -.-> User
  PoolItem --> Ticket
  PoolItem --> User
  RecurringTicket -.-> Customer
  RecurringTicket -.-> ServiceContract
  RecurringTicket -.-> User
  DutyRoster --> User
```

## Gedeeld

Map en databaseschema: `shared`.

| Entiteit | Verwijst naar |
|---|---|
| `RemoteDocument` | niets |
| `Handover` | `User`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `UpdateRequest` | `User`, (`ProjectTask`), (`Ticket`) |
| `ExternalReference` | niets |

```mermaid
flowchart LR
  Handover --> User
  Handover -.-> Project
  Handover -.-> ProjectTask
  Handover -.-> Ticket
  UpdateRequest --> User
  UpdateRequest -.-> ProjectTask
  UpdateRequest -.-> Ticket
```

## Facturen

Map en databaseschema: `invoices`. Uitleg per entiteit: [facturen.md](facturen.md).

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

```mermaid
flowchart LR
  Invoice --> Customer
  Invoice -.-> Project
  Invoice -.-> Order
  Invoice -.-> Invoice
  InvoiceLine --> Invoice
  InvoiceLine -.-> TimeEntry
  InvoiceLine -.-> Ride
  InvoiceLine -.-> Expense
  InvoiceLine -.-> ServiceContract
  InvoiceDocument --> Invoice
  InvoicePayment --> Invoice
  InvoicePayment -.-> User
  InvoiceDelivery --> Invoice
  InvoiceDelivery -.-> User
  AccountingExport -.-> Invoice
  AccountingExport -.-> PurchaseInvoice
  PaymentTerm -.-> Customer
  PaymentTerm -.-> Quote
  HarvestInvoice -.-> Customer
```

## Meldingen en instellingen

Map en databaseschema: `platform`. Uitleg per entiteit: [meldingen-en-instellingen.md](meldingen-en-instellingen.md).

| Entiteit | Verwijst naar |
|---|---|
| `Notification` | `User` |
| `PushDevice` | `User` |
| `CompanyProfile` | niets |
| `FeatureFlag` | niets |

```mermaid
flowchart LR
  Notification --> User
  PushDevice --> User
```

## Reizen en kosten

Map en databaseschema: `travel`. Uitleg per entiteit: [reizen-en-kosten.md](reizen-en-kosten.md).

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

```mermaid
flowchart LR
  Ride --> Employee
  Ride -.-> Project
  Ride -.-> Trip
  Trip --> Employee
  Trip -.-> Project
  TripBooking --> Trip
  Expense --> Employee
  Expense -.-> Project
  Expense -.-> Trip
  Expense -.-> CardTransaction
  ExpenseReview --> Expense
  ExpenseReview -.-> User
  ReimbursementBatch --> User
  MileageRate --> Employee
  MileageBillingRate --> Customer
  DepartureAddress --> Employee
```

## Personeel

Map en databaseschema: `personnel`. Uitleg per entiteit: [personeel.md](personeel.md).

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

```mermaid
flowchart LR
  Employee -.-> User
  EmploymentContract --> Employee
  LeaveRequest --> Employee
  LeaveRequest -.-> User
  OvertimeRequest --> Employee
  OvertimeRequest -.-> User
  PayrollRun -.-> User
  PayrollStatement --> PayrollRun
  PayrollStatement --> Employee
  EmployeeRecord --> Employee
  EmployeeRecord --> User
  Offboarding --> Employee
  OffboardingTask --> Offboarding
  OffboardingTask -.-> User
```

## Apparatuur

Map en databaseschema: `equipment`. Uitleg per entiteit: [apparatuur.md](apparatuur.md).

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

```mermaid
flowchart LR
  Device --> CustomerLocation
  Device -.-> DeviceModel
  Device -.-> MountingPoint
  Device -.-> Project
  DeviceCredential --> Device
  DeviceSoftware --> Device
  DeviceReplacement --> Device
  DeviceReplacement -.-> Ticket
  DeviceAlert --> Device
  DeviceAlert -.-> Ticket
  RemoteAccess --> CustomerLocation
  RemoteSession --> RemoteAccess
  RemoteSession --> User
  MountingPoint --> CustomerLocation
  MountingPoint -.-> Project
  Cable --> CustomerLocation
  Cable -.-> Device
  Drawing --> CustomerLocation
  NetworkDiscovery --> CustomerLocation
  NetworkDiscovery -.-> Device
  License --> Customer
  License -.-> CustomerLocation
  License -.-> Project
  SecurityFinding --> SecurityAdvisory
  SecurityFinding --> Customer
  SecurityFinding -.-> Ticket
  SecurityFinding -.-> Quote
```

## Documenten en oplevering

Map en databaseschema: `documents`. Uitleg per entiteit: [oplevering.md](oplevering.md).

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

```mermaid
flowchart LR
  Document --> Customer
  Document -.-> Project
  Document -.-> Ticket
  DocumentVersion --> Document
  DocumentVersion --> User
  ScopeItem --> Project
  ScopeItem -.-> Product
  ScopeChange --> Project
  ScopeChange -.-> Product
  ProjectDelivery --> Project
  ProjectDelivery --> User
  DeliveryItem --> ProjectDelivery
  DeliveryInvitation --> ProjectDelivery
  DeliveryInvitation -.-> Contact
  DeliveryApproval --> ProjectDelivery
  PackingSlip --> Customer
  PackingSlip -.-> Project
  PackingSlipLine --> PackingSlip
```

## Sales

Map en databaseschema: `sales`. Uitleg per entiteit: [sales.md](sales.md).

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

```mermaid
flowchart LR
  WebsiteRequest -.-> Opportunity
  Prospect -.-> Opportunity
  Opportunity -.-> Customer
  Opportunity --> User
  OpportunityAction --> Opportunity
  OpportunityAction -.-> User
  OpportunityActivity --> Opportunity
  OpportunityActivity --> User
  OpportunityNote --> Opportunity
  OpportunityNote --> User
  OpportunityEvent --> Opportunity
  OpportunityEvent -.-> User
  Quote --> Customer
  Quote -.-> Opportunity
  QuoteVersion --> Quote
  QuoteLine --> QuoteVersion
  QuoteLine -.-> Product
  QuoteSection --> QuoteVersion
  QuoteDelivery --> QuoteVersion
  QuoteDelivery --> User
  QuotePage --> QuoteVersion
  QuoteLink --> Quote
  QuoteComment --> QuotePage
  QuoteComment -.-> User
  QuoteDecision --> QuoteVersion
  Order --> Customer
  Order -.-> QuoteVersion
  Order -.-> Project
  CaseStudy -.-> Customer
```

## Producten

Map en databaseschema: `products`. Uitleg per entiteit: [producten.md](producten.md).

| Entiteit | Verwijst naar |
|---|---|
| `Product` | `ProductCategory` |
| `ProductCategory` | (`PriceRule`) |
| `ProductPrice` | `Product`, (`Supplier`) |
| `PriceRule` | niets |
| `PriceRuleChange` | `PriceRule`, `User` |

```mermaid
flowchart LR
  Product --> ProductCategory
  ProductCategory -.-> PriceRule
  ProductPrice --> Product
  ProductPrice -.-> Supplier
  PriceRuleChange --> PriceRule
  PriceRuleChange --> User
```

## Inkoop

Map en databaseschema: `purchasing`. Uitleg per entiteit: [inkoop.md](inkoop.md).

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

```mermaid
flowchart LR
  SupplierContact --> Supplier
  SupplierBankAccount --> Supplier
  SupplierBankAccount -.-> User
  PriceRequest --> Supplier
  PriceRequest -.-> Quote
  PurchaseOrder --> Supplier
  PurchaseOrder -.-> Order
  PurchaseOrder -.-> Project
  PurchaseOrder -.-> ProjectTask
  PurchaseOrderLine --> PurchaseOrder
  PurchaseOrderLine -.-> Product
  Shipment -.-> PurchaseOrder
  Shipment -.-> Project
  Shipment -.-> User
  PurchaseInvoice -.-> Supplier
  PurchaseInvoice -.-> PurchaseOrder
  PurchaseInvoice -.-> Project
```

## Geld

Map en databaseschema: `finance`. Uitleg per entiteit: [geld.md](geld.md).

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

```mermaid
flowchart LR
  BankTransaction --> BankStatement
  BankTransaction -.-> InvoicePayment
  BankTransaction -.-> SpendingCategory
  CardTransaction --> CardStatement
  CardTransaction -.-> Project
  CardTransaction -.-> SpendingCategory
  CardTransactionSuggestion --> CardTransaction
  CardTransactionSuggestion -.-> Project
  CategoryRule --> SpendingCategory
```

## Mail

Map en databaseschema: `mail`. Uitleg per entiteit: [mail.md](mail.md).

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

```mermaid
flowchart LR
  Mailbox -.-> User
  MailboxAccess --> Mailbox
  MailboxAccess --> User
  MailThread --> Mailbox
  MailMessage --> MailThread
  MailThreadState --> MailThread
  MailThreadState --> User
  MailThreadLink --> MailThread
  MailThreadLink -.-> Project
  MailThreadLink -.-> Ticket
  MailThreadLink -.-> Customer
  MailDraft --> Mailbox
  MailDraft --> User
  MailDraft -.-> MailThread
  MailDraftRevision --> MailDraft
  MailSignature --> User
  MailSignature -.-> Mailbox
  MailRule -.-> User
  MailAssessment --> MailThread
  MailAction --> MailThread
  MailReminder --> MailThread
  MailReminder --> User
```

## Chat en contact

Map en databaseschema: `chat`. Uitleg per entiteit: [chat.md](chat.md).

| Entiteit | Verwijst naar |
|---|---|
| `ChatConversation` | niets |
| `ChatMember` | `ChatConversation`, `User` |
| `ChatMessage` | `ChatConversation`, `User`, (`ChatMessage`) |
| `ChatReaction` | `ChatMessage`, `User` |
| `FocusStatus` | `User` |
| `SharedMessage` | `User`, (`Ticket`) |
| `PhoneCall` | `Customer`, (`Contact`) |

```mermaid
flowchart LR
  ChatMember --> ChatConversation
  ChatMember --> User
  ChatMessage --> ChatConversation
  ChatMessage --> User
  ChatMessage -.-> ChatMessage
  ChatReaction --> ChatMessage
  ChatReaction --> User
  FocusStatus --> User
  SharedMessage --> User
  SharedMessage -.-> Ticket
  PhoneCall --> Customer
  PhoneCall -.-> Contact
```

## Notities en kennis

Map en databaseschema: `knowledge`. Uitleg per entiteit: [notities.md](notities.md).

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

```mermaid
flowchart LR
  Note --> User
  Note -.-> Customer
  Note -.-> Project
  NoteVersion --> Note
  NoteVersion --> User
  NoteQuestion --> Note
  NoteQuestion -.-> User
  Todo --> User
  Todo -.-> Note
  Todo -.-> MailThread
  Meeting --> User
  Meeting -.-> Customer
  Meeting -.-> Project
  MeetingReport --> Meeting
  MeetingReport -.-> Document
  VoiceNote --> User
  VoiceNote -.-> Note
  KnowledgeArticle --> User
  KnowledgeArticleVersion --> KnowledgeArticle
  KnowledgeArticleVersion --> User
  KnowledgeQuestion --> User
```

## Assistent en regels

Map en databaseschema: `assistant`. Uitleg per entiteit: [assistent.md](assistent.md).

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

```mermaid
flowchart LR
  AssistantConversation --> User
  AssistantMessage --> AssistantConversation
  AssistantPermission --> ServiceAccount
  AssistantLesson --> User
  WorkChain -.-> Customer
  WorkChain -.-> Project
  WorkChainStep --> WorkChain
  WorkChainStep -.-> User
  CodingSession --> User
```

## Team

Map en databaseschema: `team`. Uitleg per entiteit: [team.md](team.md).

| Entiteit | Verwijst naar |
|---|---|
| `Presence` | `Employee` |
| `Feedback` | `User` |
| `Release` | niets |

```mermaid
flowchart LR
  Presence --> Employee
  Feedback --> User
```

## Leren

Map en databaseschema: `learning`. Uitleg per entiteit: [leren.md](leren.md).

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

```mermaid
flowchart LR
  LearningProfile --> User
  LearningGoal --> User
  Lesson --> User
  LessonAnswer --> Lesson
  LessonRepetition --> Lesson
  LessonQuestion --> Lesson
  AssignmentSubmission --> User
  AssignmentSubmission -.-> Lesson
  OnboardingItem --> User
  DailyTask --> User
  DailyTask -.-> Ticket
  NewsItem --> User
```

## Marketing

Map en databaseschema: `marketing`. Uitleg per entiteit: [marketing.md](marketing.md).

| Entiteit | Verwijst naar |
|---|---|
| `ContentPillar` | niets |
| `SocialPost` | `User`, (`ContentPillar`) |
| `SocialPostReview` | `SocialPost`, `User` |
| `SocialPostMetric` | `SocialPost` |
| `ContentVideo` | `User` |

```mermaid
flowchart LR
  SocialPost --> User
  SocialPost -.-> ContentPillar
  SocialPostReview --> SocialPost
  SocialPostReview --> User
  SocialPostMetric --> SocialPost
  ContentVideo --> User
```

## Prive en strategie

Map en databaseschema: `personal` en `strategy`. Uitleg per entiteit: [prive-en-strategie.md](prive-en-strategie.md).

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

```mermaid
flowchart LR
  WorkoutProgram --> User
  WorkoutSession --> WorkoutProgram
  FitnessCheckin --> User
  Renovation --> User
  RenovationStep --> Renovation
  RenovationTask --> RenovationStep
  GrowthPhase --> User
  GrowthStep --> GrowthPhase
  GrowthReport --> User
  Book --> User
  StrategyDecision -.-> Opportunity
  StrategyDecision -.-> Customer
  StrategyDecision -.-> Project
```

## Koppeltabellen, zonder eigen module

`ProjectPartner`, `ProjectAlias`, `ProjectTaskRelation`, `ProjectActivity`, `TicketRelation`, `TicketLabel` en `DrawingPin`. Daarnaast: welke mail iemand heeft gelezen, welke release iemand heeft gezien, welke apparaten een lek raakt en het afvinken van een gewoonte per dag.

## Regels die hieruit volgen

- Geen enkele entiteit verwijst via andere weer naar zichzelf. Rechtstreeks mag het op drie plekken: een klant kan naar een andere klant verwijzen (integrator, samengevoegd), een creditnota naar de factuur die hij crediteert en een chatbericht naar het bericht waarop het antwoordt.
- Een uur of timer heeft minstens een project of een ticket.
- Een `SalesRate` geldt voor een project of voor een klant, niet voor allebei.
- `Timesheet` en `TimeEntry` horen bij elkaar via de medewerker en de week.
- Een ticket mag zonder klant bestaan, want in v1 komen die voor. Schrijf je er uren op, dan moet de klant bekend zijn.

## Nog uit te werken

- De Engelse namen van de mappen en schema's zijn een voorstel van Claude.
- Hoe `ExternalReference` aan verschillende entiteiten hangen.
- De verwijzingen bij Gebruikers, Facturen, Meldingen en instellingen, Reizen en kosten en Personeel zijn door Claude ingevuld bij het maken van dit overzicht. Losseny heeft ze nog niet apart bekeken.
- De exacte velden komen per milestone.
