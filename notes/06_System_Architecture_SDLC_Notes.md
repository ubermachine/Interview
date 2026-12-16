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
