# 02. C# Delegates & Dependency Injection

> **Source Gists:** [`Advanced c#`](https://gist.github.com/ubermachine/52f41999c54db20955c413e37e9caa12) & [`.net tc`](https://gist.github.com/ubermachine/a61c537c5c238a3850186719d6dc590f)  
> **Scope:** Custom Delegates, Built-in `Action` / `Func` / `Predicate<T>`, Multicast Delegates, and Dependency Injection Patterns & Lifetimes in .NET.

---

## Part A: C# Delegates

### What is a Delegate?
A **delegate** in C# is a type-safe object holding a reference (pointer) to one or more methods with a matching parameter and return signature. It lets you pass behavior as a parameter, implement callbacks, and power LINQ and event-driven programming.

### The 4 Common Delegate Forms

| Delegate Type | Signature Rule | Return Type | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **Custom `delegate`** | Declared explicitly via `delegate` keyword | Any | Domain-named callbacks or legacy event contracts |
| **`Action<...>`** | 0 to 16 input parameters | `void` | Side-effect callbacks (logging, notifications, UI actions) |
| **`Func<..., TResult>`** | 0 to 16 inputs; **last type parameter is the return type** | `TResult` | Transformations, LINQ projections (`Select`), strategy functions |
| **`Predicate<T>`** | Strictly **1 input parameter** (`T`) | `bool` | Collection filtering (`List<T>.FindAll`). For 2+ inputs, use `Func<T1, T2, bool>` |

### 1. Custom Delegate (Including Multicast `+=`)
```csharp
public delegate void AuditHandler(string message);

public static class DelegateDemo
{
    private static void LogToConsole(string msg) => Console.WriteLine($"Console: {msg}");
    private static void LogToFile(string msg) => Console.WriteLine($"File: {msg}");

    public static void Run()
    {
        // Multicast delegate: invokes both subscribed methods in order
        AuditHandler audit = LogToConsole;
        audit += LogToFile;

        audit("Payment #1024 settled");
    }
}
```

### 2. `Action` Delegate (Work With No Return Value)
```csharp
// Takes a string, returns void
Action<string> greet = name => Console.WriteLine($"Hello, {name}");
greet("Shivam");
```

### 3. `Func` Delegate (Work That Returns a Value)
Remember: **the last type parameter is always the return type**. For example, `Func<int, int, int>` means `(int, int) => int`.
```csharp
Func<int, int, int> add = (a, b) => a + b;
Console.WriteLine(add(10, 20)); // Output: 30

// Real-world pricing callback passed cleanly into a service method
decimal CalculateFinalPrice(decimal baseAmount, Func<decimal, decimal> discountRule) =>
    discountRule(baseAmount);

decimal discounted = CalculateFinalPrice(1000m, price => price * 0.90m); // 900.00
```

### 4. `Predicate<T>` (Single-Argument Boolean Check)
```csharp
var amounts = new List<int> { 120, 450, 80, 900 };

Predicate<int> isHighValue = amount => amount >= 250;
List<int> flagged = amounts.FindAll(isHighValue); // [450, 900]

// When you need two inputs returning bool, switch to Func<T1, T2, bool>:
Func<decimal, decimal, bool> withinBudget = (price, limit) => price <= limit;
```

---

## Part B: Dependency Injection (DI) in .NET

### What is Dependency Injection?
**Dependency Injection (DI)** is a design pattern (and implementation of Dependency Inversion) where a class receives its required collaborators from outside rather than instantiating them directly with `new`.
* **Loose coupling:** High-level services depend on interfaces instead of concrete SQL/HTTP clients.
* **Testability:** Unit tests can pass mocks or fakes without hitting live databases or third-party APIs.
* **Centralized lifetime management:** The built-in `.NET` DI container (`IServiceProvider`) handles creation and deterministic `IDisposable` cleanup.

### The 3 Injection Approaches

| Approach | How It Works | Recommendation |
| :--- | :--- | :--- |
| **Constructor Injection** | Dependencies passed through the class constructor | **Preferred default**—makes required dependencies explicit and fields `readonly` |
| **Property Injection** | Dependencies assigned via public `set`/`init` properties | **Avoid unless truly optional**—risks null references if forgotten |
| **Method Injection** | Dependency passed to a single method call (or `[FromServices]` in ASP.NET Core) | **Use sparingly** when only one endpoint/method needs a specific service |

```csharp
public interface IPaymentGateway
{
    Task<bool> ChargeAsync(decimal amount, CancellationToken ct);
}

// 1. Constructor Injection (Recommended): explicit, immutable, fails fast if missing
public sealed class CheckoutService(IPaymentGateway gateway)
{
    public Task<bool> CompleteOrderAsync(decimal total, CancellationToken ct) =>
        gateway.ChargeAsync(total, ct);
}

// 2. Method Injection in ASP.NET Core: resolve a service only for one specific action
[HttpPost("refund")]
public async Task<IActionResult> Refund(
    decimal amount,
    [FromServices] IRefundProcessor refundProcessor,
    CancellationToken ct)
{
    await refundProcessor.ProcessAsync(amount, ct);
    return Ok();
}
```

### Quick .NET Service Lifetimes Cheat Sheet

```csharp
// Registration in Program.cs
builder.Services.AddTransient<IEmailFormatter, EmailFormatter>(); // New instance every resolve
builder.Services.AddScoped<IOrderRepository, OrderRepository>();   // One instance per HTTP request
builder.Services.AddSingleton<IMemoryCache, MemoryCache>();        // One instance for app lifetime
```

> **Senior Guardrail:** Never inject a **Scoped** service (like EF Core `DbContext`) directly into a **Singleton** background worker—that creates a **Captive Dependency**. Inject `IServiceScopeFactory` and call `using var scope = _scopeFactory.CreateScope();` instead.
