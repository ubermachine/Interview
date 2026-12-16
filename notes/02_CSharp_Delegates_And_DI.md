# 02. C# Delegates & Dependency Injection

> **Source Gists:** [`Advanced c#`](https://gist.github.com/ubermachine/52f41999c54db20955c413e37e9caa12) & [`.net tc`](https://gist.github.com/ubermachine/a61c537c5c238a3850186719d6dc590f)

---

## Part A: Delegates in C#

A **delegate** is a type-safe pointer to a function in C#. It allows one method to call another method indirectly (used for callbacks, events, and LINQ).

There are **4 common delegate forms**:
1. **Custom Delegate** — explicitly declared using the `delegate` keyword.
2. **`Action`** — performs work and returns nothing (`void`).
3. **`Func`** — performs work **and** returns a value. The **last type** is always the return type.
4. **`Predicate<T>`** — shortcut for a method that takes **one** argument and returns `bool`. If you need two or more parameters, use `Func<..., bool>`.

### 1. Custom Delegate
```csharp
public delegate void PrintDelegate(string message);

class Program
{
    static void Print(string msg) => Console.WriteLine(msg);

    static void Main()
    {
        PrintDelegate print = Print;
        print("Hello");
    }
}
```

### 2. `Action` Delegate (No Return Value)
```csharp
// Action performs work but returns nothing
Action<string> greet = name =>
{
    Console.WriteLine($"Hello {name}");
};

greet("Shivam");
```

### 3. `Func` Delegate (Returns a Value)
`Func<int, int, int>` means `(int, int) -> int` (two inputs, one `int` output).
```csharp
Func<int, int, int> add = (a, b) => a + b;
Console.WriteLine(add(10, 20)); // Output: 30
```

### 4. `Predicate<T>` (Single Input Returning `bool`)
```csharp
var numbers = new List<int> { 5, 12, 20, 3 };

Predicate<int> isGreaterThanTen = x => x > 10;
List<int> matches = numbers.FindAll(isGreaterThanTen); // [12, 20]

// For 2+ parameters returning bool, use Func<..., bool>:
Func<int, int, bool> isSumEven = (a, b) => (a + b) % 2 == 0;
```

---

## Part B: Dependency Injection (DI)

### Q1. What is Dependency Injection and how do you implement it?
**Dependency Injection (DI)** is a design pattern where dependencies are injected into a class rather than created inside the class (`new`).
* **Loose coupling:** Classes depend on abstractions (`interface`) instead of concrete classes.
* **Easier testing:** You can mock dependencies cleanly in unit tests.
* **Container support:** Use the built-in `.NET` DI container (`IServiceCollection`) for any non-trivial application—it improves maintainability and lifetime cleanup.

### Ways to Implement Dependency Injection
1. **Constructor Injection *(Preferred)*** — generally the most recommended approach. It makes dependencies clear, ensures objects start in a valid state, and is easy to test.
2. **Property Injection** — avoid unless you have a specific reason, such as an **optional** dependency.
3. **Method Injection** — use sparingly when a dependency is needed only for one method call (or `[FromServices]` on one controller action) or needs to be swapped at runtime.

```csharp
public interface IOrderService
{
    Task<string> PlaceOrderAsync(int orderId);
}

// 1. Constructor Injection (Recommended)
public class OrdersController(IOrderService orderService)
{
    public Task<string> Create(int id) => orderService.PlaceOrderAsync(id);
}

// 2. Method Injection in ASP.NET Core (for one specific action)
[HttpPost("notify")]
public IActionResult Notify(string email, [FromServices] IEmailSender sender)
{
    sender.Send(email, "Order Update");
    return Ok();
}

// Registration in Program.cs:
builder.Services.AddTransient<IEmailSender, EmailSender>(); // New instance per resolve
builder.Services.AddScoped<IOrderService, OrderService>();  // One instance per HTTP request
builder.Services.AddSingleton<IMemoryCache, MemoryCache>(); // One instance for app lifetime
```

---

## Part C: Multicast Delegates, Events & Exception Handling

* **Why Delegates Are Type-Safe:** The compiler enforces that any assigned method matches the exact parameter types and return type of the delegate.
* **Quick Memory Hook:** `Action` → *Do something* (`void`) · `Func` → *Do something and return a value* · `Predicate` → *Answer a yes/no question* (`bool`) · Custom Delegate → *Named reusable signature*.
* **Multicast Delegates vs. Events:**
  * A **multicast delegate** (`+=`, `-=`) invokes all subscribed methods in order. If it returns a value, only the **last** method's return value is returned.
  * **Memory trick:** Multicast delegate = *open microphone* (anyone with the reference can invoke it or set `= null`); Event = *radio station* (external code can only `+=` / `-=`, and only the declaring class can invoke it). *"Every event uses a multicast delegate internally, but not every multicast delegate is an event."*
* **If One Handler Throws in a Multicast Delegate:** Invocation stops at the throwing handler and later subscribers never run. Iterate `GetInvocationList()` with `try/catch` to isolate failures:

```csharp
// Raw multicast delegate vs. encapsulated event
public delegate void Notify();

Notify raw = () => Console.WriteLine("Email");
raw += () => Console.WriteLine("SMS");
raw();       // Runs Email, then SMS
// raw = null; // Allowed outside if using raw delegate! (risky)

// Encapsulated event + safe exception isolation across subscribers
public class OrderPublisher
{
    public event Action? OrderPlaced;

    public void PlaceOrder()
    {
        if (OrderPlaced is null) return;
        foreach (Action handler in OrderPlaced.GetInvocationList().Cast<Action>())
        {
            try { handler(); }
            catch (Exception ex) { Console.WriteLine($"Handler failed: {ex.Message}"); }
        }
    }
}

var pub = new OrderPublisher();
pub.OrderPlaced += () => Console.WriteLine("Email sent");
pub.OrderPlaced += () => throw new InvalidOperationException("SMS gateway down");
pub.OrderPlaced += () => Console.WriteLine("Push sent"); // Still runs thanks to GetInvocationList()
pub.PlaceOrder();
```

---

## Part D: ASP.NET Core DI Lifetimes, Pipeline, Middleware, Filters & Web API

### 1. DI Lifetimes & IIS / App Pool / Worker Threads
| Lifetime | Scope | Common Pitfall & Hosting Behavior |
| :--- | :--- | :--- |
| **`Transient`** | New instance every time requested | Avoid for heavy stateful services |
| **`Scoped`** | Once per HTTP request (e.g., `DbContext`, scoped `ILogger`) | **Never inject into a `Singleton`** (captive dependency leaks request state across requests) |
| **`Singleton`** | Once for the entire app / IIS App Pool lifetime | Must be thread-safe; cleared if IIS App Pool (`w3wp.exe`) recycles |

* **Worker Threads vs. Scoped Services:** Even though IIS/Kestrel reuses ThreadPool worker threads across different HTTP requests, ASP.NET Core creates and disposes a fresh DI scope **per HTTP request** (both IIS In-Process in `w3wp.exe` and Out-Of-Process/Kestrel).
* **Scoped Logger Reasoning:** A scoped logger isolates request context per HTTP request without the allocation overhead of creating a new logger on every injection (`Transient`) or mixing cross-request state (`Singleton`).

```csharp
// Registering scoped service & using ILogger<T>
builder.Services.AddScoped<IOrderRepository, OrderRepository>();

public class OrderService(ILogger<OrderService> logger, IOrderRepository repo)
{
    public Task ProcessAsync(int id)
    {
        logger.LogInformation("Processing order {OrderId}", id);
        return repo.SaveAsync(id);
    }
}
```

### 2. Request Delegates & Middleware (`app.Use` vs. `app.Run`)
* **`app.Use(async (context, next) => ...)`:** Chainable middleware—runs pre-processing, calls `await next()`, then runs post-processing.
* **`app.Run(async context => ...)`:** **Terminal** middleware—ends the pipeline; anything registered after it never runs.
* **`app.UseStaticFiles()`:** Serves static assets from `wwwroot`.
* **Custom Middleware Class:** Accepts `RequestDelegate next` in its constructor, defines `InvokeAsync(HttpContext context)`, and is typically exposed via an `IApplicationBuilder` extension method.

```csharp
public class TimingMiddleware(RequestDelegate next)
{
    public async Task InvokeAsync(HttpContext context)
    {
        Console.WriteLine($"Before: {context.Request.Method} {context.Request.Path}");
        await next(context);
        Console.WriteLine($"After: {context.Response.StatusCode}");
    }
}

public static class TimingMiddlewareExtensions
{
    public static IApplicationBuilder UseTiming(this IApplicationBuilder app) =>
        app.UseMiddleware<TimingMiddleware>();
}

// Pipeline setup in Program.cs
app.UseStaticFiles();
app.UseTiming();
app.Use(async (ctx, next) => { await next(); }); // Chainable
app.Run(async ctx => await ctx.Response.WriteAsync("Terminal response")); // Ends pipeline
```

### 3. ASP.NET Core Filter Execution Order
1. **Middleware** (incoming)
2. **Authorization Filter** (`IAuthorizationFilter` — blocks unauthorized requests early, e.g., `[Authorize]`)
3. **Resource Filter** (`IResourceFilter` — runs before/after model binding & action, great for response caching/short-circuiting)
4. **Action Filter** (`IActionFilter` — runs before/after controller action for validation/logging)
5. **Controller Action** *(unhandled exceptions go to **Exception Filter** `IExceptionFilter`)*
6. **Result Filter** (`IResultFilter` — runs before/after action result execution)
7. **Middleware** (outgoing response)

```csharp
public class CustomAuthFilter : IAuthorizationFilter
{
    public void OnAuthorization(AuthorizationFilterContext context)
    {
        if (!context.HttpContext.User.Identity?.IsAuthenticated ?? true)
            context.Result = new UnauthorizedResult(); // Short-circuit early
    }
}

public class CustomActionFilter : IActionFilter
{
    public void OnActionExecuting(ActionExecutingContext context)
    {
        if (!context.ModelState.IsValid)
            context.Result = new BadRequestObjectResult(context.ModelState);
    }

    public void OnActionExecuted(ActionExecutedContext context) =>
        Console.WriteLine($"Executed: {context.ActionDescriptor.DisplayName}");
}

public class CustomExceptionFilter : IExceptionFilter
{
    public void OnException(ExceptionContext context)
    {
        context.Result = new ObjectResult("Something went wrong") { StatusCode = 500 };
        context.ExceptionHandled = true;
    }
}

// Register globally or per controller/action:
builder.Services.AddControllers(o => o.Filters.Add<CustomExceptionFilter>());
```

### 4. Configuration, Caching, Logging, Auth & HTTP Verbs
* **Configuration & State:** Store settings in `appsettings.json`, environment variables, database (dynamic config), or Azure Key Vault (secrets). In web apps, manage state via cookies, query strings, distributed/session state, or stateless tokens (classic MVC also has `ViewBag` [dynamic] and `ViewData` [dictionary]).
* **In-Memory Caching (`IMemoryCache`):** Check `_cache.TryGetValue(key, out value)` before hitting the DB/API and set expiration.
* **Structured Logging (`Serilog`):** Write daily rolling logs to file/console/SQL and flush on shutdown.
* **JWT Structure:** `Header.Payload.Signature` (Base64Url-encoded algorithm/type + claims + HMAC/RSA signature) validated by `JwtBearer`.
* **HTTP Verbs & Status Codes:**
  * `POST` creates a new resource (non-idempotent); `PUT` replaces an existing resource (idempotent); `PATCH` applies a partial update.
  * Common codes: `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`.
* **.NET Framework vs. .NET Core / .NET 8+:** .NET Core+ is cross-platform (Linux/macOS/Windows), open-source, modular, and uses `Program.cs` (`WebApplication` Generic Host) instead of Windows-only .NET Framework / legacy `Startup.cs` + `RouteConfig.cs`.
* **ORM & `DbContext`:** EF Core (`DbContext` + Code-First Migrations) vs. Dapper (lightweight micro-ORM) vs. ADO.NET (`SqlConnection` / `SqlDataAdapter`).

```csharp
// IMemoryCache example
public class ProductService(IMemoryCache cache)
{
    public async Task<List<string>> GetProductsAsync()
    {
        if (!cache.TryGetValue("Products", out List<string>? items))
        {
            items = ["Card", "Loan"]; // Simulate DB fetch
            cache.Set("Products", items, new MemoryCacheEntryOptions()
                .SetAbsoluteExpiration(TimeSpan.FromMinutes(10)));
        }
        return items!;
    }
}

// Serilog + JWT setup in Program.cs
Log.Logger = new LoggerConfiguration()
    .WriteTo.Console()
    .WriteTo.File("Logs/app-.txt", rollingInterval: RollingInterval.Day)
    .CreateLogger();
builder.Host.UseSerilog();

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidIssuer = "api.myapp.com",
            ValidAudience = "myapp-clients"
        };
    });
```
