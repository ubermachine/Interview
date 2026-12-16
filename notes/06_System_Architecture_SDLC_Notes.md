# 06. System Architecture & SDLC

> **Source Gist:** [`System Architech`](https://gist.github.com/ubermachine/cc66b661e5b41e1a0d5f8784a55702a1)

---

## Software Development Life Cycle (SDLC)

```mermaid
flowchart LR
    A["1. Elicitation"] --> B["2. Analysis"] --> C["3. Planning"] --> D["4. Design"]
    D --> E["5. Implementation"] --> F["6. Testing"] --> G["7. Deployment"] --> H["8. Maintenance"]
    H -. "Updates & Fixes" .-> A
```

1. **Requirement Elicitation:** Discover and gather what stakeholders need from the software.
2. **Requirement Analysis:** Refine, document, and validate the gathered requirements to define what the software must do.
3. **Planning:** Create a roadmap for resources, timelines, and costs to ensure the project stays on track.
4. **Design:** Plan the system architecture, data models, workflows, and user interface.
5. **Implementation (Coding):** Write the actual code based on the design specifications.
6. **Testing:** Verify the software for bugs and ensure it meets the requirements and works as intended.
7. **Deployment:** Release the software to users in the production environment.
8. **Maintenance:** Fix issues, provide updates, and improve the software over time.

---

## Relevant .NET Code Example (Deployment & Maintenance Health Checks)

In **Design** and **Deployment**, exposing separate liveness and readiness health endpoints lets Kubernetes or Azure App Service verify your service safely during releases:

```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddHealthChecks()
    .AddSqlServer(builder.Configuration.GetConnectionString("Default")!, tags: ["ready"]);

var app = builder.Build();

// Liveness: confirms the app process is running
app.MapHealthChecks("/health/live", new HealthCheckOptions { Predicate = _ => false });

// Readiness: confirms database dependency is reachable before receiving traffic
app.MapHealthChecks("/health/ready", new HealthCheckOptions
{
    Predicate = check => check.Tags.Contains("ready")
});
```

---

## Agile Delivery & Handling Tight Deadlines

* **Agile Methodology:** Iterative and incremental software delivery organized into short **sprints**, focusing on continuous stakeholder collaboration, rapid feedback, and adapting to changing requirements.
* **How to Handle a Tight Deadline:**
  1. **Clarify scope & lock the MVP:** Identify what is strictly required for release vs. what can move to a follow-up sprint.
  2. **Break down & de-risk early:** Tackle the riskiest integration/database dependencies first so blockers surface immediately.
  3. **Communicate trade-offs transparently:** Flag timeline/scope risks early to leads/stakeholders instead of silently accumulating unreviewed tech debt or skipping automated checks.

---

## Microservices Patterns: Orchestration, CQRS & MediatR

* **Orchestration vs. Choreography:**
  * **Orchestration** uses one central coordinator (like a conductor) to direct each step—e.g., `Order Orchestrator → Order → Inventory → Payment → Shipping`—and trigger **compensating rollbacks** (release inventory, cancel order) if Payment fails.
  * **Choreography** lets services react independently to domain events with no central coordinator.
* **CQRS (Command Query Responsibility Segregation):** Separates **Commands** (write/mutate state, return no domain data) from **Queries** (read state, no side effects), enabling independent scaling and optimized read models.
* **MediatR:** Implements the Mediator pattern in .NET—decouples controllers from handlers by dispatching commands, queries, and notifications. *(Note: CQRS is an architectural pattern and does not strictly require MediatR.)*

```csharp
// Order Orchestrator with compensating rollback if Payment fails
public async Task PlaceOrderAsync(Order order)
{
    await orderService.CreateOrderAsync(order);
    await inventoryService.ReserveAsync(order);

    try
    {
        await paymentService.PayAsync(order);
        await shippingService.CreateShipmentAsync(order);
    }
    catch
    {
        await inventoryService.ReleaseAsync(order); // Compensating rollback
        await orderService.CancelAsync(order);
        throw;
    }
}

// CQRS Command + MediatR Handler
public record CreateOrderCommand(int CustomerId, decimal Amount) : IRequest<int>;

public class CreateOrderHandler(IOrderRepository repo) : IRequestHandler<CreateOrderCommand, int>
{
    public Task<int> Handle(CreateOrderCommand cmd, CancellationToken ct) =>
        repo.InsertAsync(cmd.CustomerId, cmd.Amount, ct);
}
```

---

## Asynchronous Messaging & RabbitMQ

* **Why RabbitMQ Instead of Direct REST Calls:** Direct REST couples availability (`Order → Payment` fails immediately if Payment is down). With RabbitMQ, Order publishes an event over a persistent connection and returns quickly while Payment processes asynchronously.
* **Core Building Blocks:**
  * **Producer → Exchange → Binding/Routing Key → Queue → Consumer.** Producers never publish directly to queues; they publish to an **Exchange**:
    * **Direct:** Exact routing key match (`payment.completed`).
    * **Fanout:** Broadcasts to all bound queues (Pub/Sub).
    * **Topic:** Wildcard pattern match (`order.*`, `payment.*`).
    * **Headers:** Routes by message header attributes.
* **Reliability, Scaling & Error Handling:**
  * **Manual `ACK` vs. `AutoAck`:** Prefer **Manual `ACK`** after processing completes—if a consumer crashes mid-work without `ACK`, RabbitMQ redelivers the message (`AutoAck` risks losing messages on crash).
  * **Durability:** You need **both** a `durable: true` queue **and** `persistent` messages for messages to survive a broker restart, plus **Publisher Confirms** so publishers don't silently drop messages if the broker is down.
  * **Prefetch Count & Competing Consumers:** `Prefetch` caps unacknowledged messages per consumer; multiple consumer instances on one queue load-balance work (note: ordering is preserved only for a single queue with a single consumer).
  * **DLQ, TTL & Poison Messages:** Messages that fail repeatedly (e.g., invalid JSON/schema) route to a **Dead Letter Queue (DLQ)** after retries; **TTL** expires time-sensitive messages like OTPs.
  * **Idempotency:** Consumers must safely ignore duplicate deliveries (e.g., track processed `OrderId` / `MessageId` so a retry never double-charges).

```csharp
// Durable queue + persistent message + Manual ACK + Idempotent consumer pattern
await channel.QueueDeclareAsync(queue: "payment.queue", durable: true, exclusive: false, autoDelete: false);
await channel.BasicQosAsync(prefetchSize: 0, prefetchCount: 5, global: false);

var props = new BasicProperties { Persistent = true, MessageId = orderId.ToString() };
await channel.BasicPublishAsync(exchange: "orders.topic", routingKey: "order.created",
    mandatory: true, basicProperties: props, body: payloadBytes);

// Consumer side: manual BasicAck only after idempotent processing succeeds
if (await processedStore.AlreadyHandledAsync(messageId))
{
    await channel.BasicAckAsync(deliveryTag, multiple: false); // Ignore duplicate safely
    return;
}
await paymentProcessor.ChargeAsync(orderId);
await channel.BasicAckAsync(deliveryTag, multiple: false);
```
