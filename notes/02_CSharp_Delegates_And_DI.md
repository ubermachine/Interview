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
