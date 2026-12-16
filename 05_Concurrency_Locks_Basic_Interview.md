# 05. Concurrency, Locks & Event-Driven Systems: Basic Interview & Screening Guide

> **Target Audience:** Engineers preparing for technical screening rounds, Round 1 interviews, and everyday revision.  
> **Standard:** Plain, speakable English first — understand the problem in 10 seconds, picture the everyday analogy, and say the exact interview keywords naturally.

---

# Table of Contents

- [The 60-Second Big Picture (Read This First)](#the-60-second-big-picture-read-this-first)
- [Part 1: Core Concurrency, Distributed Locks & Event-Driven Topics](#part-1-core-concurrency-distributed-locks--event-driven-topics)
  - [1.0 Pitching Concurrency in Interviews: The Problem-Solver Mindset](#10-pitching-concurrency-in-interviews-the-problem-solver-mindset)
  - [2.1 The Classic lock(obj) Trap in Asynchronous C#](#21-the-classic-lockobj-trap-in-asynchronous-c)
  - [2.2 Keyed In-Process Async Locking (Entity-Level Synchronization)](#22-keyed-in-process-async-locking-entity-level-synchronization)
  - [3.0 Distributed Race Conditions: Why In-Process Locks Fail Across Pods](#30-distributed-race-conditions-why-in-process-locks-fail-across-pods)
  - [3.1 Distributed Lock 1: Azure Blob Lease](#31-distributed-lock-1-azure-blob-lease)
  - [3.2 Distributed Lock 2: Redis Redlock Algorithm](#32-distributed-lock-2-redis-redlock-algorithm)
  - [3.3 Distributed Lock 3: SQL Server Application Locks (sp_getapplock)](#33-distributed-lock-3-sql-server-application-locks-sp_getapplock)
  - [4.1 Message Brokers: Out-of-Order Message Processing & FIFO Sessions](#41-message-brokers-out-of-order-message-processing--fifo-sessions)
  - [4.2 Message Brokers: At-Least-Once Delivery & Duplicate Messages](#42-message-brokers-at-least-once-delivery--duplicate-messages)
  - [4.3 Message Brokers: The Dual-Write Problem & Transactional Outbox](#43-message-brokers-the-dual-write-problem--transactional-outbox)
  - [4.4 Message Brokers: Poison Messages, Cascading Crashes & DLQs](#44-message-brokers-poison-messages-cascading-crashes--dlqs)
  - [5.1 Azure Cosmos DB: HTTP 429 RequestRateTooLarge & RU Throttling](#51-azure-cosmos-db-http-429-requestratetoolarge--ru-throttling)
  - [5.2 Azure Cosmos DB: Optimistic Concurrency Control (OCC) with ETags](#52-azure-cosmos-db-optimistic-concurrency-control-occ-with-etags)
  - [6.1 Azure Blob Storage: Memory Spikes & LOH Fragmentation on Uploads](#61-azure-blob-storage-memory-spikes--loh-fragmentation-on-uploads)
  - [6.2 Azure Blob Storage: Orphaned Blobs on Failed Operations](#62-azure-blob-storage-orphaned-blobs-on-failed-operations)
  - [7.1 SQL Server: Fixing Cyclic Deadlocks with UPDLOCK, ROWLOCK](#71-sql-server-fixing-cyclic-deadlocks-with-updlock-rowlock)
  - [7.2 SQL Server: Lock Escalation from Row Lock to Table Lock](#72-sql-server-lock-escalation-from-row-lock-to-table-lock)
- [Part 2: Top 15 Basic Interview Questions & Direct Answers](#part-2-top-15-basic-interview-questions--direct-answers)
  - [Q1: Why would you choose SemaphoreSlim instead of lock in modern C#?](#q1-why-would-you-choose-semaphoreslim-instead-of-lock-in-modern-c)
  - [Q2: How do you prevent race conditions when ten pods process the same customer webhook?](#q2-how-do-you-prevent-race-conditions-when-ten-pods-process-the-same-customer-webhook)
  - [Q3: What is the Transactional Outbox Pattern and why is it needed in event-driven systems?](#q3-what-is-the-transactional-outbox-pattern-and-why-is-it-needed-in-event-driven-systems)
  - [Q4: How do you make an event consumer truly idempotent?](#q4-how-do-you-make-an-event-consumer-truly-idempotent)
  - [Q5: How do you troubleshoot and fix Cosmos DB 429 RequestRateTooLarge errors?](#q5-how-do-you-troubleshoot-and-fix-cosmos-db-429-requestratetoolarge-errors)
  - [Q6: How do you detect and fix deadlocks in SQL Server from a microservice perspective?](#q6-how-do-you-detect-and-fix-deadlocks-in-sql-server-from-a-microservice-perspective)
  - [Q7: What is the difference between Azure Service Bus Sessions and standard Queues?](#q7-what-is-the-difference-between-azure-service-bus-sessions-and-standard-queues)
  - [Q8: How do you prevent a memory leak when using ConcurrentDictionary for keyed locking?](#q8-how-do-you-prevent-a-memory-leak-when-using-concurrentdictionary-for-keyed-locking)
  - [Q9: When would you use an Azure Blob Lease as a distributed lock instead of Redis?](#q9-when-would-you-use-an-azure-blob-lease-as-a-distributed-lock-instead-of-redis)
  - [Q10: Explain how Cosmos DB Change Feed handles consumer concurrency across multiple worker instances.](#q10-explain-how-cosmos-db-change-feed-handles-consumer-concurrency-across-multiple-worker-instances)
  - [Q11: How do you implement distributed transactions across microservices without Two-Phase Commit?](#q11-how-do-you-implement-distributed-transactions-across-microservices-without-two-phase-commit)
  - [Q12: How do you handle database connection drops or failovers during an active transaction in EF Core?](#q12-how-do-you-handle-database-connection-drops-or-failovers-during-an-active-transaction-in-ef-core)
  - [Q13: How do you implement backpressure in a high-throughput event consumer?](#q13-how-do-you-implement-backpressure-in-a-high-throughput-event-consumer)
  - [Q14: What is the difference between Pessimistic Locking and Optimistic Locking, and when do you choose which?](#q14-what-is-the-difference-between-pessimistic-locking-and-optimistic-locking-and-when-do-you-choose-which)
  - [Q15: How do you debug a production distributed race condition that only appears under heavy load?](#q15-how-do-you-debug-a-production-distributed-race-condition-that-only-appears-under-heavy-load)

---

# The 60-Second Big Picture (Read This First)

**Concurrency** simply means two users, threads, or servers trying to touch the **same data at the exact same moment**. Without locks or safety checks, two requests both read ₹10,000, both withdraw ₹10,000, and the bank loses money.

Everything in this module boils down to four simple layers:

| Layer | Problem | Plain-English Fix |
| :--- | :--- | :--- |
| **1. Inside One Server (2.1–2.2, Q1, Q8)** | `lock(obj)` cannot use `await` and blocks threads. | Use `SemaphoreSlim.WaitAsync()`, and lock per user ID (`ConcurrentDictionary`), not globally. |
| **2. Across Many Pods (3.0–3.3, Q2, Q9)** | Pod 1 cannot see Pod 2's RAM locks. | Put the lock outside in **Redis**, **SQL (`sp_getapplock`)**, or **Azure Blob Lease**. |
| **3. Queues & Cloud DBs (4.1–6.2, Q3–Q5, Q7, Q10–Q13)** | Messages arrive out of order, twice, or crash pods. | Use **Sessions** for order, **Inbox IDs** for duplicates, **Outbox** for lost events, **DLQ** for bad messages, **ETags** for Cosmos, and **Streams** for Blobs. |
| **4. SQL Server Locks (7.1–7.2, Q6, Q14–Q15)** | Two queries deadlock or lock an entire table. | Use `UPDLOCK, ROWLOCK` on reads before updates, keep batches under 5,000 rows, or use `rowversion`. |

> **Study tip:** Part 1 teaches each building block with a daily-life story. Part 2 gives you crisp 30-second answers for the exact 15 questions interviewers ask from Part 1.

---

# Part 1: Core Concurrency, Distributed Locks & Event-Driven Topics

---

## 1.0 Pitching Concurrency in Interviews: The Problem-Solver Mindset

**⚡ One-line answer**
**Financial correctness** means using concurrency controls so two simultaneous requests never double-spend money or corrupt data.

**🗣️ Spoken answer (30–45 seconds)**
In interviews, I treat concurrency as **financial correctness**—protecting real money and data when two requests collide. A **race condition** happens when two pods edit the same account at the same millisecond without a lock. We stop double-charging using **idempotency**, so running the same payment twice produces the exact same result as once. In my project, pairing idempotency keys with database constraints stopped duplicate payment charges during network retries.

**🧠 Memory hook**
  * Imagine a **joint bank account with two debit cards (Husband & Wife)**:
    * The account has ₹10,000.
    * At 12:00:00 PM, both insert their cards into two different ATMs and withdraw ₹10,000 at the exact same second.
    * Without locking, both ATMs see ₹10,000 and dispense ₹20,000 total! Concurrency control ensures only one withdrawal succeeds.

**🔬 Under the hood**
  Junior developers think concurrency means `lock (obj)` on one laptop. Production apps run across 20 Kubernetes pods, so locks need auto-expiring timers (so crashes don't freeze the app) and consumer inbox tables (so retried messages never double-bill).

**🎯 Terms the interviewer listens for**
- ⭐ **Financial correctness**: Stopping double-spending and corrupted balances under heavy traffic
- ⭐ **Race condition**: Two threads or pods colliding on the same data
- ⭐ **Idempotency**: Repeating a request safely without repeating the side effect
- **Distributed state**: Shared data touched by many separate server pods
- **Double-spending**: Bug where the same money is withdrawn twice concurrently
- **Zero-data-loss pipeline**: Messaging flow that never drops or loses paid orders

**⚠️ Likely follow-up**
  Whenever an interviewer asks about high traffic or flash sales, mention duplicate requests early and explain how you guarantee idempotency.

---

## 2.1 The Classic lock(obj) Trap in Asynchronous C#

**⚡ One-line answer**
**Thread affinity** means C# `lock` ties to one OS thread, so using `await` inside `lock` causes compiler error CS1996.

**🗣️ Spoken answer (30–45 seconds)**
C#'s `lock` is syntactic sugar over `Monitor.Enter`/`Exit` in a `try-finally` block, which enforces **thread affinity**—the exact same thread that enters must exit. Because `await` can resume on a different ThreadPool thread, C# blocks `await` inside `lock` with **compiler error CS1996**. Using synchronous locks in async APIs also causes **ThreadPool starvation**. Instead, use **SemaphoreSlim.WaitAsync()**, which frees the thread while waiting (reserve `Monitor` for sync timeouts/`Wait`/`Pulse`).

**🧠 Memory hook**
  * Think of a **single-stall public restroom**:
    * **`lock`:** You lock the door and stand inside waiting for a plumber to arrive from another city. Nobody else can work, and the line blocks the hallway.
    * **`SemaphoreSlim.WaitAsync()`:** You take a digital token and wait in the lounge. Your thread is free to serve other users until your buzzer rings.

**🔬 Under the hood**
  When your code hits `await`, the current thread returns to the ThreadPool. When the database or HTTP call finishes, *any* free thread resumes the method. If `lock` were allowed, Thread B would try to unlock Thread A's lock and crash. `SemaphoreSlim` tracks a simple counter instead of a thread ID, so any thread can safely call `Release()`.

**🎯 Terms the interviewer listens for**
- ⭐ **Thread affinity**: Lock tied strictly to the exact thread that acquired it
- ⭐ **Compiler error CS1996**: C# compile error blocking `await` inside a `lock`
- ⭐ **SemaphoreSlim.WaitAsync()**: Async lock that frees the thread while waiting
- **ThreadPool starvation**: All worker threads stuck waiting, causing API timeouts
- **Monitor.Enter**: Underlying CLR lock used by C#'s `lock` keyword
- **Non-blocking synchronization**: Waiting for a lock without tying up an OS thread

**⚠️ Likely follow-up**
  Always replace `lock (obj)` with `await semaphore.WaitAsync()` in async methods, and always put `semaphore.Release()` inside a `finally` block.

---

## 2.2 Keyed In-Process Async Locking (Entity-Level Synchronization)

**⚡ One-line answer**
**Keyed in-process locking** uses a `ConcurrentDictionary<string, SemaphoreSlim>` to lock per user or order ID instead of blocking everyone.

**🗣️ Spoken answer (30–45 seconds)**
Putting one global lock on an API forces every user to stand in one single line. **Keyed in-process locking** gives **entity-level synchronization**, storing one `SemaphoreSlim` per customer ID inside a **ConcurrentDictionary**. That unlocks **throughput scalability**: Alice's requests run one by one while Bob's run in parallel. To prevent a **semaphore memory leak**, we track waiters with **reference counting** and remove idle entries. This eliminated cart race conditions without slowing down other users.

**🧠 Memory hook**
  * Think of a **bank with 50 safe deposit lockers**:
    * **Global Lock:** Locking the bank's main front gate whenever one person opens their locker. Only 1 customer gets served per hour!
    * **Keyed Lock:** Each locker has its own key. Alice opens locker #12 at the same time Bob opens locker #45.

**🔬 Under the hood**
  If 10,000 customers update carts at once, one global `SemaphoreSlim` makes all 10,000 wait in one queue. Keyed locking indexes semaphores by `CustomerId`, so only duplicate clicks from the *same* customer wait. Unused semaphores must be cleaned up when their waiter count drops to zero so RAM doesn't grow forever.

**🎯 Terms the interviewer listens for**
- ⭐ **Keyed in-process locking**: Locking per entity ID using a semaphore dictionary
- ⭐ **Entity-level synchronization**: Blocking only colliding IDs while letting others run freely
- ⭐ **Throughput scalability**: Serving thousands of independent users at the same time
- **Semaphore memory leak**: Abandoned semaphores piling up in RAM forever
- **ConcurrentDictionary**: Thread-safe dictionary holding one semaphore per entity ID
- **Reference counting**: Counting active waiters so idle locks can be removed

**⚠️ Likely follow-up**
  Clean up keyed locks using reference counting or an expiring memory cache once no requests are waiting on that ID.

---

## 3.0 Distributed Race Conditions: Why In-Process Locks Fail Across Pods

**⚡ One-line answer**
**Process isolation** means `lock` and `SemaphoreSlim` only work inside one container's RAM, so multiple pods need a shared distributed lock.

**🗣️ Spoken answer (30–45 seconds)**
`SemaphoreSlim` only lives inside a single container's local memory. Under **horizontal scaling**, a **load balancer** spreads traffic across many Kubernetes pods. Because of **process isolation**, Pod 1 cannot see Pod 2's memory locks. If two webhooks for the same order hit Pod 1 and Pod 2 together, both pass local locks and cause a **distributed race condition**. We fix this with a shared **distributed lock** in Redis or SQL Server.

**🧠 Memory hook**
  * Think of **two separate branch offices of a bank**:
    * Branch A (Pod 1) puts a sticky note on its desk: "Account 5 is busy."
    * Branch B (Pod 2) in another city cannot see that sticky note!
    * Branch B lets Account 5 withdraw too. They need one shared central registry (**Distributed Lock**) so both branches check the same lock.

**🔬 Under the hood**
  When two identical payment webhooks arrive together, the load balancer sends one to Pod A and one to Pod B. Each pod grabs its own local `SemaphoreSlim`, both see `"Unpaid"`, and both charge the card. Putting the lock in an external shared store (Redis, SQL Server, or Azure Blob Storage) forces Pod B to wait or skip.

**🎯 Terms the interviewer listens for**
- ⭐ **Process isolation**: One container cannot read or share another container's RAM
- ⭐ **Horizontal scaling**: Running multiple pod replicas behind a load balancer
- ⭐ **Distributed race condition**: Two pods colliding on the same record at once
- **Distributed lock**: Shared lock stored outside pods in Redis or SQL
- **Load balancer**: Router sending incoming requests across different pods
- **Split-brain defect**: Two pods editing the same data because coordination failed

**⚠️ Likely follow-up**
  Never trust in-memory locks across multi-pod deployments unless requests for the same ID are pinned to one pod.

---

## 3.1 Distributed Lock 1: Azure Blob Lease

**⚡ One-line answer**
**Azure Blob Lease** is a cloud storage lock that auto-expires after 15 to 60 seconds so a crashed pod never freezes jobs.

**🗣️ Spoken answer (30–45 seconds)**
An **Azure Blob Lease** creates an exclusive lock on a file in Azure Storage without needing a Redis server. Each lock has a **lease duration** of 15 to 60 seconds, so if a pod crashes, Azure frees the lock automatically. If another pod tries to take the same lease, Azure returns **HTTP 412 Precondition Failed**. Using blob leases for **leader election** ensured only one pod ran nightly batch jobs with zero extra cost.

**🧠 Memory hook**
  * Think of a **hotel room electronic keycard with a 30-second timer**:
    * You swipe in and work inside the room.
    * Every 15 seconds, your phone extends the timer (`RenewAsync`).
    * If you drop your phone and faint (pod crashes), the lock opens automatically after 30 seconds so staff aren't locked out forever!

**🔬 Under the hood**
  A pod calls `AcquireAsync(TimeSpan.FromSeconds(30))`. Other pods get HTTP 412 and skip the job. While working, a background timer calls `RenewAsync()` every 10 seconds, and `ReleaseAsync()` frees it at the end. If the pod dies mid-job, the 30-second timer guarantees recovery.

**🎯 Terms the interviewer listens for**
- ⭐ **Azure Blob Lease**: Exclusive cloud-storage lock placed on an Azure blob
- ⭐ **Lease duration**: 15–60 second auto-expiry preventing permanent lockups
- ⭐ **HTTP 412 Precondition Failed**: Error returned when another pod already owns the lease
- **Leader election**: Picking one active worker pod among many replicas
- **Automatic expiration**: Cloud auto-unlocking if the holding pod crashes
- **RenewLeaseAsync**: Heartbeat call extending lease time for long jobs

**⚠️ Likely follow-up**
  Azure Blob Leases are great for low-frequency jobs like hourly cron tasks or leader election when you don't want to pay for Redis.

---

## 3.2 Distributed Lock 2: Redis Redlock Algorithm

**⚡ One-line answer**
**Redlock** is a fast Redis-based distributed lock using `SET NX PX` and safe ownership checks so pods never delete each other's locks.

**🗣️ Spoken answer (30–45 seconds)**
**Redis Redlock** provides sub-millisecond distributed locking across multiple pods. A pod grabs the lock using Redis's atomic **SET NX PX** command—creating the key only if missing (`NX`) with a millisecond timer (`PX`). To unlock safely, it runs an **atomic Lua script** checking that its own unique ID is still stored before deleting. Without that check, a slow pod whose lock expired could delete another pod's lock. Pairing it with a **fencing token** prevents stale writes.

**🧠 Memory hook**
  * Think of claiming a **parking spot with a numbered ticket**:
    * You put your numbered ticket on the spot (`SET NX`) with a 5-second timer (`PX 5000`).
    * When leaving, the sensor checks that the ticket still has *your exact number* before removing it, so you never tow away someone else's valid ticket!

**🔬 Under the hood**
  Running `SET lock:order1 my-guid NX PX 10000` is atomic in Redis. Why is plain `DEL` unsafe? If Pod A pauses for 12 seconds, its 10-second lock expires and Pod B grabs it. When Pod A wakes up and blindly runs `DEL`, it deletes Pod B's active lock! The Lua script compares `GET == my-guid` before running `DEL`.

**🎯 Terms the interviewer listens for**
- ⭐ **Redis Redlock**: Fast distributed lock across Redis with auto-expiry
- ⭐ **SET NX PX**: Atomic Redis command: set if missing, with millisecond TTL
- ⭐ **Atomic Lua script**: Server script verifying lock owner before deleting the key
- **Fencing token**: Increasing number letting the DB reject writes from paused pods
- **Clock drift**: Clock differences between servers affecting lock expiry timers
- **Lock renewal**: Extending lock TTL while a slow operation is still running

**⚠️ Likely follow-up**
  Use well-tested libraries like **Medallion.Threading.Redis** or **RedLock.net** instead of hand-rolling Lua scripts.

---

## 3.3 Distributed Lock 3: SQL Server Application Locks (sp_getapplock)

**⚡ One-line answer**
**sp_getapplock** lets you take a custom named lock directly inside SQL Server so you don't need Redis just for locking.

**🗣️ Spoken answer (30–45 seconds)**
If your service already uses SQL Server, **sp_getapplock** gives you distributed locking without buying or running Redis. You ask SQL Server for a named **application lock**—like `'Invoice_99'`—tied right to your transaction. You set a **lock timeout** so busy requests fail fast instead of hanging forever. Best of all, when your transaction commits, rolls back, or disconnects, SQL Server cleans it up via **session-level release**. This safely synced ERP ledger jobs across pods.

**🧠 Memory hook**
  * Think of using the **security guard already standing at your office door**:
    * You already pay for SQL Server.
    * Instead of installing a brand-new fingerprint scanner (Redis), you just hand the guard a token saying "Customer_123" until your transaction finishes!

**🔬 Under the hood**
  Calling `EXEC sp_getapplock @Resource = 'Invoice_99', @LockMode = 'Exclusive', @LockOwner = 'Transaction', @LockTimeout = 5000` puts a lightweight named lock in SQL Server's lock manager. Other pods calling it for `'Invoice_99'` wait up to 5 seconds or get `-1`. Because `@LockOwner = 'Transaction'`, a crashed pod automatically drops the lock on rollback.

**🎯 Terms the interviewer listens for**
- ⭐ **sp_getapplock**: SQL Server stored procedure creating custom named locks
- ⭐ **Application lock**: Named lock managed inside SQL Server's lock manager
- ⭐ **Lock timeout**: Max milliseconds to wait before returning `-1`
- **Session-level release**: Automatic cleanup when the transaction commits or drops
- **sp_releaseapplock**: Stored procedure to unlock session-scoped locks manually
- **Exclusive lock mode**: Mode blocking other pods from holding the same resource name

**⚠️ Likely follow-up**
  Always pass `@LockOwner = 'Transaction'` so SQL Server auto-releases the lock if your microservice crashes mid-request.

---

## 4.1 Message Brokers: Out-of-Order Message Processing & FIFO Sessions

**⚡ One-line answer**
**FIFO message sessions** attach a `SessionId` (like `OrderId`) so one consumer handles all events for that order strictly in order.

**🗣️ Spoken answer (30–45 seconds)**
With standard queues, **competing consumers** pull messages in parallel, causing **out-of-order processing**. For example, Pod B might run `OrderCancelled` before Pod A finishes `OrderCreated`. Azure Service Bus fixes this with **message sessions**. You tag related events with the same **SessionId** (like CustomerId). The broker gives one consumer an exclusive **session lock**, ensuring **strict FIFO order** per customer while other customers still run in parallel.

**🧠 Memory hook**
  * Think of **baking a cake**:
    * Step 1: Mix flour. Step 2: Bake. Step 3: Add icing.
    * If 3 chefs grab steps randomly, Chef 3 puts icing on dry flour while Chef 2 bakes an empty pan!
    * **FIFO Sessions:** Each cake stays on one belt handled step-by-step by one chef.

**🔬 Under the hood**
  When `OrderCreated` and `OrderCancelled` arrive milliseconds apart on a standard queue, two pods pick them up at the same time and race. Setting `SessionId = order.CustomerId` locks all messages for that customer to one pod at a time in exact arrival order, while 1,000 other customers still run across all pods in parallel.

**🎯 Terms the interviewer listens for**
- ⭐ **Message sessions**: Broker feature locking grouped messages to one consumer at a time
- ⭐ **SessionId**: Grouping key (like `OrderId`) keeping related events in order
- ⭐ **Strict FIFO order**: First-in, first-out guarantee for messages sharing a key
- **Out-of-order processing**: Later event running before an earlier event finished
- **Competing consumers**: Multiple worker pods pulling from the same queue concurrently
- **Session lock**: Exclusive broker lock keeping one session on one worker

**⚠️ Likely follow-up**
  Always set `SessionId` (Service Bus) or `PartitionKey` (Kafka) to `OrderId` or `CustomerId` whenever event order matters.

---

## 4.2 Message Brokers: At-Least-Once Delivery & Duplicate Messages

**⚡ One-line answer**
**At-least-once delivery** means brokers resend messages if an acknowledgement is lost, so consumers must safely ignore duplicates.

**🗣️ Spoken answer (30–45 seconds)**
Message brokers promise **at-least-once delivery** so messages are never lost. Never use AutoAck (a crash loses the message); use Manual ACK so if a consumer crashes before acknowledging, the broker redelivers **duplicate messages**. To prevent double-charging, build an **idempotent consumer**: inside one database transaction, insert the `MessageId` into a **deduplication table**. If it already exists, skip and ACK safely.

**🧠 Memory hook**
  * Think of a **Flipkart delivery person asking for an OTP**:
    * He hands you the box, asks for the OTP, and his phone battery dies before he taps "Delivered"!
    * Two hours later, another rider brings the exact same box.
    * You say, "I already got order #123 at 2 PM," and refuse the extra box—that is **Idempotency**!

**🔬 Under the hood**
  When a worker finishes charging $50 and sends `ACK` back to RabbitMQ or Kafka, a 100ms network blip can drop that `ACK`. The broker assumes the worker died and hands the same message to Pod B. Recording `MessageId` in a unique SQL table inside the same transaction stops Pod B from charging twice.

**🎯 Terms the interviewer listens for**
- ⭐ **At-least-once delivery**: Broker guarantee never to drop messages, even if duplicates occur
- ⭐ **Idempotent consumer**: Handler that produces the same result if run once or twice
- ⭐ **Deduplication table**: SQL table tracking processed `MessageId`s to skip repeats
- **Duplicate message**: Same event delivered again after a missed ACK or crash
- **Message ACK/NACK**: Signal telling the broker whether processing succeeded or failed
- **DeliveryCount**: Counter showing how many times a message was retried

**⚠️ Likely follow-up**
  Never assume "exactly-once delivery" out of the box—always deduplicate by `MessageId` inside your consumer's database transaction.

---

## 4.3 Message Brokers: The Dual-Write Problem & Transactional Outbox

**⚡ One-line answer**
**Dual-write problem** happens when saving to SQL and publishing to a broker separately, risking lost events if your app crashes between them.

**🗣️ Spoken answer (30–45 seconds)**
The **dual-write problem** occurs when your API saves an order to SQL and then publishes an event to Kafka. Because they are two separate servers, a **partial failure** can happen if your pod crashes right between those lines—leaving an order in SQL with no shipping event. The **Transactional Outbox pattern** saves both the Order row and an Outbox event row in one **atomic database transaction**. An **outbox publisher** then relays it reliably.

**🧠 Memory hook**
  * Think of **paying cash at a shop counter and waiting for an SMS receipt**:
    * The cashier puts your cash in the drawer, picks up the phone to message the warehouse, and the power goes out!
    * **Outbox Fix:** The cashier drops your cash AND a paper carbon-copy slip into the same locked drawer in one move. A runner empties the drawer later.

**🔬 Under the hood**
  If you write `await _db.SaveChangesAsync();` followed by `await _bus.PublishAsync(...)`, crashing between lines 1 and 2 loses the event forever. Flipping the order sends a phantom event if the DB write fails. Writing to an `Outbox` table in the same SQL transaction guarantees both commit or both roll back; a worker or Debezium CDC then publishes safely.

**🎯 Terms the interviewer listens for**
- ⭐ **Dual-write problem**: Writing to DB and broker separately without a shared commit
- ⭐ **Transactional Outbox pattern**: Saving domain rows and outgoing events in one DB commit
- ⭐ **Atomic database transaction**: Single SQL commit ensuring both rows save or neither does
- **Outbox publisher**: Worker or CDC reader forwarding saved outbox rows to Kafka
- **Partial failure**: One write succeeds while the second crashes
- **Two-Phase Commit (2PC)**: Heavy cross-system locking protocol avoided in modern cloud apps

**⚠️ Likely follow-up**
  Libraries like **MassTransit** and **Wolverine** include built-in Transactional Outbox support so you don't write the polling loop by hand.

---

## 4.4 Message Brokers: Poison Messages, Cascading Crashes & DLQs

**⚡ One-line answer**
**Dead-Letter Queue (DLQ)** is a side queue where brokers move broken messages after a few retries so they stop crashing your workers.

**🗣️ Spoken answer (30–45 seconds)**
A **poison message** is a message that always fails—like invalid JSON, bad data, or a wrong schema—crashing your consumer every time. If retried forever, it causes **cascading crashes** that block valid orders. Brokers stop this using a **MaxDeliveryCount** limit with **exponential backoff** retries. Once retries run out, the broker moves that message to a **Dead-Letter Queue (DLQ)** for later investigation.

**🧠 Memory hook**
  * Think of a **vending machine jammed by a fake coin**:
    * Someone drops a bent washer in; the machine tries to swallow it, jams, reboots, and jams again forever.
    * **DLQ Fix:** After 3 failed tries, the machine drops the bad coin into a "Reject Bin" (DLQ) and serves the next customer normally!

**🔬 Under the hood**
  When a consumer throws an unhandled `JsonException` or `NullReferenceException`, it NACKs the message. Without a retry cap, that single message burns all worker CPU in an infinite loop. Moving it to the DLQ after `MaxDeliveryCount` isolates the bug and triggers a **dead-letter alert** for engineers.

**🎯 Terms the interviewer listens for**
- ⭐ **Poison message**: Corrupt or buggy message that crashes consumers on every attempt
- ⭐ **Dead-Letter Queue (DLQ)**: Separate error queue holding failed messages after retries run out
- ⭐ **MaxDeliveryCount**: Max retry attempts before moving a message to the DLQ
- **Cascading crash**: One bad message repeatedly crashing all worker pods
- **Exponential backoff**: Waiting longer between each retry (e.g. 2s, 4s, 8s)
- **Dead-letter alert**: Monitoring alert firing when messages land in the DLQ

**⚠️ Likely follow-up**
  Always set up alerts on your Dead-Letter Queues in Azure Monitor or CloudWatch so broken payloads don't sit unnoticed.

---

## 5.1 Azure Cosmos DB: HTTP 429 RequestRateTooLarge & RU Throttling

**⚡ One-line answer**
**RU throttling** means Cosmos DB rejects requests with HTTP 429 when traffic exceeds provisioned Request Units, fixed by better partition keys and retries.

**🗣️ Spoken answer (30–45 seconds)**
Cosmos DB measures every read and write in **Request Units (RU/s)**. When traffic exceeds your budget in a second, Cosmos DB applies **RU throttling** and returns **HTTP 429 RequestRateTooLarge** with a **RetryAfterMs** wait header. Most 429s come from a **hot partition**, where a poor partition key sends all traffic to one physical server. Switching to high-cardinality partition keys and enabling SDK retries stopped our 429 spikes.

**🧠 Memory hook**
  * Think of an **all-you-can-eat buffet with a '1 plate per minute' rule**:
    * Rush up with 5 plates at once, and the chef yells "Wait 30 seconds!" (HTTP 429).
    * If 50 people crowd only the Biryani counter while the Salad counter sits empty, the Biryani chef collapses (**Hot Partition**) even though the kitchen has plenty of capacity!

**🔬 Under the hood**
  Cosmos DB splits your budget evenly across physical partitions. If you pick `Country = "India"` as your partition key and most users are in India, that one partition hits its RU ceiling and throws 429s while 9 other partitions sit idle. Using a spread-out key like `TenantId` or `CustomerId` spreads load evenly.

**🎯 Terms the interviewer listens for**
- ⭐ **RU throttling**: Rate-limiting requests when Cosmos DB RU budget runs out
- ⭐ **HTTP 429 RequestRateTooLarge**: Status code meaning Cosmos DB is temporarily overloaded
- ⭐ **RetryAfterMs**: Response header telling the client how long to wait
- **Request Units (RU/s)**: Cosmos DB capacity unit measuring CPU, memory, and disk work
- **Hot partition**: One partition getting overloaded because the partition key isn't spread out
- **Polly retry policy**: Client retry loop waiting and retrying safely after 429 errors

**⚠️ Likely follow-up**
  Set `MaxRetryAttemptsOnRateLimitedRequests = 9` in `CosmosClientOptions` so the C# SDK automatically waits and retries 429s.

---

## 5.2 Azure Cosmos DB: Optimistic Concurrency Control (OCC) with ETags

**⚡ One-line answer**
**Optimistic Concurrency Control (OCC)** uses document `_etag` version stamps in Cosmos DB to reject stale writes with HTTP 412 instead of locking rows.

**🗣️ Spoken answer (30–45 seconds)**
Cosmos DB avoids slow database locks by using **Optimistic Concurrency Control (OCC)**. Every document carries an automatic **_etag token** that changes whenever the document is saved. When updating a document, your code sends that ETag in an **If-Match header**. If another pod edited the document first, the ETags mismatch and Cosmos returns **HTTP 412 Precondition Failed**. Your code simply reloads the fresh document, reapplies the change, and retries.

**🧠 Memory hook**
  * Think of **booking a movie theater seat online**:
    * You open seat D12 while it is Version #5 (`_etag`).
    * Someone else pays 1 millisecond before you, turning seat D12 into Version #6.
    * When you click Pay with Version #5, the server checks `If-Match #5`, rejects it (`HTTP 412`), and says "Seat already taken!"

**🔬 Under the hood**
  You read `item` (with `item.ETag = "v5"`), modify it in C#, and save with `new ItemRequestOptions { IfMatchEtag = item.ETag }`. Cosmos DB checks `"v5"` atomically on the server. If someone else saved `"v6"` in between, your write fails with HTTP 412 instead of silently overwriting their edit.

**🎯 Terms the interviewer listens for**
- ⭐ **Optimistic Concurrency Control (OCC)**: Checking version tags on write instead of locking during reads
- ⭐ **_etag token**: Automatic version tag updated every time a Cosmos document changes
- ⭐ **HTTP 412 Precondition Failed**: Error returned when your ETag is outdated
- **If-Match header**: Request header carrying the version tag you expect to overwrite
- **Pessimistic lock avoidance**: Skipping read locks so distributed NoSQL scales cleanly
- **Concurrency retry loop**: Reloading fresh state and retrying when HTTP 412 happens

**⚠️ Likely follow-up**
  Use ETag OCC on shopping carts and wallet balances so two concurrent updates never silently overwrite each other.

---

## 6.1 Azure Blob Storage: Memory Spikes & LOH Fragmentation on Uploads

**⚡ One-line answer**
**LOH fragmentation** happens when loading big upload files into byte arrays, fixed by streaming `Request.Body` straight to Blob Storage.

**🗣️ Spoken answer (30–45 seconds)**
Reading whole uploaded files into `byte[]` or `MemoryStream` before saving to Azure Blob causes **LOH fragmentation**. Any buffer 85,000 bytes or larger lands on the **Large Object Heap (LOH)**, which isn't compacted automatically and triggers slow **Gen 2 GC pauses**. Instead, we use a **streaming upload**, passing `Request.Body` straight into `blobClient.UploadAsync(stream)` or renting small chunks from **ArrayPool<byte>**. This dropped our upload memory from gigabytes to megabytes.

**🧠 Memory hook**
  * Think of **drinking water from a tap**:
    * **Buffering (Crash):** Trying to pour 10,000 liters into your living room before taking one sip—your house floods!
    * **Streaming (Safe):** Using a garden hose to fill one glass at a time—zero flooding.

**🔬 Under the hood**
  If 50 users upload 100 MB videos at once into `MemoryStream`, your API tries to allocate 5 GB of RAM on the uncompacted LOH and crashes with `OutOfMemoryException`. Passing `Request.Body` straight to `blobClient.UploadAsync` lets the Azure SDK upload small 4 MB pooled chunks while keeping RAM flat.

**🎯 Terms the interviewer listens for**
- ⭐ **LOH fragmentation**: Memory holes left by allocating and freeing large byte buffers
- ⭐ **Large Object Heap (LOH)**: .NET heap for objects 85,000 bytes or bigger
- ⭐ **Streaming upload**: Sending request streams straight to cloud storage without buffering
- **ArrayPool<byte>**: Reusable byte buffer pool avoiding new allocations
- **Gen 2 GC pause**: Heavy garbage collection freezing threads to clean old memory
- **Block Blob staging**: Uploading large files in small numbered chunks

**⚠️ Likely follow-up**
  Never call `.ToArray()` or copy whole uploaded files into `MemoryStream` in a Web API; stream `HttpRequest.Body` directly.

---

## 6.2 Azure Blob Storage: Orphaned Blobs on Failed Operations

**⚡ One-line answer**
**Orphaned blobs** are cloud files left behind when a file upload succeeds but the SQL database save fails, wasting cloud storage.

**🗣️ Spoken answer (30–45 seconds)**
If your API uploads a PDF to Azure Blob first and the SQL insert fails next, that file becomes an **orphaned blob** sitting in storage forever. Because SQL and Blob Storage cannot share one transaction, they end up in an **inconsistent state**. We fix this using **staged blob uploads** or saving a `Pending` SQL row first, paired with an **outbox cleanup worker** or lifecycle rule that purges unconfirmed files after 24 hours.

**🧠 Memory hook**
  * Think of **airport long-term parking**:
    * You park your car in Lot B4 (upload blob), walk inside to buy your ticket, and your card declines (SQL fails)!
    * You take a cab home and forget the car—it sits in Lot B4 for years racking up parking fees!

**🔬 Under the hood**
  Either upload uncommitted blocks (which Azure auto-deletes after 7 days if never committed), or write `Status = Pending` to SQL first, tag the blob `status=temp`, and configure an Azure Blob Lifecycle rule to auto-delete unconfirmed temp blobs after 48 hours.

**🎯 Terms the interviewer listens for**
- ⭐ **Orphaned blob**: Unlinked file left in cloud storage after a failed DB save
- ⭐ **Inconsistent state**: Storage having files that the database knows nothing about
- ⭐ **Outbox cleanup worker**: Background job deleting unreferenced temp files
- **Soft delete**: Azure feature keeping deleted blobs briefly in case of mistakes
- **Staged blob upload**: Uploading uncommitted chunks that auto-expire if never finalized
- **Compensating delete**: Deleting the uploaded blob in a `catch` block on SQL failure

**⚠️ Likely follow-up**
  Add an Azure Blob Lifecycle Management rule to auto-delete blobs tagged `status=temp` after 48 hours.

---

## 7.1 SQL Server: Fixing Cyclic Deadlocks with UPDLOCK, ROWLOCK

**⚡ One-line answer**
**Cyclic deadlock** happens when two transactions read the same row first and then both try to update it, fixed by taking `UPDLOCK` upfront.

**🗣️ Spoken answer (30–45 seconds)**
A **cyclic deadlock** occurs when Transaction A and Transaction B both read the same row (Shared lock) and then both try to update it (Exclusive lock). Each waits for the other's read lock to clear, forcing SQL Server to kill one as the **deadlock victim** with **Error 1205**. Adding the **UPDLOCK table hint** (`WITH (UPDLOCK, ROWLOCK)`) takes an update lock during the initial read, making the second transaction wait cleanly upfront.

**🧠 Memory hook**
  * Think of **two cars meeting in the middle of a narrow one-lane bridge**:
    * Neither driver will reverse—both wait forever (**Deadlock**)!
    * Traffic police tow one car off the bridge (**Deadlock Victim**) so the other can pass.
    * **UPDLOCK Fix:** A red light at the bridge entrance holds Car B until Car A finishes crossing!

**🔬 Under the hood**
  Under `READ COMMITTED` (or repeatable reads), two transactions holding Shared (`S`) locks on Row 10 cannot upgrade to Exclusive (`X`) locks until the other drops its `S` lock—classic deadlock. `WITH (UPDLOCK, ROWLOCK)` grabs an Update (`U`) lock on the read itself. Only one transaction can hold a `U` lock on a row, so Transaction 2 waits politely at line 1.

**🎯 Terms the interviewer listens for**
- ⭐ **Cyclic deadlock**: Two queries stuck forever waiting on each other's locks
- ⭐ **Deadlock victim**: Transaction chosen and rolled back by SQL Server to break the tie
- ⭐ **UPDLOCK table hint**: Hint taking an update lock during read so writers queue cleanly
- **ROWLOCK table hint**: Hint asking SQL Server to lock only the row, not the whole page
- **Lock conversion**: Deadlock trigger when upgrading a read lock to a write lock
- **Error 1205**: SQL Server error code meaning your query was killed as deadlock victim

**⚠️ Likely follow-up**
  Whenever your code does "Read row, check balance, then Update row", add `WITH (UPDLOCK, ROWLOCK)` on the read query.

---

## 7.2 SQL Server: Lock Escalation from Row Lock to Table Lock

**⚡ One-line answer**
**Lock escalation** happens when a query locks over 5,000 rows, causing SQL Server to lock the entire table and freeze other users.

**🗣️ Spoken answer (30–45 seconds)**
Each row lock uses RAM, so when one `DELETE` or `UPDATE` grabs over 5,000 row locks, SQL Server triggers **lock escalation**. It replaces thousands of row locks with one big **table lock**, blocking every other user from reading or writing that table. This causes severe **lock contention** and API timeouts. We prevent this by running big cleanups in **batched updates** of 1,000 to 4,000 rows per loop.

**🧠 Memory hook**
  * Think of a **hotel manager with room keys**:
    * If 2 guests check in, he hands out 2 room keys (Row Locks).
    * If 5,000 guests arrive together, he refuses to carry 5,000 brass keys and just **locks the main hotel front door** (Table Lock)—blocking everyone else outside!

**🔬 Under the hood**
  Every lock in SQL Server costs ~96 bytes of memory. Around 5,000 locks on one table, SQL escalates to an exclusive table lock (`TABLOCKX`) to save memory. Deleting 100,000 old logs in one statement stalls your whole app; looping `DELETE TOP (2000)` in separate commits keeps lock counts safely under 5,000.

**🎯 Terms the interviewer listens for**
- ⭐ **Lock escalation**: SQL converting 5,000+ row locks into one full-table lock
- ⭐ **Table lock**: Lock freezing concurrent reads or writes on the entire table
- ⭐ **Lock contention**: Queries piling up waiting for another query's lock to finish
- **Batched updates**: Splitting huge updates or deletes into small 1,000–2,000 row chunks
- **Lock escalation threshold**: Default ~5,000 lock limit where SQL escalates
- **ALTER TABLE LOCK_ESCALATION**: Table option to change or disable escalation behavior

**⚠️ Likely follow-up**
  Never run `DELETE` or `UPDATE` on 50,000+ rows in one shot—loop with `TOP (2000)` inside small committed batches.


# Part 2: Top 15 Basic Interview Questions & Direct Answers

---

## Q1: Why would you choose SemaphoreSlim instead of lock in modern C#?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**SemaphoreSlim** supports `await` without freezing threads, whereas `lock` ties to one thread and triggers compiler error CS1996 with `await`.

**🗣️ Spoken answer (30–45 seconds)**
C#'s `lock` is syntactic sugar over `Monitor.Enter` / `Monitor.Exit`, enforcing **thread affinity**—the same thread must acquire and release it. Because `await` can resume on another thread, C# throws **compiler error CS1996** inside `lock`, and blocking synchronously causes **ThreadPool starvation**. Use `Monitor` directly only for sync `TryEnter` timeouts or `Wait`/`Pulse`; for async code, use **SemaphoreSlim.WaitAsync()** with `Release()` in `finally`.

**🎯 Terms the interviewer listens for**
- ⭐ **SemaphoreSlim.WaitAsync()**: Async wait method that yields the thread until free
- ⭐ **Thread affinity**: Rule forcing the exact acquiring thread to release the lock
- ⭐ **Compiler error CS1996**: C# compile error blocking `await` inside `lock`
- **ThreadPool starvation**: Worker threads stuck waiting, starving incoming requests
- **Monitor.Enter / Exit**: Synchronous CLR mechanism behind the `lock` keyword
- **Single-slot semaphore**: `SemaphoreSlim(1, 1)` acting like an async mutex

**🧠 Memory hook**
A fingerprint door lock only one guard can open versus a brass key token on a hook that any available guard can return.

**💻 Code**
```csharp
// ❌ Compiler Error CS1996: cannot await inside lock
lock (_gate) { await SaveToDatabaseAsync(data); }

// ✅ SemaphoreSlim works safely with async/await
await _semaphore.WaitAsync(ct);
try {
    await SaveToDatabaseAsync(data);
} finally {
    _semaphore.Release();
}
```

**⚠️ Likely follow-up**
*Q: What happens if an exception hits before `SemaphoreSlim.Release()` runs?*
A: Without a `finally` block, the count stays at zero forever and every later request hangs permanently [deadlock]. Always wrap `WaitAsync` in `try/finally` with a `CancellationToken`.

**📊 Quick comparison**
| Feature | C# lock (Monitor) | SemaphoreSlim |
| :--- | :--- | :--- |
| Async Support | Forbids `await` (CS1996) | Supports `await WaitAsync()` |
| Thread Affinity | Same thread must unlock | Any thread can unlock |
| Waiting Behavior | Blocks OS thread | Frees thread while waiting |
| Max Holders | Always 1 thread | Configurable N threads |
| Timeout Support | `Monitor.TryEnter` only | `WaitAsync(TimeSpan, ct)` |

**🔬 Under the hood (optional)**
`lock` marks the acquiring thread ID inside the object's SyncBlock header in CLR memory. `SemaphoreSlim` simply updates an integer counter using fast `Interlocked.CompareExchange` operations and queues async continuations without tying up an OS thread.

---

## Q2: How do you prevent race conditions when ten pods process the same customer webhook?
*Commonly asked at: PhonePe, Swiggy, Razorpay, Wells Fargo*

**⚡ One-line answer**
**Idempotency key** stored in a shared database or Redis lock prevents ten separate pods from processing the same webhook twice.

**🗣️ Spoken answer (30–45 seconds)**
In-memory locks only protect one pod, so ten Kubernetes pods cannot see each other's RAM locks. Instead, we build an **idempotent consumer** using a shared database or **distributed lock**. Every webhook carries a unique **idempotency key**. Before charging, the pod inserts that key into a table with a **unique constraint**, or grabs a Redis key with `SET NX`. Duplicate retries fail safely, preventing a **webhook retry storm** from double-charging users.

**🎯 Terms the interviewer listens for**
- ⭐ **Idempotency key**: Unique request ID used to spot and skip duplicates
- ⭐ **Idempotent consumer**: Design where duplicate webhooks never repeat side effects
- ⭐ **Optimistic concurrency lock**: Version check blocking two pods from overwriting each other
- **Distributed lock**: External lock in Redis or SQL shared across all pods
- **Unique constraint**: SQL index rejecting duplicate keys atomically
- **Webhook retry storm**: Flood of duplicate webhooks sent when gateways time out

**🧠 Memory hook**
Ten delivery riders ringing the same apartment bell at once; only the first rider who signs the gate register gets allowed inside.

**💻 Code**
```csharp
// ❌ In-process lock fails across multiple pods
lock (_sync) { await ProcessWebhookAsync(hook); }

// ✅ Distributed Redis lock with 30s expiry
var acquired = await _redis.StringSetAsync(
    $"lock:webhook:{hook.Id}", podId, TimeSpan.FromSeconds(30), When.NotExists);
if (!acquired) return Ok(); // Duplicate skipped safely
```

**⚠️ Likely follow-up**
*Q: Why is a SQL unique constraint often better than a Redis lock here?*
A: A SQL unique index lives inside the same database transaction as your order or payment save, so you have zero extra Redis network calls, failovers, or clock-drift bugs.

**📊 Quick comparison**
| Approach | Scope | Main Risk | Speed |
| :--- | :--- | :--- | :--- |
| `lock` / `SemaphoreSlim` | One pod only | Fails across pods | Nanoseconds |
| Redis Distributed Lock | All pods | Expires if job hangs | Under 1 ms |
| SQL Unique Index | All pods + ACID | Rolls back duplicate | 5 to 15 ms |

**🔬 Under the hood (optional)**
Redis processes `SET key token NX PX 30000` on a single-threaded event loop. Even if Pod A and Pod B send the packet at the exact same millisecond, Redis handles one first (`true`) and rejects the second (`nil`).

---

## Q3: What is the Transactional Outbox Pattern and why is it needed in event-driven systems?
*Commonly asked at: Walmart, Wells Fargo, Swiggy, Accenture*

**⚡ One-line answer**
**Transactional Outbox** saves your business data and outgoing event inside one local database commit so a crash never loses messages.

**🗣️ Spoken answer (30–45 seconds)**
The **dual-write problem** happens when you save to SQL and publish to Kafka separately—a crash in between loses the event. The **Transactional Outbox pattern** fixes this using one **atomic database transaction**. You save the Order row and an Outbox row together in the same SQL commit. Either both save or neither does. Next, an **outbox relay worker**—or **Change Data Capture**—sends those outbox rows to Kafka safely.

**🎯 Terms the interviewer listens for**
- ⭐ **Transactional Outbox pattern**: Saving domain data and event JSON in one SQL commit
- ⭐ **Atomic database transaction**: Single commit boundary ensuring all writes succeed together
- ⭐ **Outbox relay worker**: Background worker pushing saved outbox rows to the broker
- **Dual-write problem**: Crash between DB save and broker publish breaking consistency
- **Change Data Capture (CDC)**: Streaming database log inserts straight to Kafka
- **At-least-once delivery**: Guarantee that saved events always reach the broker

**🧠 Memory hook**
Writing a cheque and filling out the chequebook stub in the same book before tearing the cheque out.

**💻 Code**
```csharp
// ❌ Crash after SaveChanges loses the event
await db.SaveChangesAsync(ct);
await bus.PublishAsync(new OrderPlaced(order.Id), ct);

// ✅ Save order and outbox row atomically
using var tx = await db.Database.BeginTransactionAsync(ct);
db.Orders.Add(order);
db.Outbox.Add(new OutboxMessage("OrderPlaced", json));
await db.SaveChangesAsync(ct);
await tx.CommitAsync(ct);
```

**⚠️ Likely follow-up**
*Q: How do you stop two outbox worker pods from publishing the same row?*
A: Read batches using skip-locked hints [WITH (UPDLOCK, READPAST) in SQL Server or FOR UPDATE SKIP LOCKED in PostgreSQL]. Pod A locks 50 rows while Pod B skips straight to the next 50.

**📊 Quick comparison**
| Approach | Event Loss Risk | Transaction Scope | DB Query Load |
| :--- | :--- | :--- | :--- |
| Direct Dual-Write | High on pod crash | Two separate calls | Zero extra queries |
| Outbox + Polling | Zero event loss | One atomic commit | Light indexed reads |
| Outbox + CDC | Zero event loss | One atomic commit | Near zero SELECT load |

**🔬 Under the hood (optional)**
Tools like Debezium use Change Data Capture to tail PostgreSQL's WAL or SQL Server's transaction log like a replica. It picks up new `Outbox` inserts straight from the log without running `SELECT` polling queries against live tables.

---

## Q4: How do you make an event consumer truly idempotent?
*Commonly asked at: Swiggy, Paytm, Zepto, Infosys*

**⚡ One-line answer**
**Idempotent consumer** tracks processed message IDs in a unique inbox table so duplicate deliveries never double-charge or double-run.

**🗣️ Spoken answer (30–45 seconds)**
Brokers give **at-least-once delivery**, so retries occasionally send the same message twice. An **idempotent consumer** ensures handling a message twice gives the exact same result as once. Inside one transaction, we insert the `MessageId` into an **inbox deduplication table**. If it already ran, a **unique constraint violation** catches the duplicate and skips it. Using **natural idempotency**—like setting `Status = 'Paid'` instead of `Balance += 10`—also keeps updates safe.

**🎯 Terms the interviewer listens for**
- ⭐ **Idempotent consumer**: Handler producing identical state even on duplicate deliveries
- ⭐ **Inbox deduplication table**: Table saving processed `MessageId`s to block repeats
- ⭐ **Unique constraint violation**: DB error catching duplicate `MessageId` inserts atomically
- **Natural idempotency**: Absolute updates like `Status = 'Paid'` safe to repeat
- **Conditional write**: Updating only if the current status matches expected state
- **At-least-once delivery**: Broker model that never drops messages, allowing duplicates

**🧠 Memory hook**
An elevator call button; pressing it five times lights up once and brings only one elevator to your floor.

**💻 Code**
```csharp
// ❌ Relative increment double-charges on duplicate delivery
account.Balance += msg.Amount; // Fails on retry!

// ✅ Check inbox table before applying changes
public async Task HandleAsync(PaymentMessage msg, AppDbContext db, CancellationToken ct) {
    if (await db.Inbox.AnyAsync(x => x.Id == msg.Id, ct)) return;
    account.Balance += msg.Amount;
    db.Inbox.Add(new InboxRecord(msg.Id));
    await db.SaveChangesAsync(ct);
}
```

**⚠️ Likely follow-up**
*Q: Why is setting `Status = 'Paid'` safer than incrementing a counter?*
A: Setting `Status = 'Paid'` gives the exact same end state whether run once or ten times. Incrementing `Balance += 100` adds another 100 on every retry unless guarded by an inbox table.

**📊 Quick comparison**
| Method | How It Works | Storage | On Duplicate |
| :--- | :--- | :--- | :--- |
| SQL Inbox Table | Unique index on `MessageId` | SQL / Postgres | Rolls back & ACKs |
| Redis SET NX | Atomic key with expiry | Redis cache | Skips if key exists |
| Absolute Update | `SET Status = 'Paid'` | Business table | Overwrites same value |

**🔬 Under the hood (optional)**
Checking `AnyAsync` first can still race if two duplicates arrive at the exact same millisecond. Putting a `UNIQUE` constraint on `Inbox.MessageId` in the same transaction makes SQL throw error `2627` (SQL Server) or `23505` (Postgres)—catch it, roll back, and ACK the message.

---

## Q5: How do you troubleshoot and fix Cosmos DB 429 RequestRateTooLarge errors?
*Commonly asked at: Microsoft, Wells Fargo, Accenture, Capgemini*

**⚡ One-line answer**
**HTTP 429** means Cosmos DB exceeded its Request Unit limit, usually fixed by spreading out hot partition keys and enabling SDK retries.

**🗣️ Spoken answer (30–45 seconds)**
When Cosmos DB returns **HTTP 429 RequestRateTooLarge**, requests exceeded your provisioned **Request Units (RU/s)**. First, check Azure Monitor to spot any overloaded **hot physical partition**. Fix that with a spread-out **synthetic partition key** so traffic balances evenly across partitions. Next, replace heavy cross-partition queries with 1-RU point reads. Finally, turn on **client-side retry policies** respecting **RetryAfterMs**.

**🎯 Terms the interviewer listens for**
- ⭐ **HTTP 429 RequestRateTooLarge**: Cosmos DB throttling error when RU budget runs out
- ⭐ **Hot physical partition**: One partition overloaded due to an uneven partition key
- ⭐ **Synthetic partition key**: Combined key (like `TenantId_Month`) spreading load evenly
- **Client-side retry policy**: SDK automatically waiting and retrying throttled requests
- **RetryAfterMs**: Header telling clients how many milliseconds to wait
- **Request Units (RU/s)**: Cosmos DB currency measuring query CPU and I/O cost

**🧠 Memory hook**
A mall with twenty entry doors where everyone crowds through Door 1 because of a bad sign; spread the traffic across all twenty doors.

**💻 Code**
```csharp
// ❌ Cross-partition scan burns 50+ RUs
var query = container.GetItemQueryIterator<Item>("SELECT * FROM c WHERE c.Type='A'");

// ✅ Point read using Id and PartitionKey (1 RU)
ItemResponse<Item> res = await container.ReadItemAsync<Item>(
    id: "item-123",
    partitionKey: new PartitionKey("tenant-456"));
```

**⚠️ Likely follow-up**
*Q: What is the difference between manual RU and Autoscale RU in Cosmos DB?*
A: Manual RU bills you for peak capacity 24/7. Autoscale dynamically scales between 10% and 100% max RUs based on live traffic, preventing 429 spikes during bursts while saving money overnight.

**📊 Quick comparison**
| Fix | How | Impact on 429s | Extra Cost |
| :--- | :--- | :--- | :--- |
| Point Reads | `ReadItemAsync(id, pk)` | Drops 50 RUs to 1 RU | Saves money |
| SDK Retry Policy | `MaxRetryAttemptsOnRateLimitedRequests` | Smooths brief bursts | Free |
| Better Partition Key | High-cardinality PK | Eliminates hot partitions | Saves wasted RUs |
| Autoscale RUs | Enable in Azure | Scales up on traffic bursts | Pay as traffic scales |

**🔬 Under the hood (optional)**
Cosmos DB divides total RUs equally across all physical partitions. With 10,000 RUs and 10 partitions, each partition only gets 1,000 RUs—so one hot partition getting 1,500 RUs throws 429s even while 8,500 RUs go unused.

---

## Q6: How do you detect and fix deadlocks in SQL Server from a microservice perspective?
*Commonly asked at: Morgan Stanley, Barclays, Infosys, Cognizant*

**⚡ One-line answer**
**Deadlock graph** in Extended Events shows which two queries locked each other, fixed by consistent lock ordering and `UPDLOCK` hints.

**🗣️ Spoken answer (30–45 seconds)**
To find deadlocks, I capture the **XML deadlock graph** via SQL Server **Extended Events**. It shows both conflicting queries and which one SQL killed as the **deadlock victim**. To fix them, we enforce **resource lock ordering**—updating tables and IDs in the exact same order everywhere. On read-then-update queries, we add the **UPDLOCK table hint** upfront. Finally, a **transient retry policy** retries error `1205` safely.

**🎯 Terms the interviewer listens for**
- ⭐ **XML deadlock graph**: Trace showing conflicting SQL queries, locks, and killed victim
- ⭐ **Deadlock victim**: Query rolled back by SQL Server to break a deadlock
- ⭐ **Resource lock ordering**: Accessing tables and rows in identical order everywhere
- **UPDLOCK table hint**: Taking an update lock on initial read to prevent deadlocks
- **Extended Events**: Lightweight built-in SQL tracer capturing deadlock graphs
- **Transient retry policy**: Retrying SQL Error 1205 cleanly when a deadlock occurs

**🧠 Memory hook**
Two cars meeting on a narrow one-lane bridge; neither backs up, so the traffic officer tows one car away to clear the road.

**💻 Code**
```csharp
// ❌ S-lock deadlock: both read then update
var order = await db.Orders.FirstAsync(x => x.Id == id); // Shared lock

// ✅ UPDLOCK prevents read-to-write lock deadlocks
var order = await db.Orders
    .FromSqlInterpolated($"SELECT * FROM Orders WITH (UPDLOCK, ROWLOCK) WHERE Id={id}")
    .FirstAsync();
```

**⚠️ Likely follow-up**
*Q: How does Read Committed Snapshot Isolation (RCSI) help with deadlocks?*
A: RCSI stops readers from blocking writers (and vice versa) by reading older row versions from TempDB instead of taking shared read locks. However, two writers updating the same row can still deadlock.

**📊 Quick comparison**
| Fix | How It Works | Trade-off | Best For |
| :--- | :--- | :--- | :--- |
| Lock Ordering | Always touch Table A then B | Needs team discipline | Multi-table batches |
| `WITH (UPDLOCK, ROWLOCK)` | Locks row upfront on read | Queues concurrent writers | Balance / stock updates |
| RCSI Isolation | Readers read TempDB versions | Uses TempDB disk/RAM | Read-heavy dashboards |

**🔬 Under the hood (optional)**
SQL Server's Deadlock Monitor checks the lock hash table every few seconds for cycles (A waiting for B, B waiting for A). When it finds a loop, it kills whichever transaction wrote fewer log bytes (cheapest to roll back) with Error 1205.

---

## Q7: What is the difference between Azure Service Bus Sessions and standard Queues?
*Commonly asked at: Wells Fargo, Capgemini, TCS, Wipro*

**⚡ One-line answer**
**Azure Service Bus Sessions** guarantee strict in-order processing per `SessionId`, whereas standard queues process messages in parallel without order.

**🗣️ Spoken answer (30–45 seconds)**
A **standard queue** lets **competing consumers** pull messages in parallel, risking wrong order. For instance, `OrderCancelled` can run before `OrderCreated`. **Azure Service Bus Sessions** fix this with a **SessionId** like `OrderId`. The broker grants an exclusive **session lock** to one pod at a time. That preserves **FIFO sequence preservation** per customer while other customers still run in parallel.

**🎯 Terms the interviewer listens for**
- ⭐ **Azure Service Bus Sessions**: Feature guaranteeing ordered message delivery per group key
- ⭐ **SessionId**: Key (like `OrderId`) grouping messages that must run in order
- ⭐ **FIFO sequence preservation**: Processing grouped messages in exact arrival order
- **Session lock**: Exclusive broker lock tying one session to one consumer pod
- **Standard queue**: Fast unordered queue where any pod grabs any message
- **Competing consumers**: Multiple worker pods pulling messages concurrently

**🧠 Memory hook**
A standard queue is five supermarket lanes where anyone jumps ahead; a session is one bank counter handling your passbook entries in order.

**💻 Code**
```csharp
// ❌ Standard queue: events can run out of order
await _sender.SendMessageAsync(new ServiceBusMessage(json));

// ✅ SessionId guarantees strict FIFO per CustomerId
var message = new ServiceBusMessage(json) { SessionId = customerId };
await _sender.SendMessageAsync(message);
```

**⚠️ Likely follow-up**
*Q: Does enabling Sessions slow down overall throughput?*
A: Only within a single `SessionId`, because messages for that one ID run one by one. Overall throughput across 10,000 different `SessionId`s stays high across all worker pods.

**📊 Quick comparison**
| Feature | Standard Queue | Service Bus Session |
| :--- | :--- | :--- |
| Order Guarantee | Best effort, not strict | Strict FIFO per SessionId |
| Concurrency | All pods grab any message | One pod per active SessionId |
| Required Property | None | `SessionId` |
| State Storage | Stateless | Can save per-session state |
| Best For | Emails, thumbnails | Orders, bank ledgers |

**🔬 Under the hood (optional)**
When a pod calls `AcceptNextSessionAsync`, Service Bus locks that `SessionId` to that pod's connection. No other pod receives messages for that `SessionId` until the pod finishes and closes the session or its lock expires.

---

## Q8: How do you prevent a memory leak when using ConcurrentDictionary for keyed locking?
*Commonly asked at: Swiggy, Uber, JPMorgan, Nagarro*

**⚡ One-line answer**
**Keyed semaphore pruning** removes idle `SemaphoreSlim` objects from `ConcurrentDictionary` once active waiter counts drop back to zero.

**🗣️ Spoken answer (30–45 seconds)**
Storing one `SemaphoreSlim` per ID in a **ConcurrentDictionary** causes a **semaphore memory leak** if old entries stay in memory forever. Wrap each lock in a **reference-counted semaphore** that tracks active waiters. Before waiting, call `Interlocked.Increment`. In `finally`, call **Interlocked.Decrement** to lower the waiter count. When it hits zero, run **conditional dictionary removal** via `TryRemove` to keep RAM flat.

**🎯 Terms the interviewer listens for**
- ⭐ **Semaphore memory leak**: Uncleaned locks piling up in RAM across millions of IDs
- ⭐ **Reference-counted semaphores**: Wrapper counting active callers so idle locks get deleted
- ⭐ **Conditional dictionary removal**: Safely removing a dictionary key only when waiters hit zero
- **ConcurrentDictionary**: Thread-safe dictionary mapping each entity ID to a lock
- **Entity-level locking**: Locking per entity ID instead of one global bottleneck
- **Interlocked.Decrement**: Atomic counter subtraction safe across threads

**🧠 Memory hook**
Borrowing a library book; the librarian tracks how many people checked it out and puts it back on the shelf only when the count hits zero.

**💻 Code**
```csharp
// ❌ Leak: semaphores stay in dictionary forever
var sem = _dict.GetOrAdd(key, _ => new SemaphoreSlim(1, 1));

// ✅ Reference counting removes idle semaphores
Interlocked.Increment(ref wrapper.RefCount);
await wrapper.Semaphore.WaitAsync(ct);
try { await ExecuteWorkAsync(); }
finally {
    if (Interlocked.Decrement(ref wrapper.RefCount) == 0)
        _dict.TryRemove(key, out _);
    wrapper.Semaphore.Release();
}
```

**⚠️ Likely follow-up**
*Q: What subtle bug can happen right as you remove a semaphore from the dictionary?*
A: Thread A hits `RefCount == 0` and starts removing it, right as Thread B grabs that same wrapper from the dictionary before removal finishes—leaving Thread B with a deleted lock. Synchronize creation/removal with a quick wrapper check or use a library like `AsyncKeyedLocker`.

**📊 Quick comparison**
| Locking Style | Parallelism | Memory Leak Risk | Complexity |
| :--- | :--- | :--- | :--- |
| Global `lock` | None (one line) | Zero | Simplest |
| Naive Dictionary | High per ID | High RAM leak | Low |
| Ref-Counted Pruning | High per ID | Zero leak | Moderate |

**🔬 Under the hood (optional)**
`ConcurrentDictionary` holds every added entry until `TryRemove` is called. Because `SemaphoreSlim` can allocate OS wait handles under contention, keeping millions of dead entries bloats Gen 2 memory and slows down GC sweeps.

---

## Q9: When would you use an Azure Blob Lease as a distributed lock instead of Redis?
*Commonly asked at: Barclays, Wells Fargo, Microsoft, EPAM*

**⚡ One-line answer**
**Azure Blob Lease** fits infrequent background jobs like leader election when you want zero-cost locking without managing a Redis cluster.

**🗣️ Spoken answer (30–45 seconds)**
We pick **Azure Blob Lease** over **Redis Redlock** for **coarse-grained distributed locks**, like **leader election** or nightly jobs. It avoids paying for or managing a dedicated Redis cluster. A blob lease auto-expires after a 15–60 second **lease duration**, so crashed pods never freeze jobs. Competing pods receive **HTTP 412 Precondition Failed** and skip cleanly. For fast API locks, Redis remains much faster.

**🎯 Terms the interviewer listens for**
- ⭐ **Azure Blob Lease**: Cloud mutex placed on an Azure storage blob
- ⭐ **Coarse-grained distributed locks**: Long-lived locks for cron jobs and leader election
- ⭐ **Redis Redlock**: Sub-millisecond memory lock for high-traffic APIs
- **Leader election**: Picking one active coordinator among worker pods
- **Lease duration**: 15–60 second auto-expiry preventing permanent lockups
- **HTTP 412 Precondition Failed**: Status returned when another pod owns the lease

**🧠 Memory hook**
A wax seal on a bank vault door for monthly audits versus a metro turnstile card for thousands of commuters every second.

**💻 Code**
```csharp
// ❌ Too slow for hot user checkout paths
var lease = await blobLeaseClient.AcquireAsync(TimeSpan.FromSeconds(15));

// ✅ Great for nightly singleton jobs with 30s auto-expiry
try {
    var lease = await _blobLeaseClient.AcquireAsync(TimeSpan.FromSeconds(30), cancellationToken: ct);
    await RunNightlyPayrollJobAsync(ct);
} catch (RequestFailedException ex) when (ex.Status == 412) {
    _logger.LogInformation("Another pod is already running this job.");
}
```

**⚠️ Likely follow-up**
*Q: What happens if the pod holding a Blob Lease crashes before releasing it?*
A: Its background renewal stops, so once the 30-second lease timer expires, Azure automatically frees the lock and another pod takes over cleanly.

**📊 Quick comparison**
| Metric | Azure Blob Lease | Redis Distributed Lock |
| :--- | :--- | :--- |
| Speed | ~50–150 ms HTTP call | Under 1 ms |
| Extra Infra | Uses existing Blob Storage | Needs Redis cluster |
| Min Duration | 15 seconds | 1 millisecond |
| Best For | Cron jobs, leader election | Fast checkout / cart locks |
| Crash Safety | Auto-expires in Azure | Auto-expires via TTL |

**🔬 Under the hood (optional)**
The Azure SDK sends `PUT {blob}?comp=lease` with `x-ms-lease-action: acquire`. Azure Storage atomically grants a lease ID for 15–60 seconds; any other pod calling acquire during that window gets HTTP 412.

---

## Q10: Explain how Cosmos DB Change Feed handles consumer concurrency across multiple worker instances.
*Commonly asked at: Microsoft, Walmart, Accenture, Cognizant*

**⚡ One-line answer**
**Change Feed Processor** balances Cosmos DB partitions across multiple pods using a shared lease container and continuation bookmarks.

**🗣️ Spoken answer (30–45 seconds)**
Cosmos DB Change Feed streams every document insert or edit in order. The **Change Feed Processor** spreads work across pods using a shared **lease container**. Each **physical partition** gets one lease, and pods save **continuation tokens** as bookmarks. When pods scale up or crash, **dynamic partition rebalancing** moves leases evenly across workers. Every pod reads distinct partitions, avoiding duplicate processing.

**🎯 Terms the interviewer listens for**
- ⭐ **Change Feed Processor**: SDK library balancing event stream reading across multiple pods
- ⭐ **Lease container**: Auxiliary Cosmos collection tracking which pod owns each partition
- ⭐ **Continuation token**: Bookmark telling the pod where it left off
- **Dynamic partition rebalancing**: Auto-splitting leases when pods scale up or crash
- **Physical partition**: Internal storage shard holding part of your data
- **At-least-once stream**: Guarantee that every committed edit appears in the stream

**🧠 Memory hook**
Ten factory conveyor belts; workers each claim specific belts and automatically pick up an empty belt if a coworker leaves.

**💻 Code**
```csharp
// ❌ Manual querying misses deletes/updates and duplicates work
var items = await container.GetItemQueryIterator<Item>("SELECT * FROM c");

// ✅ Change Feed Processor coordinates pods via lease container
var processor = sourceContainer.GetChangeFeedProcessorBuilder<Item>("WorkerGroup", HandleChangesAsync)
    .WithInstanceName(Environment.MachineName)
    .WithLeaseContainer(leaseContainer)
    .Build();
await processor.StartAsync();
```

**⚠️ Likely follow-up**
*Q: Can two pods in the same group read the same physical partition at once?*
A: No. Within one processor group, only one pod holds the lease for a partition at a time, preserving order per partition. Separate microservices simply use different processor group names.

**📊 Quick comparison**
| Feature | Cosmos Change Feed | Kafka Consumer Group |
| :--- | :--- | :--- |
| Ownership | Lease Container docs | Kafka Group Coordinator |
| Bookmarking | Continuation Token | Offset in `__consumer_offsets` |
| Scaling | Auto lease rebalancing | Consumer group rebalance |
| Ordering | Per physical partition | Per topic partition |
| Max Pods | Equals partition count | Equals partition count |

**🔬 Under the hood (optional)**
Under the hood, the processor polls each partition with `If-None-Match: *` and gets an `ETag` continuation token back. It saves that token to the lease document using ETag OCC so checkpoints are never lost during pod restarts.

---

## Q11: How do you implement distributed transactions across microservices without Two-Phase Commit?
*Commonly asked at: Swiggy, Flipkart, Walmart, JPMorgan*

**⚡ One-line answer**
**Saga pattern** splits a cross-service transaction into local database saves, running undo actions if a later step fails.

**🗣️ Spoken answer (30–45 seconds)**
Two-Phase Commit holds locks over the network, slowing down traffic and freezing tables on crashes. Instead, we use the **Saga pattern**—a chain of local database commits across services. A central **saga orchestrator** tells Inventory to reserve stock, then tells Payments to charge. If payment fails, it triggers **compensating transactions** (like releasing stock) to reach **eventual consistency**. **Idempotent retries** handle network blips safely.

**🎯 Terms the interviewer listens for**
- ⭐ **Saga pattern**: Sequence of local commits with undo steps on failure
- ⭐ **Saga orchestrator**: Central state machine directing steps and undo calls
- ⭐ **Compensating transactions**: Forward undo actions like refunds reversing earlier commits
- **Eventual consistency**: Services catching up to a consistent state without locks
- **Two-Phase Commit (2PC)**: Slow network locking protocol avoided in microservices
- **Idempotent retries**: Safely repeating failed steps without double-charging

**🧠 Memory hook**
Booking a holiday package; if the hotel booking fails after the flight is booked, the travel agent automatically cancels and refunds the flight.

**💻 Code**
```csharp
// ❌ 2PC holds database locks over the network
using var scope = new TransactionScope(TransactionScopeAsyncFlowOption.Enabled);

// ✅ Saga orchestrator runs undo step on payment failure
public async Task RunCheckoutSagaAsync(OrderState state, CancellationToken ct) {
    if (!await _paymentClient.ChargeAsync(state.Id, state.Total, ct)) {
        await _inventoryClient.ReleaseReservationAsync(state.Id, ct);
    }
}
```

**⚠️ Likely follow-up**
*Q: How is a compensating transaction different from a SQL rollback?*
A: A SQL rollback erases uncommitted changes inside one DB before commit. Once committed, you cannot roll back—a compensating transaction runs a brand-new undo action (like issuing a refund) while keeping a full audit trail.

**📊 Quick comparison**
| Dimension | Two-Phase Commit (2PC) | Saga Pattern |
| :--- | :--- | :--- |
| Locking | Cross-network locks | Local DB locks only |
| Consistency | Instant ACID | Eventual consistency |
| Availability | Freezes on network drops | Stays available |
| Undo Style | Coordinator rollback | Compensating actions |
| Throughput | Low under latency | Scales with queues |

**🔬 Under the hood (optional)**
Because Sagas commit each step locally, another screen might briefly see `PendingPayment` before completion. Using clear intermediate statuses prevents concurrent edits from corrupting the order mid-flight.

---

## Q12: How do you handle database connection drops or failovers during an active transaction in EF Core?
*Commonly asked at: Barclays, Wells Fargo, Infosys, Wipro*

**⚡ One-line answer**
**Execution strategy** in EF Core (`EnableRetryOnFailure`) automatically replays failed transactions wrapped in `strategy.ExecuteAsync()` during SQL failovers.

**🗣️ Spoken answer (30–45 seconds)**
During cloud SQL failovers, connections drop mid-request. In EF Core, we enable an **execution strategy** using **EnableRetryOnFailure**. However, EF Core refuses to retry manual `BeginTransactionAsync` blocks automatically because it doesn't know which lines already ran. So we wrap the whole transaction inside an **ExecuteAsync delegate**. If a **transient fault** drops the connection before commit, EF Core replays the entire block cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **Execution strategy**: EF Core retry engine handling temporary SQL connection drops
- ⭐ **EnableRetryOnFailure**: Config option turning on automatic transient retries
- ⭐ **ExecuteAsync delegate**: Wrapper letting EF Core replay a full transaction safely
- **Transient fault**: Brief network blip or failover that recovers in seconds
- **Idempotent transaction**: Transaction safe to run again if interrupted mid-way
- **SqlException error 1205 / 40613**: Deadlock and Azure failover codes EF Core retries

**🧠 Memory hook**
A phone call cutting out mid-sentence; instead of guessing the missing words, you call back and repeat the sentence from the start.

**💻 Code**
```csharp
// ❌ Crashes if EnableRetryOnFailure is active without ExecuteAsync
using var tx = await db.Database.BeginTransactionAsync();

// ✅ Wrap full transaction in ExecuteAsync for safe replay
var strategy = db.Database.CreateExecutionStrategy();
await strategy.ExecuteAsync(async () => {
    using var tx = await db.Database.BeginTransactionAsync();
    db.Orders.Add(order);
    await db.SaveChangesAsync();
    await tx.CommitAsync();
});
```

**⚠️ Likely follow-up**
*Q: What happens if you call `BeginTransactionAsync` directly when `EnableRetryOnFailure` is turned on?*
A: EF Core throws `InvalidOperationException`. It forces you to wrap the whole transaction inside `strategy.ExecuteAsync()` so every statement can be replayed together from scratch.

**📊 Quick comparison**
| Scenario | Default EF Core | With Execution Strategy |
| :--- | :--- | :--- |
| Brief Network Blip | Throws `SqlException` | Retries with backoff |
| Azure SQL Failover | Returns HTTP 500 | Connects to new primary |
| Manual Transaction | Throws `InvalidOperationException` | Replays `ExecuteAsync` block |
| Bad SQL / Unique Key | Fails immediately | Fails immediately (no retry) |

**🔬 Under the hood (optional)**
`SqlServerRetryingExecutionStrategy` checks a whitelist of transient SQL error codes (like `10054` reset, `10060` timeout, `40613` failover, `1205` deadlock). Real bugs like unique key violation `2627` are never retried.

---

## Q13: How do you implement backpressure in a high-throughput event consumer?
*Commonly asked at: Swiggy, Uber, JPMorgan, EPAM*

**⚡ One-line answer**
**Backpressure** limits how many messages a consumer holds in memory using bounded channels or broker prefetch counts so bursts never crash pods.

**🗣️ Spoken answer (30–45 seconds)**
Pushing 50,000 events per second into an unbounded queue causes an **out-of-memory container crash**. **Backpressure** slows down reading to match database write speed. In C#, we use a fixed-size **bounded channel** via `Channel.CreateBounded`. When full, `WriteAsync` pauses intake without blocking OS threads. At the broker, setting a **prefetch count** caps how many messages each worker holds in flight.

**🎯 Terms the interviewer listens for**
- ⭐ **Backpressure**: Slowing intake so producers never overwhelm consumers
- ⭐ **Bounded channel**: Fixed-size async queue that pauses writers when full
- ⭐ **Prefetch count**: Max unacknowledged messages a broker sends to one pod
- **Out-of-memory container crash**: Pod killed (`OOMKilled`) by unbounded memory queues
- **Pull-based consumer**: Worker fetching the next batch only when ready
- **Channel full mode**: Rule (`Wait` vs drop) when a bounded channel fills up

**🧠 Memory hook**
Pouring water through a funnel into a bottle; if you pour faster than the funnel drains, the counter overflows unless you match the drain rate.

**💻 Code**
```csharp
// ❌ Unbounded queue grows until pod hits OOM
var queue = new ConcurrentQueue<Message>(); // No limit!

// ✅ Bounded channel pauses intake at 1,000 items
var channel = Channel.CreateBounded<Message>(new BoundedChannelOptions(1000) {
    FullMode = BoundedChannelFullMode.Wait
});
await channel.Writer.WriteAsync(msg); // Yields thread when full
```

**⚠️ Likely follow-up**
*Q: How does RabbitMQ `BasicQos` prefetch count provide backpressure?*
A: Setting `BasicQos(prefetchCount: 50)` tells RabbitMQ to send at most 50 unacknowledged messages to a pod. Until the pod ACKs some, RabbitMQ holds the rest safely on the broker instead of flooding pod RAM.

**📊 Quick comparison**
| Approach | Where It Caps | When Overloaded | Memory Safety |
| :--- | :--- | :--- | :--- |
| `ConcurrentQueue` | Uncapped | Eats all RAM and crashes | Unsafe |
| `Channel.CreateBounded` | App buffer (e.g. 1,000) | Writer `await`s space | Safe fixed RAM |
| RabbitMQ `Prefetch` | Broker TCP push | Broker pauses delivery | Kept on broker disk |
| Kafka `Poll` | Consumer loop | Polls next batch slower | Consumer-paced |

**🔬 Under the hood (optional)**
`Channel.CreateBounded<T>` uses a ring buffer and async waiter queues. When capacity hits 1,000, `WriteAsync` returns an incomplete `ValueTask` that frees the thread cleanly until a reader pulls an item out.

---

## Q14: What is the difference between Pessimistic Locking and Optimistic Locking, and when do you choose which?
*Commonly asked at: Barclays, Morgan Stanley, Infosys, Capgemini*

**⚡ One-line answer**
**Pessimistic locking** locks the database row upfront while reading, whereas optimistic locking checks a `rowversion` stamp on write.

**🗣️ Spoken answer (30–45 seconds)**
**Pessimistic locking** assumes collisions will happen often, so it locks the row during the read using `WITH (UPDLOCK, ROWLOCK)`, making other writers wait. **Optimistic Concurrency Control (OCC)** takes zero read locks. Instead, each row has a **rowversion** column. On save, EF Core checks if `RowVersion` still matches; if someone changed it first, EF throws **DbUpdateConcurrencyException**. Use optimistic for normal screens, and pessimistic for high-clash flash sales.

**🎯 Terms the interviewer listens for**
- ⭐ **Pessimistic locking**: Locking rows upfront on read so others queue behind you
- ⭐ **Optimistic Concurrency Control (OCC)**: Checking a version stamp on save with zero read locks
- ⭐ **rowversion**: Auto-updating SQL binary column used to detect concurrent edits
- **DbUpdateConcurrencyException**: EF Core exception thrown when your `rowversion` is stale
- **Lock contention**: Slowdown caused by transactions waiting behind row locks
- **UPDLOCK hint**: SQL hint grabbing a pessimistic update lock on read

**🧠 Memory hook**
Pessimistic locking is locking the conference room door while editing slides; optimistic locking is checking the "Last Edited" timestamp before hitting Save.

**💻 Code**
```csharp
// ✅ Pessimistic: locks SQL row during read so other writers wait
var item = await db.Orders.FromSqlRaw("SELECT * FROM Orders WITH (UPDLOCK, ROWLOCK) WHERE Id={0}", id).FirstAsync();

// ✅ Optimistic: no read locks; checks RowVersion on SaveChangesAsync()
public class Order {
    public Guid Id { get; set; }
    [Timestamp] public byte[] RowVersion { get; set; } = default!;
} // Throws DbUpdateConcurrencyException if modified concurrently!
```

**⚠️ Likely follow-up**
*Q: When is pessimistic locking better than optimistic locking?*
A: When many users fight over the exact same row at once—like the last 5 IPL tickets or flash-sale stock. Under heavy clashes, optimistic locking fails and retries repeatedly, whereas pessimistic locking lines requests up cleanly.

**📊 Quick comparison**
| Metric | Pessimistic Locking | Optimistic Locking |
| :--- | :--- | :--- |
| Mechanism | SQL row locks | `rowversion` / ETag check |
| Read Speed | Concurrent writers wait | Zero read locking |
| On Clash | Second query waits | Throws concurrency error |
| Best For | Flash sales, ticket stock | User profiles, normal edits |
| RAM Overhead | Uses SQL lock memory | Zero lock memory |

**🔬 Under the hood (optional)**
For `[Timestamp]`, EF Core generates `UPDATE Orders SET Status = @p0 WHERE Id = @p1 AND RowVersion = @p2`. If another request changed `RowVersion`, SQL updates `0` rows, and EF Core immediately throws `DbUpdateConcurrencyException`.

---

## Q15: How do you debug a production distributed race condition that only appears under heavy load?
*Commonly asked at: Amazon, Microsoft, Swiggy, Uber*

**⚡ One-line answer**
**Distributed race condition** bugs are traced in production using OpenTelemetry Trace IDs and SQL deadlock graphs, then reproduced with parallel Testcontainers tests.

**🗣️ Spoken answer (30–45 seconds)**
A **distributed race condition** rarely happens locally because it needs two pods colliding together. In production, **OpenTelemetry distributed tracing** with a **W3C trace ID** reveals overlapping calls. I also check SQL's **Extended Events deadlock graph** and duplicate-key errors (`2627`). Next, I write parallel tests using **Testcontainers** and `Task.WhenAll`. Firing 100 concurrent calls reliably reproduces the timing bug.

**🎯 Terms the interviewer listens for**
- ⭐ **Distributed race condition**: Timing collision across multiple pods corrupting shared state
- ⭐ **OpenTelemetry distributed tracing**: Tracing one request across pods to spot overlapping calls
- ⭐ **Extended Events deadlock graph**: SQL diagnostic trace showing conflicting queries
- **Testcontainers**: Spinning up real Docker SQL/Redis in tests to reproduce races
- **W3C trace ID**: Request ID linking logs across different pods
- **Thread timing collision**: Two threads interleaving in the same microsecond window

**🧠 Memory hook**
Two people swiping the same bank card at two ATMs in different cities at the exact same millisecond.

**💻 Code**
```csharp
// ❌ Single-threaded test never catches timing races
[Fact] public async Task SingleThreadTest() => await _svc.DebitAsync(id, 100);

// ✅ Fire 100 parallel calls to expose races
[Fact] public async Task ConcurrencyStressTest() {
    var tasks = Enumerable.Range(0, 100)
        .Select(_ => _svc.DebitAsync(id, 10, CancellationToken.None));
    await Task.WhenAll(tasks); // Forces timing collisions!
}
```

**⚠️ Likely follow-up**
*Q: Which production log message most often points to a distributed race condition?*
A: Seeing unique constraint errors (SQL `2627` or Postgres `23505`) logged at the exact same millisecond by two different pod hostnames for the same `OrderId` or `IdempotencyKey`.

**📊 Quick comparison**
| Tool | Where Used | Catches Races? | What It Shows |
| :--- | :--- | :--- | :--- |
| Single Unit Test | Local dev | No | Logic bugs only |
| OpenTelemetry Traces | Production | Yes | Overlapping pod calls |
| SQL Deadlock Graph | SQL Server | Yes | Conflicting SQL locks |
| Parallel Testcontainers | CI / Local | Yes | Reproduces real race |

**🔬 Under the hood (optional)**
If pods freeze under load, capture a live dump with `dotnet-dump collect -p <pid>` and run `clrstack -all` and `syncblk` in SOS to see exactly which threads are stuck waiting on locks or exhausted ThreadPool workers.
