#!/usr/bin/env python3
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from validate_sse1 import validate_file

content = """# 04. Microservices Architecture & Distributed System Design — Basic Interview & Everyday Concepts

> **Target Audience:** Engineers preparing for technical screening rounds, preliminary system design evaluations, and everyday revision.  
> **Standard:** Plain, speakable English first — understand the idea in 10 seconds, remember the analogy, and drop the exact interview keywords naturally.

---

# Table of Contents
- [The 60-Second Big Picture (Read This First)](#the-60-second-big-picture-read-this-first)
- [Q1: What is a microservices architecture, and how does it differ from a monolith?](#q1-what-is-a-microservices-architecture-and-how-does-it-differ-from-a-monolith)
- [Q2: Why must each microservice have its own private database?](#q2-why-must-each-microservice-have-its-own-private-database)
- [Q3: Why is Two-Phase Commit (2PC) usually avoided in distributed systems?](#q3-why-is-two-phase-commit-2pc-usually-avoided-in-distributed-systems)
- [Q4: What is the Saga pattern, and what is the difference between choreography and orchestration?](#q4-what-is-the-saga-pattern-and-what-is-the-difference-between-choreography-and-orchestration)
- [Q5: What is a compensating transaction, and how does it differ from a database rollback?](#q5-what-is-a-compensating-transaction-and-how-does-it-differ-from-a-database-rollback)
- [Q6: What is the dual-write problem, and why does it risk data inconsistency?](#q6-what-is-the-dual-write-problem-and-why-does-it-risk-data-inconsistency)
- [Q7: What is the Transactional Outbox pattern, and how does it prevent lost messages?](#q7-what-is-the-transactional-outbox-pattern-and-how-does-it-prevent-lost-messages)
- [Q8: What is an idempotent consumer, and why is message deduplication required?](#q8-what-is-an-idempotent-consumer-and-why-is-message-deduplication-required)
- [Q9: What is CQRS (Command Query Responsibility Segregation)?](#q9-what-is-cqrs-command-query-responsibility-segregation)
- [Q10: What is an API Gateway, and why do microservices place one at the network edge?](#q10-what-is-an-api-gateway-and-why-do-microservices-place-one-at-the-network-edge)
- [Q11: Why do internal microservices use gRPC instead of REST?](#q11-why-do-internal-microservices-use-grpc-instead-of-rest)
- [Q12: What is the Circuit Breaker pattern, and what are its three operational states?](#q12-what-is-the-circuit-breaker-pattern-and-what-are-its-three-operational-states)
- [Q13: What is distributed tracing, and how does OpenTelemetry trace requests across services?](#q13-what-is-distributed-tracing-and-how-does-opentelemetry-trace-requests-across-services)
- [Q14: How does an end-to-end checkout flow handle inventory, payment, and failure?](#q14-how-does-an-end-to-end-checkout-flow-handle-inventory-payment-and-failure)

---

# The 60-Second Big Picture (Read This First)

If you feel lost with microservices jargon, start here. Forget textbook words and picture an online shopping app like **Flipkart** or **Amazon**:

1. **In a Monolith (One Big App):** Users, Orders, Inventory, and Payments all live inside **one codebase** and share **one database**. If you change one line in Payments, you rebuild and deploy the whole app.
2. **In Microservices (Small Separate Apps):** You split that big app into small, separate apps—one for **Orders**, one for **Inventory**, and one for **Payments**. Each small app runs on its own, owns its own private database, and talks to the others over the network (HTTP or messages). That is literally all a microservice is!

### How All 14 Questions Connect (One Story)
Once you split one big app into small apps with separate databases, four new problems appear. All 14 interview questions are just the answers to those four problems:

| Problem When You Split the App | Questions That Solve It | Simple Idea to Remember |
| :--- | :--- | :--- |
| **1. Keeping teams independent** | Q1 (Microservices), Q2 (Private DB) | Each service owns its own tables so teams do not break each other. |
| **2. Updating 2 databases without breaking data** | Q3 (Why not 2PC), Q4 (Saga), Q5 (Undo), Q6 (Dual-write), Q7 (Outbox), Q8 (Idempotency) | Save locally, send events safely via an Outbox, undo with refunds if a step fails, and ignore duplicate messages. |
| **3. Fast screens & fast internal calls** | Q9 (CQRS), Q10 (API Gateway), Q11 (gRPC) | Separate reads from writes, put one front door in front of all services, and use fast binary gRPC inside. |
| **4. Stopping crashes & finding bugs** | Q12 (Circuit Breaker), Q13 (Tracing), Q14 (Checkout Flow) | Stop calling a crashed service, attach one Trace ID to follow requests, and wire it all together at checkout. |

> **How to study this module:** For each question, read the **Memory hook** first so the picture sticks in your head, then read the **Spoken answer** out loud twice. Do not memorize definitions word-for-word—remember the story and the 3 **⭐** terms!

---

## Q1: What is a microservices architecture, and how does it differ from a monolith?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Microservices** means splitting one big app into small independent services like Orders and Payments, each owning its own database.

**🗣️ Spoken answer (30–45 seconds)**
A **monolith** puts every feature, like Orders, Payments, and Inventory, into one app sharing one database. **Microservices** split that big app into small, separate services, one for each business area. Each service owns a **bounded context**, which simply means its own business area and data rules. Each service also keeps a **database-per-service**, so other services cannot touch its tables directly. Services talk only through APIs or events, giving **loose coupling**. This lets you update and deploy Payments without restarting Orders.

**🎯 Terms the interviewer listens for**
- ⭐ **Monolith**: One single app and shared database running all features
- ⭐ **Microservices**: Small independent services split by business area
- ⭐ **Bounded context**: One service's own business area, rules, and data
- **Database-per-service**: Each service owns its own private database
- **Loose coupling**: Services talk via APIs, never via shared tables
- **Independent deployment**: Release one service without redeploying the others

**🧠 Memory hook**
A monolith is one huge kitchen making pizza, dosa, and ice cream together; microservices are food court stalls, each with its own counter, stove, and fridge.

**💻 Code**
```csharp
// ❌ Monolith: one app handles everything together
public class MonolithOrderService {
    public void Checkout(Order o) { /* Saves Order + Payment together */ }
}

// ✅ Microservice: Orders calls Payments over HTTP API
public class MicroserviceOrderService {
    public async Task CheckoutAsync(Order o, HttpClient client) {
        await client.PostAsJsonAsync("https://payment-svc/charges", o);
    }
}
```

**⚠️ Likely follow-up**
*Q: When should a team NOT use microservices?*
A: Start with one clean app [modular monolith] when the team is under fifteen people or requirements are still changing. Splitting too early adds network delays, harder debugging, and extra servers before you actually need independent scaling.

**📊 Quick comparison**
| Dimension | Monolith | Microservices |
| :--- | :--- | :--- |
| Deployment | One big app package | Each service deploys alone |
| Database | One shared database | Private database per service |
| Crash Impact | One bug crashes everything | Crash stays in one service |
| Scaling | Scale the whole app | Scale only busy services |
| Setup Effort | Simple to start | Harder to run and debug |

**🔬 Under the hood (optional)**
In a monolith, calling another module is an instant in-memory function call. In microservices, calling another service goes over the network—turning objects into JSON or binary bytes, sending TCP packets, and waiting for a response. You trade raw function speed for team independence and fault isolation.

---

## Q2: Why must each microservice have its own private database?
*Commonly asked at: Wells Fargo, Barclays, Infosys, Capgemini*

**⚡ One-line answer**
**Database-per-service** means every microservice owns its private database so teams can change tables and scale without breaking others.

**🗣️ Spoken answer (30–45 seconds)**
With **database-per-service**, only the Orders service can read or write the Orders tables. If Payments queries Orders tables directly, any column rename in Orders suddenly breaks Payments. Sharing tables also causes database locks, where one slow report blocks checkout. Private databases allow safe **schema evolution**, meaning teams can change their tables anytime without asking others. They also allow **polyglot persistence**, like SQL for Payments and MongoDB for Catalog. To combine data on screen, we use **API composition** across service endpoints.

**🎯 Terms the interviewer listens for**
- ⭐ **Database-per-service**: Each microservice exclusively owns its own private database
- ⭐ **Schema evolution**: Changing database columns safely without breaking other services
- ⭐ **Polyglot persistence**: Choosing the best database engine for each service
- **API composition**: Calling multiple service APIs and combining results in code
- **Data encapsulation**: Hiding internal tables behind a clean service API
- **Shared database**: Anti-pattern where multiple services share the same tables

**🧠 Memory hook**
HDFC Bank cannot run SQL queries on ICICI Bank's tables; they keep their ledgers private and talk only through official bank APIs.

**💻 Code**
```csharp
// ❌ Bad: Orders directly queries Inventory's private database
var items = await dbContext.InventoryItems
    .FromSqlRaw("SELECT * FROM InventoryDb.dbo.Items").ToListAsync();

// ✅ Good: Orders asks Inventory via its API
var items = await inventoryClient.GetFromJsonAsync<List<ItemDto>>("/items");
```

**⚠️ Likely follow-up**
*Q: How do you show an order with customer details without a SQL JOIN?*
A: Call both APIs in parallel and combine the fields in memory [API composition], or listen to customer events and keep a small read copy in Orders [CQRS read view]. API composition works for normal traffic; read copies handle heavy dashboards fast.

**📊 Quick comparison**
| Dimension | Private DB per Service | Shared Database |
| :--- | :--- | :--- |
| Coupling | Services stay independent | Tight hidden table coupling |
| Table Changes | Safe anytime per team | Risky coordinated team releases |
| Scaling | Scale busy databases alone | One database bottleneck |
| Tech Choice | Pick SQL or NoSQL freely | Stuck with one DB type |
| Data Sync | Eventual consistency | Instant ACID SQL joins |

**🔬 Under the hood (optional)**
Keeping databases separate prevents one service's heavy query from stealing database connections, CPU, or memory cache from another service. Every service gets its own connection pool and buffer cache, so a slow analytics query cannot starve live checkout writes.

---

## Q3: Why is Two-Phase Commit (2PC) usually avoided in distributed systems?
*Commonly asked at: Morgan Stanley, Amazon, Swiggy, Wells Fargo*

**⚡ One-line answer**
**Two-Phase Commit** is a cross-database locking protocol that slows down traffic and freezes tables if any server crashes.

**🗣️ Spoken answer (30–45 seconds)**
**Two-Phase Commit** tries to update two separate databases at once like one giant transaction. First, a coordinator asks every database to prepare and lock its rows. Second, it tells everyone to commit only if all databases say yes. Holding a **distributed lock** across the network causes **latency amplification**, because every service waits on the slowest server. Worse, a **coordinator failure** leaves rows locked, causing **connection starvation** that blocks normal users. Instead, microservices use **eventual consistency** with local saves and undo steps.

**🎯 Terms the interviewer listens for**
- ⭐ **Two-Phase Commit**: Prepare-and-commit protocol locking multiple databases synchronously
- ⭐ **Latency amplification**: Slow network hops piling up across waiting services
- ⭐ **Eventual consistency**: Services syncing up over time without holding locks
- **Coordinator failure**: Coordinator crash leaving participant databases stuck locked
- **Connection starvation**: Database connection pools filling up while waiting on locks
- **Distributed lock**: Exclusive row lock held across separate network servers

**🧠 Memory hook**
A group dinner where nobody can leave the table until all ten people finish paying by UPI at the exact same second; one dead phone traps everyone.

**💻 Code**
```csharp
// ❌ Holds locks across two network databases
using var scope = new TransactionScope(TransactionScopeAsyncFlowOption.Enabled);
await customerDb.DeductBalanceAsync(userId, amount); // Locks row
await orderDb.CreateOrderAsync(order); // Locks second row
scope.Complete(); // Network lag freezes both databases!

// ✅ Good: save locally, then send a message
await orderDb.CreateOrderAsync(order);
await messagePublisher.PublishAsync(new OrderPlacedEvent(order.Id));
```

**⚠️ Likely follow-up**
*Q: What replaces Two-Phase Commit in microservices?*
A: Use a sequence of local database commits [Saga pattern]. Each service saves to its own database immediately and triggers the next service via an event or orchestrator. If a later step fails, earlier services run an undo step [compensating transaction].

**📊 Quick comparison**
| Attribute | Two-Phase Commit (2PC) | Saga Pattern |
| :--- | :--- | :--- |
| Locking | Locks rows across network | Local DB locks only |
| Consistency | Instant ACID everywhere | Eventual consistency |
| Availability | Freezes on network outage | Keeps running on outages |
| Speed | Slow under load | High parallel throughput |
| On Failure | Blocks and rolls back | Runs undo actions later |

**🔬 Under the hood (optional)**
During the prepare phase of 2PC, each database writes a prepare record to disk and holds exclusive row locks until the final commit arrives. If the coordinator crashes before sending commit, those database pages stay locked and block every other query touching them.

---

## Q4: What is the Saga pattern, and what is the difference between choreography and orchestration?
*Commonly asked at: Swiggy, Flipkart, Walmart, JPMorgan*

**⚡ One-line answer**
**Saga** means running a multi-service workflow as separate local database saves, with undo actions if any later step fails.

**🗣️ Spoken answer (30–45 seconds)**
A **Saga** splits a multi-service flow into local saves instead of one big lock. Inventory reserves stock first, and Payments charges the card next. If payment fails, a **compensating transaction** runs to release that reserved stock. In **choreography**, services react to events with no central controller. In **orchestration**, one central **state machine** tells each service what to do next. We prefer orchestration for checkouts because every step is tracked in one place.

**🎯 Terms the interviewer listens for**
- ⭐ **Saga**: Workflow split into local saves plus undo steps on failure
- ⭐ **Orchestration**: One central coordinator telling each service what to do
- ⭐ **Choreography**: Services reacting independently to events with no central boss
- **Compensating transaction**: Business undo action reversing an already-saved step
- **State machine**: Central tracker remembering which step succeeded or failed
- **Idempotent retry**: Safely retrying a failed step without double-charging

**🧠 Memory hook**
Choreography is a chaotic family WhatsApp group where everyone guesses what to book; orchestration is one wedding planner calling the caterer, hall, and DJ in order.

**💻 Code**
```csharp
// ❌ Choreography mess: hard to trace events
public void Handle(PaymentApproved e) => _bus.Publish(new ShipOrder(e.Id));

// ✅ Orchestrator: one place controls steps and undo
public async Task ExecuteSagaAsync(OrderState state, CancellationToken ct) {
    if (!await _paymentClient.ChargeAsync(state.OrderId, ct)) {
        await _inventoryClient.ReleaseReservationAsync(state.OrderId, ct);
    }
}
```

**⚠️ Likely follow-up**
*Q: When is choreography better than orchestration?*
A: Use event reactions [choreography] for tiny two-step flows, like sending a welcome email after user signup. Once a workflow has three or more steps, money, or undo rules—like checkout—use a central coordinator [orchestration] so you can debug failures easily.

**📊 Quick comparison**
| Feature | Choreography | Orchestration |
| :--- | :--- | :--- |
| Who Is Boss | Nobody, event-driven | One central coordinator |
| Coupling | Services ignore each other | Coordinator calls each service |
| Debugging | Hard to trace across apps | Easy, one place shows status |
| Complexity | Gets messy above 3 steps | Stays clean as flows grow |
| Best For | Simple 2-step notifications | Checkout, loans, bookings |

**🔬 Under the hood (optional)**
Because Sagas commit each step locally, another user might briefly see an order marked `PendingPayment` before it finishes or cancels. Systems handle this cleanly using clear intermediate statuses instead of locking tables for seconds.

---

## Q5: What is a compensating transaction, and how does it differ from a database rollback?
*Commonly asked at: Barclays, TCS, Cognizant, Nagarro*

**⚡ One-line answer**
**Compensating transaction** means running a brand-new undo action, like issuing a refund, after an earlier step was already committed.

**🗣️ Spoken answer (30–45 seconds)**
A **database rollback** cancels unsaved writes inside one database before commit. Once a service commits its **local transaction**, that row becomes permanent. To undo it later, we run a **compensating transaction**, also called a **semantic undo**. It runs a brand-new business action to reverse the earlier result. If shipping fails after payment, we never delete the payment row. Instead, we insert a new refund row, preserving a clean **audit trail**.

**🎯 Terms the interviewer listens for**
- ⭐ **Compensating transaction**: New forward action that reverses a previously saved step
- ⭐ **Database rollback**: Canceling uncommitted writes inside one database before commit
- ⭐ **Semantic undo**: Business-level reversal like issuing a credit note or refund
- **Audit trail**: Permanent record keeping both the original charge and refund
- **Forward recovery**: Retrying undo steps until the workflow finishes cleanly
- **Local transaction**: Normal ACID save inside one single microservice database

**🧠 Memory hook**
A database rollback is hitting Backspace before printing a bill; a compensating transaction is printing a refund receipt after the customer already paid.

**💻 Code**
```csharp
// ❌ Impossible: cannot rollback committed payment
await paymentDb.RollbackCommittedPaymentAsync(chargeId); // Does not exist!

// ✅ Compensating transaction: issue a brand-new refund record
public async Task CompensateOrderAsync(Guid orderId, CancellationToken ct) {
    await _paymentClient.RefundChargeAsync(new RefundRequest(orderId), ct);
    await _orderRepo.UpdateStatusAsync(orderId, OrderStatus.Cancelled, ct);
}
```

**⚠️ Likely follow-up**
*Q: What if the refund or undo step itself fails halfway through?*
A: A Saga must never silently drop an undo step. Keep retrying with exponential wait times [idempotent retries] until it works. If the payment gateway stays down for hours, move the job to a manual review queue [dead-letter queue] so support or engineers fix it.

**📊 Quick comparison**
| Dimension | Database Rollback | Compensating Transaction |
| :--- | :--- | :--- |
| Where It Runs | Inside DB engine | Inside application service code |
| When It Runs | Before commit completes | After commit already happened |
| How It Works | Erases temporary writes | Saves a new undo row |
| History | Leaves zero trace | Keeps full financial audit |
| Scope | One database only | Across multiple microservices |

**🔬 Under the hood (optional)**
A SQL rollback reads the database undo log backward to restore old data pages before releasing locks. A compensating transaction is just a normal new `INSERT` or `UPDATE` SQL statement that writes a new refund row with its own timestamp and transaction ID.

---

## Q6: What is the dual-write problem, and why does it risk data inconsistency?
*Commonly asked at: PhonePe, Zepto, Goldman Sachs, EPAM*

**⚡ One-line answer**
**Dual-write problem** means saving to a database and publishing to a message broker separately, so a crash between them corrupts data.

**🗣️ Spoken answer (30–45 seconds)**
The **dual-write problem** happens when code saves to SQL and also messages Kafka. Because they are separate servers, one **atomic transaction** cannot wrap both writes. A **partial failure** occurs if your app crashes between those two calls. Save to SQL first and crash, and Inventory never hears about the order. Message Kafka first and fail SQL, and you send a **phantom event**. Both crashes leave your services with dangerous **data inconsistency**.

**🎯 Terms the interviewer listens for**
- ⭐ **Dual-write problem**: Writing to a database and message broker without atomicity
- ⭐ **Partial failure**: One write succeeds while the second system fails
- ⭐ **Phantom event**: Event sent for a database save that failed
- **Data inconsistency**: Database and downstream services holding mismatched state
- **Transactional outbox**: Pattern saving data and event in one DB commit
- **Atomic transaction**: All-or-nothing save guaranteed inside one single database

**🧠 Memory hook**
A waiter takes your cash and forgets to give the kitchen your food slip before leaving; you paid, but your food never gets cooked.

**💻 Code**
```csharp
// ❌ Dual-write bug: crash loses event
await _orderDbContext.Orders.AddAsync(order, ct);
await _orderDbContext.SaveChangesAsync(ct); // Saved to DB
// Crash here loses event forever!
await _messageBus.PublishAsync(new OrderCreatedEvent(order.Id), ct);

// ✅ Fix: save order and outbox message together
await _orderDbContext.OutboxMessages.AddAsync(new OutboxMessage(order), ct);
await _orderDbContext.SaveChangesAsync(ct);
```

**⚠️ Likely follow-up**
*Q: Can Two-Phase Commit fix the dual-write problem between SQL and Kafka?*
A: No. Kafka and AWS SQS do not support Two-Phase Commit coordinators, and even where supported, holding network locks kills throughput. Use the Transactional Outbox pattern instead.

**📊 Quick comparison**
| Approach | If Server Crashes Mid-Way | Real-World Result |
| :--- | :--- | :--- |
| DB First, Broker Second | Order saved, event lost | Customer paid, order never ships |
| Broker First, DB Second | Event sent, order failed | Warehouse ships an unpaid ghost order |
| Dual-Write with 2PC | Locks held over network | App freezes under heavy load |
| Transactional Outbox | Both saved atomically | Zero lost or phantom events |

**🔬 Under the hood (optional)**
Your database connection and your Kafka connection are two completely separate network sockets to two separate servers. Neither server knows whether the other actually wrote your data to disk, so one can easily succeed while the other crashes.

---

## Q7: What is the Transactional Outbox pattern, and how does it prevent lost messages?
*Commonly asked at: Wells Fargo, Walmart, Swiggy, Accenture*

**⚡ One-line answer**
**Transactional outbox** means saving your data and outgoing event in the same local database transaction so no message is lost.

**🗣️ Spoken answer (30–45 seconds)**
The **transactional outbox** pattern solves the dual-write bug using one local database transaction. Instead of calling Kafka during checkout, you save the Order row and an **outbox table** row together in one commit. Either both save, or neither saves. Next, a **polling publisher** worker—or **Change Data Capture** reading the database log—reads new outbox rows and sends them to Kafka. This gives **at-least-once delivery**, guaranteeing every saved order sends its event even after crashes.

**🎯 Terms the interviewer listens for**
- ⭐ **Transactional outbox**: Saving business rows and event rows in one commit
- ⭐ **Change Data Capture**: Tool streaming database transaction logs straight to Kafka
- ⭐ **At-least-once delivery**: Guarantee that saved events always reach the broker
- **Polling publisher**: Background worker reading unsent rows from the outbox table
- **Outbox table**: Table inside your service DB holding unsent event JSON
- **Write-ahead log**: Internal database log recording every committed row change

**🧠 Memory hook**
A chequebook with a stub; you write the cheque and fill the counterfoil stub in the same book before tearing the cheque out.

**💻 Code**
```csharp
// ❌ Calling Kafka outside DB commit loses events
await _db.SaveChangesAsync(ct);
await _kafka.ProduceAsync("orders", new Message { Value = orderJson }, ct);

// ✅ Save Order and OutboxMessage together atomically
using var tx = await _db.Database.BeginTransactionAsync(ct);
_db.Orders.Add(order);
_db.OutboxMessages.Add(new OutboxMessage("OrderCreated", orderJson));
await _db.SaveChangesAsync(ct);
await tx.CommitAsync(ct);
```

**⚠️ Likely follow-up**
*Q: How do you stop two background worker pods from sending the same outbox row?*
A: Use row-skipping database locks [UPDLOCK, READPAST in SQL Server or FOR UPDATE SKIP LOCKED in PostgreSQL]. Pod A locks fifty rows and processes them while Pod B skips those locked rows and grabs the next fifty.

**📊 Quick comparison**
| Relay Method | Delay | Database Load | Setup Effort |
| :--- | :--- | :--- | :--- |
| Simple Polling | 1 to 5 seconds | Regular SELECT queries | Very easy |
| Polling + SKIP LOCKED | Under 1 second | Light indexed reads | Medium |
| Change Data Capture | Under 100 ms | Zero SELECT query load | Needs Debezium setup |

**🔬 Under the hood (optional)**
Tools like Debezium use Change Data Capture to watch the database's internal Write-Ahead Log (PostgreSQL) or Transaction Log (SQL Server). Because it reads the log stream directly instead of running `SELECT * FROM Outbox` every second, it adds almost zero query load to your database.

---

## Q8: What is an idempotent consumer, and why is message deduplication required?
*Commonly asked at: Swiggy, Paytm, Zepto, Infosys*

**⚡ One-line answer**
**Idempotent consumer** means a message handler that safely ignores duplicate deliveries so running twice never double-charges a customer.

**🗣️ Spoken answer (30–45 seconds)**
Brokers like Kafka give **at-least-once delivery**, so duplicate messages arrive during retries. Without protection, a duplicate payment message would charge a customer twice. An **idempotent consumer** gives the exact same result whether run once or twice. We store each handled **idempotency key** inside a **deduplication inbox** table. For ultra-fast checks, teams also use a **distributed cache** like Redis. Before running logic, the consumer checks that ID and skips duplicates.

**🎯 Terms the interviewer listens for**
- ⭐ **Idempotent consumer**: Handler producing the exact same result despite duplicate messages
- ⭐ **At-least-once delivery**: Broker guarantee that never drops messages, allowing occasional duplicates
- ⭐ **Deduplication inbox**: Table storing processed message IDs to block duplicate runs
- **Idempotency key**: Unique ID per request or message used to spot repeats
- **Natural key**: Unique domain value like OrderId enforced by DB index
- **Distributed cache**: Fast Redis store checking message IDs before hitting SQL

**🧠 Memory hook**
An elevator call button; pressing it ten times lights the button once and brings only one elevator to your floor.

**💻 Code**
```csharp
// ❌ Bad: duplicate message charges the customer twice
public async Task HandleAsync(OrderPlaced msg) => await _billing.ChargeAsync(msg);

// ✅ Good: check Inbox table before charging
public async Task HandleAsync(OrderPlaced msg, AppDbContext db, CancellationToken ct) {
    var seen = await db.Inbox.AnyAsync(x => x.MessageId == msg.Id, ct);
    if (seen) return; // Already processed, skip safely
    await _billing.ChargeAsync(msg);
    db.Inbox.Add(new InboxRecord(msg.Id));
    await db.SaveChangesAsync(ct);
}
```

**⚠️ Likely follow-up**
*Q: What if checking a SQL inbox table is too slow under heavy traffic?*
A: Check a fast in-memory key first [Redis SET with NX and expiry]. Only the first worker gets `true` and runs the logic; duplicates get `false` in under a millisecond and exit. Keep a unique DB index as a safety net.

**📊 Quick comparison**
| Deduplication Method | Speed | Safety | Best For |
| :--- | :--- | :--- | :--- |
| SQL Inbox Table | 5 to 15 ms | Full ACID guarantee | Payments and billing |
| Redis SET NX | Under 1 ms | Fast memory cache | Webhooks and clicks |
| DB Unique Index | Zero extra step | Built into table | User signups and orders |

**🔬 Under the hood (optional)**
In production, simply checking `AnyAsync` first can race if two identical messages arrive at the exact same millisecond. The bulletproof fix is putting a `UNIQUE` constraint on `MessageId` in the same transaction as your business write; SQL throws error `2627` (SQL Server) or `23505` (PostgreSQL) on duplicates, which you catch and safely acknowledge.

---

## Q9: What is CQRS (Command Query Responsibility Segregation)?
*Commonly asked at: Wells Fargo, EPAM, LTIMindtree, Nagarro*

**⚡ One-line answer**
**CQRS** means separating write actions from read queries so both sides can use simpler models and scale independently.

**🗣️ Spoken answer (30–45 seconds)**
**CQRS** splits your app into one write path and one read path. A **command** changes system state, like PlaceOrder, using strict business validation. A **query** only reads data for screens without changing anything. Instead of slow joins on live tables, reads hit a **materialized view**. Events keep that flat read view updated after a slight delay, called **eventual consistency**. Splitting both paths lets read servers and write servers scale separately.

**🎯 Terms the interviewer listens for**
- ⭐ **CQRS**: Splitting write commands from read queries into separate paths
- ⭐ **Command**: Request that changes state, like PlaceOrder or CancelOrder
- ⭐ **Query**: Read-only request fetching screen data without changing anything
- **Materialized view**: Pre-built flat read table avoiding slow runtime SQL joins
- **Eventual consistency**: Short delay before a write shows up on read views
- **Asymmetric scaling**: Adding more read servers without scaling write databases

**🧠 Memory hook**
A newspaper office; ten reporters write and verify stories in the back room, while millions of readers quickly read the pre-printed morning paper.

**💻 Code**
```csharp
// ❌ Heavy EF Core join slows live writes
var report = await _orderDbContext.Orders.Include(o => o.Items).ToListAsync();

// ✅ Command writes; Query reads flat view
public record CreateOrderCommand(Guid Id, decimal Amount) : IRequest<bool>;
public record GetOrderSummaryQuery(Guid Id) : IRequest<OrderSummaryDto>;

public async Task<OrderSummaryDto> Handle(GetOrderSummaryQuery q, IDbConnection db) =>
    await db.QuerySingleAsync<OrderSummaryDto>("SELECT * FROM OrderSummaries WHERE Id=@Id", q);
```

**⚠️ Likely follow-up**
*Q: Do I need two separate physical databases to use CQRS?*
A: No. You can use CQRS inside one database by separating write code (with EF Core validation) from read code (fast Dapper queries on SQL views or flat tables). Only add a second read database like Elasticsearch when read traffic truly demands it.

**📊 Quick comparison**
| Aspect | Write Side (Command) | Read Side (Query) |
| :--- | :--- | :--- |
| Job | Validate and save changes | Fetch data for screens |
| Table Shape | Clean normalized tables | Flat pre-joined tables |
| Consistency | Instant ACID save | Slight sync delay |
| Speed Focus | Safe transactions | Ultra-fast reads |
| .NET Tools | EF Core entities | Dapper or raw SQL |

**🔬 Under the hood (optional)**
EF Core tracks every object it loads in memory so it can detect edits later—which wastes CPU and memory on read-only screens. By separating the read path and using Dapper or `AsNoTracking()`, you skip change tracking and cut memory allocations dramatically on high-traffic endpoints.

---

## Q10: What is an API Gateway, and why do microservices place one at the network edge?
*Commonly asked at: Cognizant, Wipro, TCS, Capgemini*

**⚡ One-line answer**
**API gateway** means one single front door in front of all microservices that handles routing, login checks, and rate limits.

**🗣️ Spoken answer (30–45 seconds)**
Without an **API gateway**, clients would call dozens of internal services directly. An API gateway is a **reverse proxy**, acting as one front door. It forwards every incoming request to the right internal backend service. It handles **cross-cutting concerns** like auth checks and rate limits in one place. It also performs **TLS termination**, decrypting HTTPS traffic at the edge. Using the **BFF pattern**, gateways can shape responses for mobile or web.

**🎯 Terms the interviewer listens for**
- ⭐ **API gateway**: Single front door routing client traffic to backend microservices
- ⭐ **Reverse proxy**: Edge server forwarding incoming client calls to internal services
- ⭐ **Cross-cutting concerns**: Shared jobs like auth checks, rate limits, and logging
- **TLS termination**: Decrypting HTTPS at the gateway before internal routing
- **BFF pattern**: Separate gateway tailored for mobile vs web client needs
- **YARP**: Microsoft's fast .NET reverse proxy library for building gateways

**🧠 Memory hook**
An airport security gate; passengers check passports and clear security once at the front entrance before walking to their individual boarding gates.

**💻 Code**
```csharp
// ❌ Bad: browser calls internal service ports directly
// Frontend hits https://api.internal:5001/orders and :5002/users

// ✅ YARP API Gateway routes traffic cleanly
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddReverseProxy()
    .LoadFromConfig(builder.Configuration.GetSection("ReverseProxy"));
var app = builder.Build();
app.MapReverseProxy();
```

**⚠️ Likely follow-up**
*Q: What goes wrong if you put business logic inside the API Gateway?*
A: The gateway becomes a bottleneck [smart proxy anti-pattern] that every team has to update and redeploy together. Keep the gateway thin—only routing, auth checks, and rate limiting. Put all business rules inside the microservices themselves.

**📊 Quick comparison**
| Job | API Gateway | Microservice |
| :--- | :--- | :--- |
| Security | Checks JWT token validity | Checks user business permissions |
| Routing | Forwards URL to service | Runs business workflow |
| Throttling | Blocks abusive IP traffic | Enforces domain limits |
| Database | Stateless, zero database | Owns private database |
| Protocol | Public REST JSON | Fast internal gRPC |

**🔬 Under the hood (optional)**
In .NET, Microsoft YARP streams incoming HTTP request bytes directly from the client socket to the backend socket using `System.IO.Pipelines`. It avoids allocating giant temporary byte arrays in memory, keeping garbage collection pauses tiny under heavy traffic.

---

## Q11: Why do internal microservices use gRPC instead of REST?
*Commonly asked at: Swiggy, Morgan Stanley, Barclays, Walmart*

**⚡ One-line answer**
**gRPC** means a fast service-to-service framework sending tiny binary payloads over HTTP/2 instead of bulky JSON text.

**🗣️ Spoken answer (30–45 seconds)**
Web browsers use REST with JSON because every browser supports it. Inside the backend, microservices often choose **gRPC** for faster internal calls. Instead of bulky JSON text, gRPC sends tiny binary **Protocol Buffers**. That binary format cuts payload size and saves CPU parsing time. It also uses **HTTP/2 multiplexing**, running many parallel calls over one connection. Its **contract-first design** uses proto files to auto-generate typed client code.

**🎯 Terms the interviewer listens for**
- ⭐ **gRPC**: Fast RPC framework using HTTP/2 and binary Protocol Buffers
- ⭐ **Protocol Buffers**: Compact binary format that is smaller and faster than JSON
- ⭐ **HTTP/2 multiplexing**: Running many parallel calls over one single TCP connection
- **Contract-first design**: Defining request and response shapes in a `.proto` file
- **Head-of-line blocking**: Delay where one slow request stalls requests behind it
- **HPACK compression**: Shrinking repeated HTTP headers to save network bytes

**🧠 Memory hook**
REST is mailing full paper letters in envelopes; gRPC is two pilots talking in crisp, short radio codes over one open channel.

**💻 Code**
```csharp
// ❌ Slower: parses text JSON over HTTP
var response = await httpClient.GetAsync($"https://orders/api/{id}");
var order = await response.Content.ReadFromJsonAsync<OrderDto>();

// ✅ Faster internal call: binary gRPC over HTTP/2
var reply = await grpcClient.GetOrderAsync(new OrderRequest { Id = id });
```

**⚠️ Likely follow-up**
*Q: Why don't browsers talk directly to backend services using gRPC?*
A: Browsers do not expose low-level HTTP/2 frame controls needed by raw gRPC, so they would need a translation proxy [gRPC-Web]. Also, public APIs benefit from human-readable JSON, easy browser debugging, and standard HTTP caching.

**📊 Quick comparison**
| Metric | REST (JSON) | gRPC (Protobuf) |
| :--- | :--- | :--- |
| Format | Human-readable text JSON | Tiny binary bytes |
| Transport | HTTP/1.1 or HTTP/2 | Always HTTP/2 |
| Parallelism | Opens multiple connections | Multiplexes on one connection |
| Contract | Optional OpenAPI docs | Strict `.proto` schema file |
| Best For | Public web and mobile | Internal microservice calls |

**🔬 Under the hood (optional)**
JSON sends field names like `"customerId"` as text on every single message. Protocol Buffers replace field names with tiny numeric tags (1, 2, 3) and pack numbers into minimal bytes, shrinking payloads by 3x–10x and cutting CPU serialization time.

---

## Q12: What is the Circuit Breaker pattern, and what are its three operational states?
*Commonly asked at: Wells Fargo, Infosys, Capgemini, Accenture*

**⚡ One-line answer**
**Circuit breaker** means stopping calls to a failing downstream service immediately so one slow dependency cannot crash your whole system.

**🗣️ Spoken answer (30–45 seconds)**
When Payments hangs, waiting threads pile up and cause a **cascading failure**. A **circuit breaker** prevents this by failing fast like a trip switch. Normally it stays in **closed state**, letting requests pass while counting errors. When errors spike, it trips to **open state**, rejecting calls immediately. This protects caller thread pools from hanging on long network timeouts. After a cooldown, **half-open state** tests a few calls for recovery.

**🎯 Terms the interviewer listens for**
- ⭐ **Circuit breaker**: Safety switch stopping calls to a broken downstream service
- ⭐ **Closed state**: Normal state letting traffic flow while counting errors
- ⭐ **Open state**: Tripped state failing calls instantly without hitting the network
- **Half-open state**: Cooldown trial state testing a few calls for recovery
- **Cascading failure**: One slow service exhausting threads and crashing upstream callers
- **Fail-fast**: Returning an error in microseconds instead of waiting on timeouts

**🧠 Memory hook**
A home MCB electrical trip switch; when there is a short circuit, it trips open immediately so the whole house does not catch fire.

**💻 Code**
```csharp
// ❌ Threads wait 30s while Payments is down
var res = await httpClient.GetAsync("https://slow-service/api");

// ✅ Polly v8 circuit breaker fails fast
var pipeline = new ResiliencePipelineBuilder()
    .AddCircuitBreaker(new HttpCircuitBreakerStrategyOptions {
        FailureRatio = 0.5,
        SamplingDuration = TimeSpan.FromSeconds(10),
        BreakDuration = TimeSpan.FromSeconds(30)
    }).Build();
await pipeline.ExecuteAsync(async token => await httpClient.GetAsync(url, token));
```

**⚠️ Likely follow-up**
*Q: How is a Circuit Breaker different from a Retry policy?*
A: Retries repeat a failed call hoping a tiny network blip passes. If a service is completely down, retries just hammer it harder [retry storm]. A Circuit Breaker detects ongoing failure and pauses all calls so the broken service can recover.

**📊 Quick comparison**
| Breaker State | Calls Allowed? | What Happens | Moves To Next State When |
| :--- | :--- | :--- | :--- |
| Closed | Yes, all calls | Runs call, counts failures | Error rate passes limit |
| Open | No, blocked | Fails immediately in memory | Cooldown timer expires |
| Half-Open | Few test calls | Checks if service recovered | Tests pass -> Closed |

**🔬 Under the hood (optional)**
Libraries like Polly count failures over a sliding time window using fast lock-free counters. Once tripped to Open, it simply saves a wake-up timestamp in memory. Incoming threads check that timestamp in nanoseconds and throw `BrokenCircuitException` without opening any socket.

---

## Q13: What is distributed tracing, and how does OpenTelemetry trace requests across services?
*Commonly asked at: Swiggy, JPMorgan, Nagarro, EPAM*

**⚡ One-line answer**
**Distributed tracing** means tagging a request with one global ID so you can follow its journey across every microservice.

**🗣️ Spoken answer (30–45 seconds)**
When checkout hops across five microservices, searching separate logs is painful. **Distributed tracing** solves this by assigning one global **Trace ID** at ingress. As calls move across services, **context propagation** passes that ID in headers. Each service records its own step duration under a **Span ID**. **OpenTelemetry** collects these linked spans and exports them to Jaeger. Engineers view one timeline to spot which service failed or slowed down.

**🎯 Terms the interviewer listens for**
- ⭐ **Distributed tracing**: Following one user request across multiple separate microservices
- ⭐ **Trace ID**: Single global ID linking every step of one request
- ⭐ **Span ID**: ID measuring one specific step inside one service
- **Context propagation**: Passing the Trace ID forward in HTTP or message headers
- **OpenTelemetry**: Standard open-source library collecting traces, metrics, and logs
- **W3C Trace Context**: Standard HTTP header format (`traceparent`) carrying trace IDs

**🧠 Memory hook**
A courier parcel tracking number; the box keeps one tracking number from Mumbai to Delhi while each warehouse stamps its own checkpoint scan.

**💻 Code**
```csharp
// ❌ Bad: logs cannot be linked across services
_logger.LogInformation("Processing payment for order {OrderId}", orderId);

// ✅ Good: OpenTelemetry attaches W3C traceparent headers automatically
builder.Services.AddOpenTelemetry()
    .WithTracing(tracing => tracing
        .AddAspNetCoreInstrumentation()
        .AddHttpClientInstrumentation()
        .AddOtlpExporter());
```

**⚠️ Likely follow-up**
*Q: What is the difference between a Trace ID and a Span ID?*
A: A Trace ID tracks the entire end-to-end trip across all services, from clicking Buy to the final response. A Span ID tracks just one single leg inside that trip—such as one HTTP call or one SQL query—with its start and end time.

**📊 Quick comparison**
| Concept | Scope | Created Where | Purpose |
| :--- | :--- | :--- | :--- |
| Trace ID | Whole user journey | First API Gateway hop | Ties all service logs together |
| Span ID | One single operation | Start of each step | Measures time of one step |
| traceparent | W3C HTTP header | Outgoing HTTP call | Carries IDs to next service |
| Baggage | Key-value metadata | Calling service | Shares small tags like TenantId |

**🔬 Under the hood (optional)**
ASP.NET Core and `HttpClient` natively understand the W3C `traceparent` header, which looks like `00-<32-char-TraceId>-<16-char-SpanId>-01`. When Service A calls Service B, .NET injects that header automatically, and Service B creates a child span linked to the same Trace ID.

---

## Q14: How does an end-to-end checkout flow handle inventory, payment, and failure?
*Commonly asked at: Flipkart, Swiggy, Wells Fargo, Walmart*

**⚡ One-line answer**
**Saga orchestrator** means a central coordinator running checkout steps in order and undoing earlier steps if payment or shipping fails.

**🗣️ Spoken answer (30–45 seconds)**
When a user clicks Buy, the API Gateway checks their token and forwards the request to Orders. Orders saves the order in a **semantic state** like Pending and starts a **Saga orchestrator**. First, the orchestrator asks Inventory to reserve the item. Next, it asks Payments to charge the card. If payment fails, it triggers a **compensating transaction** to release the reserved stock and marks the order Cancelled. An **idempotent consumer** and **transactional outbox** keep retries and events safe.

**🎯 Terms the interviewer listens for**
- ⭐ **Saga orchestrator**: Central coordinator running multi-service steps and undo logic
- ⭐ **Compensating transaction**: Undo step reversing an earlier committed action on failure
- ⭐ **Semantic state**: Clear business status like Pending, Paid, or Cancelled
- **Idempotent consumer**: Safely ignoring duplicate retry requests without double-charging
- **Transactional outbox**: Saving order state and outgoing events in one commit
- **Dead-letter queue**: Side queue holding stuck failed messages for manual inspection

**🧠 Memory hook**
A wedding planner booking the hall, caterer, and photographer; if the caterer cancels last minute, the planner immediately cancels and refunds the other bookings.

**💻 Code**
```csharp
// ❌ Stock stays stuck if payment fails
await _inventory.ReserveAsync(orderId);
await _payment.ChargeAsync(orderId); // Fails, stock never released!

// ✅ Orchestrator releases stock on payment failure
if (!await _payment.ChargeAsync(orderId, ct)) {
    await _inventory.ReleaseStockAsync(orderId, ct);
    await _orderRepo.MarkCancelledAsync(orderId, ct);
}
```

**⚠️ Likely follow-up**
*Q: How do you stop overselling the last item during a flash sale?*
A: Track stock in a fast atomic cache first [Redis DECR]. Subtract 1 atomically before starting checkout; if the count drops below zero, reject right at the gateway in one millisecond without hitting SQL or Payments.

**📊 Quick comparison**
| Checkout Step | Happy Path Action | Undo Action on Failure |
| :--- | :--- | :--- |
| 1. Order Service | Save order as Pending | Mark order as Cancelled |
| 2. Inventory Service | Reserve item quantity | Release reserved stock |
| 3. Payment Service | Charge card or UPI | Issue customer refund |
| 4. Shipping Service | Book courier pickup | Cancel courier pickup |

**🔬 Under the hood (optional)**
Under heavy flash-sale load, checkout APIs accept the order into Kafka (partitioned by Customer or Item ID) and immediately return `202 Accepted` ("Processing your order"). Background workers process each partition sequentially, preventing database lock pileups and race conditions.
"""

out_path = os.path.join(WORKSPACE_DIR, "04_Microservices_Basic_Interview.md")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Wrote {out_path}")
b_errs, q_errs = validate_file(out_path)
print(f"Validation result: {b_errs} banned errors, {q_errs} question errors")
