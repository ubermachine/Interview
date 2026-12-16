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

* **What is a Multicast Delegate?** A delegate instance whose invocation list holds references to **multiple** methods (`+=` to add, `-=` to remove), calling them sequentially when invoked. If it returns a value, only the **last** method's return value is kept.
* **What is an Event in C#?** A `event` is an encapsulated wrapper around a multicast delegate that restricts external callers to subscribing (`+=`) and unsubscribing (`-=`) only—preventing outside code from invoking it directly or wiping subscribers with `= null`. *"Every event uses a multicast delegate internally, but not every multicast delegate is an event."*
  * **Memory trick:** Multicast delegate = *open microphone* (anyone holding it can speak or drop it); Event = *radio station* (anyone can tune in, only the station broadcasts).
* **Why Are Delegates Type-Safe?** The C# compiler checks at compile time that every assigned method matches the exact parameter types and return type of the delegate signature.
* **Quick Memory Hook:** `Action` → *Do something* (`void`) · `Func` → *Do something and return a value* · `Predicate` → *Answer a yes/no question* (`bool`) · Custom Delegate → *Named reusable signature*.
* **What Happens if One Method in a Multicast Delegate Throws?** Execution stops at the throwing subscriber and remaining methods do not run. Iterate `GetInvocationList()` inside a `try/catch` to isolate failures:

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
* **What are Service Lifetimes in ASP.NET Core DI?** Rules that control how long the DI container keeps a registered object alive:
  * **`Transient`:** Creates a **new instance every time** the service is requested (best for lightweight, stateless helpers).
  * **`Scoped`:** Creates **one instance per HTTP request / DI scope** (ideal for `DbContext` and request-scoped `ILogger`, then disposed when the request ends).
  * **`Singleton`:** Creates **one shared instance for the entire application / IIS App Pool lifetime** (must be thread-safe; cleared when IIS App Pool `w3wp.exe` recycles).
* **What is a Captive Dependency?** Injecting a shorter-lived `Scoped` service (like `DbContext`) into a `Singleton`—trapping the scoped instance for the app lifetime and causing concurrency/stale-state bugs.
* **How Does `Scoped` Work with IIS, App Pools & Worker Threads?** Even though IIS (`w3wp.exe`) and Kestrel reuse ThreadPool worker threads across different HTTP requests, ASP.NET Core creates and disposes a separate DI scope **per HTTP request**—so each request gets its own isolated `Scoped` instances regardless of thread reuse.
* **Why Use a Scoped Logger?** A scoped logger isolates request context per HTTP request without the per-call overhead of `Transient` or the cross-request state mixing of `Singleton`.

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
* **What is Middleware?** Software components assembled into an ASP.NET Core HTTP pipeline that inspect, handle, or short-circuit incoming requests and outgoing responses in sequence.
* **What is a Request Delegate?** A function (`RequestDelegate`, taking `HttpContext` and returning `Task`) that processes an HTTP request in the pipeline.
* **`app.Use` vs. `app.Run` vs. `app.UseStaticFiles`:**
  * **`app.Use(async (context, next) => ...)`:** Chainable middleware—runs pre-processing, calls `await next()`, then runs post-processing.
  * **`app.Run(async context => ...)`:** **Terminal** middleware—ends the pipeline; anything registered after it never runs.
  * **`app.UseStaticFiles()`:** Built-in middleware that serves static files (`.css`, `.js`, images) from `wwwroot`.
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

### 3. ASP.NET Core Filters & Execution Order
* **What are Filters in ASP.NET Core?** Hooks in the MVC / API action invocation pipeline that run cross-cutting logic (authorization, caching, validation, error handling, response formatting) before or after a controller action—applied globally, per controller, or per action.

1. **Middleware** (incoming)
2. **Authorization Filter** (`IAuthorizationFilter` — checks if the user is authorized before anything else runs, e.g., `[Authorize]`)
3. **Resource Filter** (`IResourceFilter` — runs before/after model binding & action, ideal for caching or short-circuiting)
4. **Action Filter** (`IActionFilter` — runs immediately before/after the controller action method for logging or model validation)
5. **Controller Action** *(unhandled exceptions go to **Exception Filter** `IExceptionFilter`)*
6. **Result Filter** (`IResultFilter` — runs before/after the action result executes to inspect or modify the response)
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

### 4. Configuration, Caching, Logging, Auth, HTTP Verbs & ORM
* **Where Do We Store Configuration & State?** Store app settings in `appsettings.json`, environment variables (sensitive data), database (dynamic settings), or **Azure Key Vault** (secrets). Manage web user/request state via cookies, query strings, distributed/session state, or stateless tokens (classic MVC also offers `ViewBag` [dynamic] and `ViewData` [dictionary]).
* **What is `IMemoryCache`?** ASP.NET Core's built-in in-process key-value cache (`AddMemoryCache()`) that stores frequently read data in server RAM with absolute or sliding expiration to reduce DB/API calls.
* **What is Structured Logging (`Serilog`)?** Logging events as structured key-value properties (e.g., `{OrderId}`) rather than plain text strings so sinks like Console, rolling `File`, JSON, or SQL Server can filter and query them cleanly.
* **What is a JWT (JSON Web Token)?** A compact, self-contained stateless auth token formatted as **`Header.Payload.Signature`** (algorithm/type + user claims + cryptographic signature) validated by `JwtBearer` middleware.
* **What is `POST` vs. `PUT` vs. `PATCH` & Common Status Codes?**
  * **`POST`** creates a new resource (non-idempotent); **`PUT`** replaces an existing resource completely (idempotent); **`PATCH`** applies a partial update to specific fields.
  * Common HTTP codes: `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`.
* **.NET Framework vs. .NET Core / .NET 8+:** **.NET Framework** is Windows-only and legacy; **.NET Core / .NET 8+** is cross-platform (Windows/Linux/macOS), open-source, modular, faster, and uses `Program.cs` (`WebApplication` Generic Host) instead of legacy `Startup.cs` + `RouteConfig.cs`.
* **What is an ORM & `DbContext`?** An **ORM (Object-Relational Mapper)** maps database tables to C# classes so you query with objects/LINQ instead of raw SQL (**EF Core**, **Dapper** micro-ORM, vs. low-level **ADO.NET**). **`DbContext`** is EF Core's session/unit-of-work class that queries data via LINQ, tracks entity changes, and saves updates.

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
