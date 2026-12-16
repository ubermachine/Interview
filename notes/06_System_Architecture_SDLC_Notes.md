# 06. System Architecture & SDLC

> **Source Gist:** [`System Architech`](https://gist.github.com/ubermachine/cc66b661e5b41e1a0d5f8784a55702a1)  
> **Scope:** Software Development Life Cycle (SDLC) Phases, Senior Architect Deliverables, and Production Readiness Flow.

---

## 1. Software Development Life Cycle (SDLC) — 8 Core Phases

```mermaid
flowchart LR
    A["1. Elicitation"] --> B["2. Analysis"] --> C["3. Planning"] --> D["4. Design"]
    D --> E["5. Implementation"] --> F["6. Testing"] --> G["7. Deployment"] --> H["8. Maintenance"]
    H -. "Feedback & Metrics" .-> A
```

| Phase | Core Purpose | Key Senior Deliverables |
| :--- | :--- | :--- |
| **1. Requirement Elicitation** | Discover business goals, domain rules, and pain points from stakeholders | Product discovery notes, user interviews, compliance constraints (PCI/RBI/GDPR) |
| **2. Requirement Analysis** | Refine, validate, and translate goals into unambiguous functional & non-functional requirements (NFRs) | SLA targets (P99 latency, throughput RPS, RPO/RTO), API contracts, acceptance criteria |
| **3. Planning** | Estimate scope, dependencies, staffing, and delivery milestones cleanly | Sprint roadmap, risk register, cloud cost estimates |
| **4. System Design** | Architect high-level (HLD) and low-level (LLD) structure before coding begins | ADRs (Architecture Decision Records), DB schemas/indexes, caching & messaging topology |
| **5. Implementation (Coding)** | Write clean, modular, secure, testable production code | PR reviews, static analysis gates, OpenTelemetry instrumentation |
| **6. Testing** | Verify correctness, integration boundaries, security, and load behavior | Unit tests, `WebApplicationFactory` integration tests, k6/JMeter load tests |
| **7. Deployment** | Ship immutable artifacts safely into staging and production environments | CI/CD pipelines, Infrastructure as Code (Bicep/Terraform), blue-green/canary rollouts |
| **8. Maintenance & Operations** | Monitor live telemetry, patch vulnerabilities, optimize queries, and resolve incidents | SLO dashboards, dead-letter queue replay runbooks, post-incident RCAs |

---

## 2. Bridging Design & Deployment in .NET Microservices

During **Design** and **Deployment**, senior engineers ensure services expose reliable **health probes** so Kubernetes or Azure App Service never routes live traffic to an unready pod during **Phase 7 (Deployment)**:

```csharp
// Minimal ASP.NET Core Liveness vs. Readiness Health Probes (Phase 4 Design -> Phase 7 Deployment)
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddHealthChecks()
    // Readiness checks downstream dependencies (SQL Server / Redis) before receiving traffic
    .AddSqlServer(builder.Configuration.GetConnectionString("Default")!, tags: ["ready"]);

var app = builder.Build();

// Liveness: confirms the Kestrel process itself is alive (no external DB checks!)
app.MapHealthChecks("/health/live", new HealthCheckOptions { Predicate = _ => false });

// Readiness: confirms pod can serve real traffic
app.MapHealthChecks("/health/ready", new HealthCheckOptions
{
    Predicate = check => check.Tags.Contains("ready")
});
```

---

## 3. Quick Interview Checklist for Architecture Rounds

1. **Always clarify NFRs early (Phase 2):** Expected read/write ratio, peak RPS, data retention, consistency vs. availability needs.
2. **Design for failure (Phase 4):** Every external HTTP or DB boundary needs timeouts, bounded retries with jitter, circuit breakers, and idempotency keys.
3. **Zero-downtime releases (Phase 7):** Always make database migrations **backward-compatible** (expand-and-contract) so rolling pods don't crash mid-deployment.
