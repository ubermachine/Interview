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

* **What is Agile?** Agile is an iterative and flexible software development methodology focused on delivering small, incremental updates in short **sprints**, emphasizing continuous stakeholder collaboration, rapid feedback, and adapting to changing requirements.
* **How Do You Handle a Tight Deadline?**
  1. **Clarify scope & lock the MVP:** Agree with stakeholders on what is strictly needed for release vs. what moves to the next sprint.
  2. **De-risk critical dependencies early:** Tackle the hardest integrations/schema changes first so blockers surface immediately.
  3. **Communicate trade-offs transparently:** Flag timeline risks early instead of silently skipping automated tests or shipping fragile hacks.

---

## Microservices Patterns: Orchestration, CQRS & MediatR

* **What is Orchestration vs. Choreography?**
  * **Orchestration** is a pattern where one central coordinator (like a conductor in an orchestra) directs the workflow across microservices—e.g., `Order Orchestrator → Order → Inventory → Payment → Shipping`—and triggers **compensating rollbacks** (release inventory, cancel order) if Payment fails.
  * **Choreography** lets each service react independently to domain events with no central coordinator.
* **What is CQRS?** **Command Query Responsibility Segregation** is an architectural pattern that separates write operations (**Commands**, which mutate state and return no domain data) from read operations (**Queries**, which return data and never mutate state), allowing independent scaling and read optimization.
* **What is MediatR?** A .NET library implementing the **Mediator pattern** that decouples controllers from handlers by dispatching commands, queries, and notifications to their matching handler. *(Note: CQRS is an architectural pattern—MediatR is helpful, not mandatory.)*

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

* **What is RabbitMQ & Why Use It Instead of REST?** **RabbitMQ** is an open-source message broker for asynchronous service-to-service communication. With direct REST (`Order → Payment`), if Payment is down, Order fails and the user waits; with RabbitMQ, Order publishes an event over a persistent connection and returns immediately while Payment processes it asynchronously.
* **What are Queues, Exchanges & Routing Keys?**
  * **Queue:** A buffer that stores messages until a consumer processes them.
  * **Exchange:** The router that receives messages from producers (producers never send directly to queues) and routes them to queues using a **Routing Key** (`order.created`):
    * **Direct:** Exact routing key match (`payment.completed`).
    * **Fanout:** Broadcasts to all bound queues (Pub/Sub).
    * **Topic:** Wildcard pattern match (`order.*`, `payment.*`).
    * **Headers:** Routes by message header attributes.
* **What are `ACK`, Durability, Prefetch, `DLQ`, `TTL` & Idempotency?**
  * **`ACK` (Manual vs. `AutoAck`):** Confirmation from consumer to broker that processing succeeded. Prefer **Manual `ACK`**—if a consumer crashes mid-work without `ACK`, RabbitMQ redelivers (`AutoAck` risks losing messages on crash).
  * **Durability & Publisher Confirm:** Need **both** a `durable: true` queue **and** `persistent` messages to survive a broker restart, plus **Publisher Confirms** so producers know the broker accepted the message.
  * **Prefetch Count & Competing Consumers:** `Prefetch` caps how many unacknowledged messages one consumer receives at once; running multiple consumers on one queue load-balances work (ordering is guaranteed only for a single queue with a single consumer).
  * **Dead Letter Queue (`DLQ`), `TTL` & Poison Messages:** **Poison messages** (invalid JSON/schema that always fail) route to a **DLQ** after retries; **`TTL`** expires time-sensitive messages like OTPs.
  * **Idempotency:** Designing consumers so processing duplicate deliveries produces the **same result** (e.g., checking processed `OrderId` / `MessageId` so a retry never double-charges).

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
